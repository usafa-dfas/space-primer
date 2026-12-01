"""Validate the Space Primer and build its faculty reading copy."""
import argparse
import csv
from datetime import date
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
KEY = r"[A-Za-z0-9][A-Za-z0-9_-]*"
CITATION = re.compile(r"\[(@" + KEY + r"(?:\s*;\s*@" + KEY + r")*)\]")


def unique_object(pairs):
    values = {}
    for key, value in pairs:
        if key in values:
            raise ValueError(f"Duplicate JSON key: {key}")
        values[key] = value
    return values


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_object)


def read_manuscript():
    chapters = {}
    for path in sorted((ROOT / "chapters").glob("*.md")):
        match = re.fullmatch(r"(\d+)-[\w-]+\.md", path.name)
        if not match:
            raise ValueError(f"Chapter filename needs a numeric prefix: {path.name}")
        number = int(match[1])
        if number < 1 or number in chapters:
            raise ValueError(f"Invalid or duplicate chapter number: {number}")
        text = path.read_text(encoding="utf-8")
        if not text.startswith(f"# Chapter {number}. "):
            raise ValueError(f"Heading and chapter number disagree in {path.name}")
        chapters[number] = (path, text)
    if not chapters:
        raise ValueError("No chapters found")
    parts = [chapters[number] for number in sorted(chapters)]
    for path in sorted((ROOT / "appendices").glob("*.md")):
        parts.append((path, path.read_text(encoding="utf-8")))
    return parts


def compile_manuscript(parts, sources):
    numbers = {}
    rendered = []
    for path, text in parts:
        def cite(match):
            links = []
            for token in match[1].split(";"):
                key = token.strip()[1:]
                if key not in sources:
                    raise ValueError(f"{path.name}: unknown citation @{key}")
                number = numbers.setdefault(key, len(numbers) + 1)
                links.append(f"[\\[{number}\\]](<{sources[key]['url']}>)")
            return " ".join(links)

        chapter = CITATION.sub(cite, text)
        broken = re.search(r"\[\s*@[\w-]", chapter)
        if broken:
            line = chapter.count("\n", 0, broken.start()) + 1
            raise ValueError(f"{path.name}:{line}: invalid citation group")
        rendered.append(chapter.strip())
    refs = []
    for key, number in numbers.items():
        entry = sources[key]
        title = entry["title"].replace("[", r"\[").replace("]", r"\]")
        refs.append(f"{number}. [{title}](<{entry['url']}>)")
    return "\n\n".join([*rendered, "# Sources", "\n".join(refs)]) + "\n", len(numbers)


def coverage_count(sources):
    names = set()
    with (ROOT / "data" / "coverage.csv").open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream)
        for required in ("Name", "Evidence keys"):
            if required not in (rows.fieldnames or []):
                raise ValueError(f"coverage.csv: missing column {required}")
        for row in rows:
            if None in row or None in row.values():
                raise ValueError(f"coverage.csv:{rows.line_num}: wrong number of fields")
            name = row["Name"].strip()
            if not name or name.casefold() in names:
                raise ValueError(f"coverage.csv:{rows.line_num}: empty or duplicate name {name!r}")
            names.add(name.casefold())
            for key in row["Evidence keys"].split("|"):
                if key.strip() and key.strip() not in sources:
                    raise ValueError(f"coverage.csv:{rows.line_num}: unknown source {key.strip()}")
    return len(names)


def load_project():
    edition = read_json(ROOT / "edition.json")
    date.fromisoformat(edition["evidence_cutoff"])
    sources = read_json(ROOT / "data" / "sources.json")
    for key, record in sources.items():
        url = urlsplit(record["url"])
        if not re.fullmatch(KEY, key) or not record["title"].strip():
            raise ValueError(f"Invalid key or publication title in source entry {key!r}")
        if url.scheme not in {"https", "http"} or not url.netloc:
            raise ValueError(f"Source {key}: invalid URL {record['url']!r}")
    parts = read_manuscript()
    text, cited = compile_manuscript(parts, sources)
    count = coverage_count(sources)
    print(f"Checked {len(parts)} manuscript files, {cited} cited sources and {count} coverage records.")
    return edition, text


def find_office():
    for name in ("soffice", "libreoffice"):
        if executable := shutil.which(name):
            return executable
    guesses = [Path("/Applications/LibreOffice.app/Contents/MacOS/soffice")]
    for variable in ("PROGRAMFILES", "PROGRAMFILES(X86)"):
        if os.environ.get(variable):
            guesses.append(Path(os.environ[variable]) / "LibreOffice/program/soffice.com")
    for path in guesses:
        if path.is_file():
            return str(path)
    raise ValueError("PDF export needs LibreOffice. Install it, or use build for Word and Markdown.")


def build(edition, text, pdf):
    pandoc = shutil.which("pandoc")
    if not pandoc:
        raise ValueError("Word export needs Pandoc. Install it and reopen the terminal.")
    office = find_office() if pdf else None
    output = ROOT / "build"
    output.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output) as temporary:
        staging = Path(temporary)
        md = staging / "space-primer.md"
        docx = staging / "space-primer.docx"
        md.write_text(text, encoding="utf-8")
        subprocess.run([
            pandoc, str(md), "--from=markdown", "--to=docx",
            "--reference-doc", str(ROOT / "tools/reference.docx"),
            "--lua-filter", str(ROOT / "tools/section-breaks.lua"),
            "--metadata", f"title={edition['title']}",
            "--metadata", f"subtitle={edition['subtitle']}",
            "--metadata", f"date=Evidence cutoff {edition['evidence_cutoff']}",
            "--output", str(docx)
        ], check=True, cwd=ROOT)
        outputs = [md, docx]
        if pdf:
            subprocess.run([
                office, "-env:UserInstallation=" + (staging / "office-profile").as_uri(),
                "--headless", "--convert-to", "pdf", "--outdir", str(staging), str(docx)
            ], check=True)
            pdf_path = docx.with_suffix(".pdf")
            if not pdf_path.is_file() or pdf_path.stat().st_size == 0:
                raise ValueError("LibreOffice finished without writing a PDF.")
            outputs.append(pdf_path)
        for finished in outputs:
            finished.replace(output / finished.name)
        if not pdf:
            (output / "space-primer.pdf").unlink(missing_ok=True)
    print("Built " + ", ".join(str(Path("build") / file.name) for file in outputs))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("check", help="validate chapters, citations and coverage without external tools")
    render = commands.add_parser("build", help="validate and produce Markdown and Word")
    render.add_argument("--pdf", action="store_true", help="also export PDF through LibreOffice")
    args = parser.parse_args()
    try:
        edition, text = load_project()
        if args.command == "build":
            build(edition, text, args.pdf)
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError) as error:
        sys.exit(f"Space Primer: {error}")


if __name__ == "__main__":
    main()
