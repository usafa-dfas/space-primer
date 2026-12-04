"""Generate and render the Quarto Book from the validated manuscript."""
from collections import defaultdict
from terms import PALETTE, TermMatcher, aliases, term_id, style_name, legend, stylesheet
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


def definition_text(detail, matcher, current_name, web):
    """Glossary definitions can themselves refer to other entries."""
    parts = []
    end = 0
    for match, anchor, group in matcher.matches(detail):
        parts.append(markdown_label(detail[end:match.start()]))
        label = markdown_label(match[0])
        style = f".term-{group}" if web else f'custom-style="{style_name(group)}"'
        label = f"[{label}]{{{style}}}"
        if anchor != term_id(current_name):
            label = f"[{label}]({matcher.link_target(anchor, web, in_index=True)})"
        parts.append(label)
        end = match.end()
    parts.append(markdown_label(detail[end:]))
    return "".join(parts)


def name_index(records, pages):
    matcher = TermMatcher(records)
    candidates = {}
    for path, lines in pages.items():
        if path.parent.name == "chapters":
            candidates[int(path.name.split("-", 1)[0])] = [
                (path, *passage) for passage in passages(lines)
            ]

    entries = []
    anchors = defaultdict(dict)
    used_ids = set()
    available = [(path, *passage) for path, lines in pages.items() for passage in passages(lines)]
    ordered = sorted(records, key=lambda record: record["Name"].casefold())
    for record in ordered:
        name = record["Name"].strip()
        alias_text = record["Acronym or former name"].strip()
        terms = aliases(record)
        chapters = [int(number) for number in re.findall(r"\d+", record["Covered in this draft (chapters)"])]
        # Look in the recorded chapters first. Some names occur before the
        # register assigns them coverage, so also look in the full web edition.
        preferred = [item for number in chapters for item in candidates.get(number, [])]
        lookup_terms = [*terms, *record["Mention variants"].split("|")]
        match = destination(name, lookup_terms, preferred) or destination(name, lookup_terms, available)
        href = None
        if reference := record.get("Reference passage", "").strip():
            filename, section = reference.split("#", 1)
            href = f"{Path(filename).stem}.qmd#{section}"
        elif match:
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

        label = f"{name} ({alias_text})" if alias_text else name
        detail = record["Glossary definition"].strip()
        entries.append((name, label, detail, href, record, True))
        # Reference concepts have one definition containing the full name and
        # abbreviations. Both remain searchable without duplicating the entry.
        for term in ([] if reference else terms):
            if words(term) != words(name):
                entries.append((term, f"{term} — {name}", detail, href, record, False))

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
    printed = ["# Name and acronym index", "", "Names, abbreviations, and former names in alphabetical order. Chapter numbers and appendix labels identify where to read more."]
    key = " · ".join(f'[{label}]{{custom-style="{style_name(group)}"}}'
                     for group, (label, _) in PALETTE.items())
    printed.extend(["", "Term colors in this edition", "", key])
    letter = None
    ambiguous = {variant: senses for variant, senses in matcher.entries.items() if len(senses) > 1}
    seen_labels = {term.casefold() for term, *_ in entries}
    if missing := ambiguous.keys() - seen_labels:
        raise ValueError("Ambiguous mention variants must also appear as index aliases: " + ", ".join(sorted(missing)))
    shown = set()
    for term, label, detail, href, record, canonical in sorted(entries, key=lambda entry: entry[0].casefold()):
        initial = term[0].upper()
        if initial != letter:
            sections.extend(["", f"## {initial}", ""])
            printed.extend(["", f"## {initial}", ""])
            letter = initial
        if term.casefold() in ambiguous and term.casefold() not in shown:
            heading = f"{term} has multiple meanings. The entries below define each use."
            for output in (sections, printed):
                output.append(f"- [{heading}]{{#senses-{term_id(term)}}}")
            shown.add(term.casefold())
        label = markdown_label(label)
        group = record["Affiliation"]
        anchor = " #" + term_id(record["Name"]) if canonical else ""
        print_label = f'[{label}]{{{anchor} custom-style="{style_name(group)}"}}'

        locator = ""
        if href:
            stem = href.split(".", 1)[0]
            source = next(path for path in pages if path.stem == stem)
            if source.parent.name == "chapters":
                locator = f" (Chapter {int(stem.split('-', 1)[0])})"
            else:
                locator = f" ({stem.replace('-', ' ').capitalize()} appendix)"
                if record.get("Reference passage"):
                    print_label = f"[{print_label}](#{href.split('#', 1)[1]})"
        printed.append(f"- {print_label}{locator} — {definition_text(detail, matcher, record['Name'], False)}")
        if href:
            label = f"[{label}]({href})"
        label = f"[{label}]{{.term-{group}{anchor}}}"
        sections.append(f"- {label}" + (f" — {definition_text(detail, matcher, record['Name'], True)}" if detail else ""))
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
        # Navigation labels must be plain text. Inferring them from rendered
        # headings can copy glossary links inside the sidebar's own link.
        navigation = {path: {"href": path.with_suffix(".qmd").name, "text": titles[path]}
                      for path in pages}
        chapters = ["index.qmd", *(navigation[path] for path in pages if path.parent.name == "chapters")]
        appendices = [navigation[path] for path in pages if path.parent.name == "appendices"]
        config = {
            "project": {"type": "book", "output-dir": site.name, "resources": [PDF]},
            "filters": [str(Path(__file__).resolve().with_name("chapter-links.lua")),
                        {"type": "json", "path": str(Path(__file__).resolve().with_name("glossary-filter.py"))}],
            "book": {
                "title": edition["title"],
                "search": True,
                "sidebar": {"footer": legend()},
                "chapters": chapters,
                "appendices": [*appendices, "name-index.qmd", "sources.qmd"],
            },
            "format": {"html": {"number-sections": False, "toc": True, "anchor-sections": True, "css": "terms.css"}},
        }
        # JSON is valid YAML and avoids an extra generator dependency.
        (staging / "_quarto.yml").write_text(json.dumps(config, indent=2), encoding="utf-8")
        (staging / "terms.css").write_text(stylesheet(), encoding="utf-8")
        for path, lines in pages.items():
            # The manuscript already carries the planned numbers.
            if HEADING_ATTRIBUTES.search(lines[0]):
                lines[0] = lines[0][:-1] + " .unnumbered}"
            else:
                lines[0] += " {.unnumbered}"
            (staging / path.with_suffix(".qmd").name).write_text("---\nprimer-glossary: true\n---\n\n" + "\n".join(lines) + "\n", encoding="utf-8")
        chapter_links = "\n".join(
            f"- [{markdown_label(title)}]({path.stem}.qmd)"
            for path, title in titles.items() if path.parent.name == "chapters"
        )
        appendix_links = "\n".join(
            f"- [{markdown_label(title)}]({path.stem}.qmd)"
            for path, title in titles.items() if path.parent.name == "appendices"
        )
        cutoff = edition["evidence_cutoff"]
        title = json.dumps(f"# {edition['title']} {{.unnumbered}}")
        (staging / "index.qmd").write_text(
            f"---\ntitle: {title}\n---\n\n"
            "A reference on space organizations, missions, systems, and policy for military astronautics faculty.\n\n"
            f"**Evidence cutoff** {cutoff}\n\n"
            f'[Download printable PDF]({PDF}){{.btn .btn-primary download="{PDF}"}}\n\n'
            f"## Written chapters\n\n{chapter_links}\n\n"
            f"## Reference appendices\n\n{appendix_links}\n\n"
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
