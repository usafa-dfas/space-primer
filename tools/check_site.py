"""Check the published editions over HTTP under the project-site subpath."""
from collections import Counter
from functools import partial
from html.parser import HTMLParser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import csv
import json
import re
import subprocess
import sys
from threading import Thread
from urllib.parse import unquote, urljoin, urlsplit
from urllib.request import urlopen

from primer import ROOT
from terms import TermMatcher, term_id

MOUNT = "/space-primer/"
PDF = "space-primer.pdf"


class ProjectSiteHandler(SimpleHTTPRequestHandler):
    def send_head(self):
        if not self.path.startswith(MOUNT):
            self.send_error(404)
            return None
        self.path = self.path[len(MOUNT) - 1:]
        return super().send_head()

    def log_message(self, *_):
        pass


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.ids = Counter()
        self.links = set()
        self.term_links = {}
        self.classes = set()
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        classes = set(attrs.get("class", "").split())
        self.classes.update(classes)
        if tag == "a" and attrs.get("href") and any(c.startswith("term-") for c in classes):
            self.term_links[attrs["href"]] = classes
        if attrs.get("id"):
            self.ids[attrs["id"]] += 1
        for attribute in ("href", "src"):
            if value := attrs.get(attribute):
                self.links.add(value)


def check_web(address, site):
    def fetch(url):
        with urlopen(url, timeout=10) as response:
            return response.read()

    pages = {MOUNT: Page(fetch(address + MOUNT).decode())}
    for file in sorted(site.rglob("*.html")):
        path = MOUNT + file.relative_to(site).as_posix()
        page = pages[path] = Page(fetch(address + path).decode())
        if "term-legend" not in page.classes:
            raise ValueError(f"{path}: missing term color legend")
        if duplicates := [anchor for anchor, count in page.ids.items() if count > 1]:
            raise ValueError(f"{path}: duplicate IDs {', '.join(duplicates)}")

    checked = set()

    def follow(page, link):
        if urlsplit(link).scheme or link.startswith("//"):
            return
        target = urlsplit(urljoin(page, link))
        if not target.path.startswith(MOUNT):
            raise ValueError(f"{page}: URL leaves the project site: {link}")
        try:
            if target.path not in pages and target.path not in checked:
                fetch(address + target.path)
            fragment = unquote(target.fragment)
            if fragment and target.path in pages and fragment not in pages[target.path].ids:
                raise ValueError(f"missing fragment #{fragment}")
        except (ValueError, OSError) as error:
            raise ValueError(f"{page} links to {link}: {error}") from error
        checked.add(target.path)

    for path, page in pages.items():
        for link in sorted(page.links):
            follow(path, link)
    index = pages[MOUNT + "name-index.html"]
    with (ROOT / "data/coverage.csv").open(encoding="utf-8-sig", newline="") as stream:
        records = list(csv.DictReader(stream))
    expected = {term_id(r["Name"]): "term-" + r["Affiliation"] for r in records}
    if missing := expected.keys() - index.ids.keys():
        raise ValueError("Missing glossary entries: " + ", ".join(sorted(missing)))
    for page in pages.values():
        for link, classes in page.term_links.items():
            anchor = urlsplit(link).fragment
            if anchor in expected and expected[anchor] not in classes:
                raise ValueError(f"{link}: unexpected affiliation")
    search = json.loads(fetch(address + MOUNT + "search.json"))
    if not search:
        raise ValueError("The search index is empty.")
    for item in search:
        follow(MOUNT, item["href"])
    matcher = TermMatcher(records)
    reference_pages = set()
    for record in records:
        if record.get("Reference passage"):
            target = matcher.link_target(term_id(record["Name"]), True)
            if urljoin(MOUNT, target) not in {urljoin(MOUNT, link) for link in index.links}:
                raise ValueError(f"Missing index link to reference passage: {target}")
            reference_pages.add(target.split("#", 1)[0])
    for path in reference_pages:
        if not any(item["href"] == path and item["text"] for item in search):
            raise ValueError(f"The search index is missing reference appendix {path}.")
    for chapter in sorted((ROOT / "chapters").glob("*.md")):
        page = pages[MOUNT + chapter.stem + ".html"]
        if not page.term_links or not {"overview", "summary"} <= page.ids.keys():
            raise ValueError(f"{chapter.name}: missing chapter structure or glossary links")
        if not any(item["href"] == chapter.stem + ".html" and item["text"] for item in search):
            raise ValueError(f"The search index is missing {chapter.name}.")
    pdf = fetch(address + MOUNT + PDF)
    if not pdf.startswith(b"%PDF-") or pdf != (site.parent / PDF).read_bytes():
        raise ValueError("The PDF download differs from the current print build.")
    print(f"Checked {len(pages) - 1} HTML pages, {len(checked)} linked paths, "
          f"{len(search)} search entries, and the PDF download under {MOUNT}")


def check_pdf(pdf):
    info = subprocess.check_output(["pdfinfo", str(pdf)], text=True, encoding="utf-8")
    if not re.search(r"^Page size:\s+612 x 792 pts\b", info, re.M):
        raise ValueError("The print edition is not US Letter.")
    text = subprocess.check_output(["pdftotext", "-layout", str(pdf), "-"], text=True, encoding="utf-8")
    pages = text.rstrip("\f").split("\f")
    for number, page in enumerate(pages, 1):
        if not re.search(rf"SPACE PRIMER\s*/\s*{number}\s*$", page):
            raise ValueError(f"Missing footer page number on PDF page {number}.")
    if "Table of Contents" not in pages[0]:
        raise ValueError("The print edition is missing its contents page.")
    contents = "\n".join(pages)
    for chapter in sorted((ROOT / "chapters").glob("*.md")):
        prefix = chapter.read_text(encoding="utf-8").splitlines()[0].split(".", 1)[0][2:]
        matches = re.findall(rf"^\s*{re.escape(prefix)}\..*\.{{3,}}\s*(\d+)\s*$", contents, re.M)
        if (len(matches) != 1 or not 1 < int(matches[0]) <= len(pages)
                or prefix + "." not in pages[int(matches[0]) - 1]):
            raise ValueError(f"The print contents has no valid page number for {prefix}.")
    print(f"Checked US Letter, contents destinations, and page numbers in the {len(pages)}-page PDF.")


def main():
    site = ROOT / "build" / "web"
    handler = partial(ProjectSiteHandler, directory=site)
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
        worker = Thread(target=server.serve_forever)
        worker.start()
        try:
            check_web(f"http://127.0.0.1:{server.server_port}", site)
        finally:
            server.shutdown()
            worker.join()
    check_pdf(site / PDF)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, subprocess.SubprocessError) as error:
        sys.exit(f"Space Primer: {error}")
