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
from xml.sax.saxutils import escape

from terms import PALETTE, style_word_copy, term_id

ROOT = Path(__file__).resolve().parents[1]
KEY = r"[A-Za-z0-9][A-Za-z0-9_-]*"
CITATION = re.compile(r"\[(@" + KEY + r"(?:\s*;\s*@" + KEY + r")*)\]")
HEADING = re.compile(r"^(#{1,6})\s+(.+)$")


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
        sections = re.findall(r"^## (.+)$", text, re.M)
        if (not text.partition("\n")[2].lstrip().startswith("## Overview\n")
                or not sections or sections[-1] != "Summary"
                or any(sections.count(label) != 1 for label in ("Overview", "Summary"))):
            raise ValueError(f"{path.name}: open with ## Overview and close with ## Summary")
        chapters[number] = (path, text)
    if not chapters:
        raise ValueError("No chapters found")
    parts = [chapters[number] for number in sorted(chapters)]
    for path in sorted((ROOT / "appendices").glob("*.md")):
        parts.append((path, path.read_text(encoding="utf-8")))
    return parts


def publication_parts(parts, edition):
    omitted = edition.get("publication_omit_sections", {})
    unknown = set(omitted) - {path.name for path, _ in parts}
    if unknown:
        raise ValueError(f"Unknown publication exclusions: {', '.join(sorted(unknown))}")
    public = []
    for path, text in parts:
        exclusions = set(omitted.get(path.name, []))
        found = set()
        lines = []
        hidden_level = None
        for line in text.splitlines():
            if heading := HEADING.match(line):
                level = len(heading[1])
                if hidden_level is not None and level <= hidden_level:
                    hidden_level = None
                if level > 1 and heading[2] in exclusions:
                    found.add(heading[2])
                    hidden_level = level
            if hidden_level is None:
                lines.append(line)
        if missing := exclusions - found:
            raise ValueError(f"{path.name}: missing excluded headings: {', '.join(sorted(missing))}")
        public.append((path, "\n".join(lines)))
    return public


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
        rendered.append((path, chapter.strip()))
    return rendered, list(numbers)


def references(keys, sources):
    refs = []
    for number, key in enumerate(keys, 1):
        entry = sources[key]
        title = entry["title"].replace("[", r"\[").replace("]", r"\]")
        refs.append(f"{number}. [{title}](<{entry['url']}>)")
    return "\n".join(refs)


def read_coverage(sources):
    names = set()
    anchors = set()
    records = []
    with (ROOT / "data" / "coverage.csv").open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream)
        for required in ("Name", "Acronym or former name", "Glossary definition", "Evidence keys", "Affiliation", "Mention variants", "Reference passage"):
            if required not in (rows.fieldnames or []):
                raise ValueError(f"coverage.csv: missing column {required}")
        for row in rows:
            if None in row or None in row.values():
                raise ValueError(f"coverage.csv:{rows.line_num}: wrong number of fields")
            name = row["Name"].strip()
            if not name or name.casefold() in names:
                raise ValueError(f"coverage.csv:{rows.line_num}: empty or duplicate name {name!r}")
            definition = row["Glossary definition"].strip()
            if not definition or definition.casefold() in {name.casefold(), row["Acronym or former name"].strip().casefold()}:
                raise ValueError(f"coverage.csv:{rows.line_num}: {name!r} needs a glossary definition")
            if row["Affiliation"] not in PALETTE:
                raise ValueError(f"coverage.csv:{rows.line_num}: choose a reader affiliation for {name}")
            anchor = term_id(name)
            if anchor in anchors:
                raise ValueError(f"coverage.csv:{rows.line_num}: duplicate glossary bookmark {anchor}")
            anchors.add(anchor)
            names.add(name.casefold())
            if reference := row["Reference passage"].strip():
                if not re.fullmatch(r"appendices/[\w-]+\.md#[a-z][\w-]*", reference):
                    raise ValueError(f"coverage.csv:{rows.line_num}: invalid reference passage {reference!r}")
                filename, section = reference.split("#", 1)
                path = ROOT / filename
                if not path.is_file() or not re.search(r"^#{1,6} .+\{#" + re.escape(section) + r"\}", path.read_text(encoding="utf-8"), re.M):
                    raise ValueError(f"coverage.csv:{rows.line_num}: missing reference section {reference!r}")
            for key in row["Evidence keys"].split("|"):
                if key.strip() and key.strip() not in sources:
                    raise ValueError(f"coverage.csv:{rows.line_num}: unknown source {key.strip()}")
            records.append(row)
    return records


def load_project(for_publication=False):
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
    public = publication_parts(parts, edition)
    rendered, keys = compile_manuscript(parts, sources)
    coverage = read_coverage(sources)
    print(f"Checked {len(parts)} manuscript files, {len(keys)} cited sources and {len(coverage)} coverage records.")
    if for_publication:
        rendered, keys = compile_manuscript(public, sources)
    return edition, rendered, references(keys, sources), coverage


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


def export_pdf(office, docx):
    pdf_path = docx.with_suffix(".pdf")
    profile = docx.parent / "office-profile"
    command = [office, "-env:UserInstallation=" + profile.as_uri(), "--headless"]
    # Initialize an isolated profile before adding the export macro. The macro
    # updates the native contents field, which --convert-to leaves unfilled.
    subprocess.run([*command, "--terminate_after_init"], check=True, timeout=120)
    source = (ROOT / "tools/export-print.bas").read_text(encoding="utf-8")
    source = source.replace("@DOCX@", docx.as_uri()).replace("@PDF@", pdf_path.as_uri())
    module = profile / "user/basic/Standard/Module1.xba"
    module.write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<script:module xmlns:script="http://openoffice.org/2000/script" '
        'script:name="Module1" script:language="StarBasic">'
        f"{escape(source)}</script:module>\n",
        encoding="utf-8",
    )
    subprocess.run([*command, "macro:///Standard.Module1.ExportPrint()"], check=True, timeout=120)
    if not pdf_path.is_file() or pdf_path.stat().st_size == 0:
        raise ValueError("LibreOffice finished without writing a PDF.")
    return pdf_path


def build(edition, parts, refs, coverage, pdf, publish):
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
        sections = [text for _, text in parts]
        from web import name_index
        pages = {path: text.splitlines() for path, text in parts}
        web_index, print_index = name_index(coverage, pages)
        sections.append(print_index)
        text = "\n\n".join([*sections, "# Sources", refs]) + "\n"
        md.write_text(text, encoding="utf-8")
        subprocess.run([
            pandoc, str(md), "--from=markdown", "--to=docx",
            "--reference-doc", str(ROOT / "tools/reference.docx"),
            "--lua-filter", str(ROOT / "tools/section-breaks.lua"),
            "--lua-filter", str(ROOT / "tools/chapter-links.lua"),
            "--filter", str(ROOT / "tools/glossary-filter.py"),
            "--metadata", f"title={edition['title']}",
            "--metadata", f"subtitle={edition['subtitle']}",
            "--metadata", f"date=Evidence cutoff {edition['evidence_cutoff']}",
            *(["--toc", "--toc-depth=1", "--metadata", "print-edition=true"] if pdf else []),
            "--output", str(docx)
        ], check=True, cwd=ROOT)
        style_word_copy(docx, pdf)
        outputs = [md, docx]
        if pdf:
            pdf_path = export_pdf(office, docx)
            outputs.append(pdf_path)
            if publish:
                from web import build_site

                build_site(output, pdf_path, edition, pages, refs, web_index)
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
    commands.add_parser("publish", help="build the Quarto Book and package the printable PDF")
    args = parser.parse_args()
    try:
        publish = args.command == "publish"
        pdf = publish or getattr(args, "pdf", False)
        edition, parts, refs, coverage = load_project(for_publication=pdf)
        if args.command != "check":
            build(edition, parts, refs, coverage, pdf, publish)
    except (ValueError, KeyError, OSError, subprocess.SubprocessError) as error:
        sys.exit(f"Space Primer: {error}")


if __name__ == "__main__":
    main()
