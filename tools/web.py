"""Generate and render the Quarto Book from the validated manuscript."""
from collections import defaultdict
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unicodedata


HEADING = re.compile(r"^(#{1,6})\s+(.+)$")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
HEADING_ATTRIBUTES = re.compile(r"\s+\{[^{}]+\}$")
PDF = "space-primer.pdf"


def markdown_label(text):
    return re.sub(r"([\\`*_\[\]<>])", r"\\\1", text)


def passages(lines):
    """Identify headings, named pipe-table rows, and paragraph starts."""
    paragraph = []
    fence = None
    for index, line in enumerate(lines + [""]):
        heading = HEADING.match(line)
        if paragraph and (not line.strip() or heading or line.startswith("|") or FENCE.match(line)):
            yield paragraph[0][0], "paragraph", "", " ".join(value for _, value in paragraph)
            paragraph.clear()
        if marker := FENCE.match(line):
            if fence is None:
                fence = marker[1]
            elif marker[1][0] == fence[0] and len(marker[1]) >= len(fence):
                fence = None
            continue
        if fence:
            continue
        if heading:
            yield index, "heading", heading[2], heading[2]
        elif line.startswith("|"):
            first = line.split("|", 2)[1].strip()
            if first and not re.fullmatch(r"[:\s-]+", first):
                yield index, "row", first, line
        elif line.strip():
            paragraph.append((index, line))


def words(text):
    text = unicodedata.normalize("NFKC", text.casefold())
    return " " + " ".join(re.findall(r"[^\W_]+", text)) + " "


def destination(name, aliases, candidates):
    terms = [words(term) for term in [name, *aliases]]
    matches = []
    for path, index, kind, label, text in candidates:
        label = words(label)
        text = words(text)
        ranks = [
            (label == term, term in label, order == 0, text.strip().startswith(term.strip()),
             text.count(term))
            for order, term in enumerate(terms)
            if term.strip() and term in text
        ]
        if ranks:
            matches.append((max(ranks), path, index, kind))
    if matches:
        _, path, index, kind = max(matches, key=lambda match: match[0])
        return path, index, kind
    return None


def name_index(records, pages):
    candidates = {}
    for path, lines in pages.items():
        if path.parent.name == "chapters":
            candidates[int(path.name.split("-", 1)[0])] = [
                (path, *passage) for passage in passages(lines)
            ]

    entries = []
    anchors = defaultdict(dict)
    used_ids = set()
    available = [item for chapter in candidates.values() for item in chapter]
    ordered = sorted(records, key=lambda record: record["Name"].casefold())
    for record in ordered:
        name = record["Name"].strip()
        aliases = record["Acronym or former name"].strip()
        terms = [re.sub(r"^(?:formerly|pre-launch)\s+", "", alias.strip(), flags=re.I)
                 for alias in aliases.split("/") if alias.strip()]
        chapters = [int(number) for number in re.findall(r"\d+", record["Covered in this draft (chapters)"])]
        # Look in the recorded chapters first. Some names occur before the
        # register assigns them coverage, so also look in the full web edition.
        preferred = [item for number in chapters for item in candidates.get(number, [])]
        match = destination(name, terms, preferred) or destination(name, terms, available)
        href = None
        if match:
            path, index, kind = match
            slug = "-".join(words(name).split()) or "entry"
            # Group names found in the same passage under its first anchor.
            if index not in anchors[path]:
                anchor = f"lookup-{slug}"
                suffix = 2
                while anchor in used_ids:
                    anchor = f"lookup-{slug}-{suffix}"
                    suffix += 1
                used_ids.add(anchor)
                anchors[path][index] = kind, anchor
            _, anchor = anchors[path][index]
            href = f"{path.stem}.qmd#{anchor}"
        elif chapters:
            path = next((path for path in pages if path.parent.name == "chapters"
                         and int(path.name.split("-", 1)[0]) in chapters), None)
            if path:
                href = f"{path.stem}.qmd"

        label = f"{name} ({aliases})" if aliases else name
        detail = record["Glossary definition"].strip()
        entries.append((name, label, detail, href))
        for term in terms:
            if words(term) != words(name):
                entries.append((term, f"{term} — {name}", detail, href))

    for path, locations in anchors.items():
        for index, (kind, anchor) in sorted(locations.items(), reverse=True):
            line = pages[path][index]
            if kind == "row":
                left, cell, rest = line.split("|", 2)
                pages[path][index] = f"{left}| [{cell.strip()}]{{#{anchor}}} |{rest}"
            else:
                if kind == "heading":
                    index += 1
                pages[path][index:index] = [f'<span id="{anchor}"></span>', ""]
    sections = ["# Name and acronym index {.unnumbered}", "",
                "Names, abbreviations, and former names from the coverage register. "
                "Linked entries open the relevant passage or chapter."]
    printed = ["# Name and acronym index", "", "Names, abbreviations, and former names in alphabetical order. Chapter numbers identify where to read more."]
    letter = None
    for term, label, detail, href in sorted(entries, key=lambda entry: entry[0].casefold()):
        initial = term[0].upper()
        if initial != letter:
            sections.extend(["", f"## {initial}", ""])
            printed.extend(["", f"## {initial}", ""])
            letter = initial
        label = markdown_label(label)
        locator = f" (Chapter {int(href.split('-', 1)[0])})" if href else ""
        printed.append(f"- **{label}**{locator} — {markdown_label(detail)}")
        if href:
            label = f"[{label}]({href})"
        sections.append(f"- {label}" + (f" — {markdown_label(detail)}" if detail else ""))
    return "\n".join(sections), "\n".join(printed)


def build_site(output, pdf, edition, pages, refs, index):
    quarto = shutil.which("quarto")
    if not quarto:
        raise ValueError("The web edition needs Quarto on PATH.")
    if len({path.stem for path in pages}) != len(pages) or {
        "index", "name-index", "sources"
    }.intersection(path.stem for path in pages):
        raise ValueError("Manuscript filenames must give each web page a unique URL.")
    titles = {}
    for path, lines in pages.items():
        if not lines or not lines[0].startswith("# "):
            raise ValueError(f"{path.name}: a web page needs an opening level-one heading.")
        titles[path] = HEADING_ATTRIBUTES.sub("", lines[0][2:])
    with tempfile.TemporaryDirectory(dir=output) as temporary:
        project = output / "web"
        staging = Path(temporary)
        site = staging / "site"
        chapters = ["index.qmd", *(path.with_suffix(".qmd").name for path in pages if path.parent.name == "chapters")]
        appendices = [path.with_suffix(".qmd").name for path in pages if path.parent.name == "appendices"]
        config = {
            "project": {"type": "book", "output-dir": site.name, "resources": [PDF]},
            "filters": [str(Path(__file__).resolve().with_name("chapter-links.lua"))],
            "book": {
                "title": edition["title"],
                "search": True,
                "chapters": chapters,
                "appendices": [*appendices, "name-index.qmd", "sources.qmd"],
            },
            "format": {"html": {"number-sections": False, "toc": True, "anchor-sections": True}},
        }
        # JSON is valid YAML and avoids an extra generator dependency.
        (staging / "_quarto.yml").write_text(json.dumps(config, indent=2), encoding="utf-8")
        for path, lines in pages.items():
            # The manuscript already carries the planned numbers.
            if HEADING_ATTRIBUTES.search(lines[0]):
                lines[0] = lines[0][:-1] + " .unnumbered}"
            else:
                lines[0] += " {.unnumbered}"
            (staging / path.with_suffix(".qmd").name).write_text("\n".join(lines) + "\n", encoding="utf-8")
        chapter_links = "\n".join(
            f"- [{markdown_label(title)}]({path.stem}.qmd)"
            for path, title in titles.items() if path.parent.name == "chapters"
        )
        cutoff = edition["evidence_cutoff"]
        title = json.dumps(f"# {edition['title']} {{.unnumbered}}")
        (staging / "index.qmd").write_text(
            f"---\ntitle: {title}\n---\n\n"
            "A reference on space organizations, missions, systems, and policy for military astronautics faculty.\n\n"
            f"**Evidence cutoff** {cutoff}\n\n"
            f'[Download printable PDF]({PDF}){{.btn .btn-primary download="{PDF}"}}\n\n'
            f"## Written chapters\n\n{chapter_links}\n\n"
            "[Name and acronym index](name-index.qmd) · [Sources](sources.qmd)\n",
            encoding="utf-8",
        )
        (staging / "name-index.qmd").write_text(index + "\n", encoding="utf-8")
        (staging / "sources.qmd").write_text(f"# Sources {{.unnumbered}}\n\n{refs}\n", encoding="utf-8")
        shutil.copyfile(pdf, staging / PDF)
        subprocess.run([quarto, "render"], cwd=staging, check=True)
        if project.exists():
            shutil.rmtree(project)
        site.rename(project)
    print("Built build/web with the printable PDF")
