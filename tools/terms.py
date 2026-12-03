"""Reader-facing affiliations and glossary links shared by the two editions."""
import hashlib
import re
import unicodedata
from pathlib import Path
from xml.dom import minidom
from zipfile import ZipFile


PALETTE = {
    "us-government": ("U.S. government / military", "#174C95"),
    "us-industry": ("U.S. industry", "#176633"),
    "allied": ("Allied government / industry", "#69348A"),
    "china-russia": ("China / Russia", "#A02929"),
    "other": ("Other", "#444444"),
}
ROOT = Path(__file__).resolve().parents[1]


def aliases(record):
    return [re.sub(r"^(?:formerly|pre-launch)\s+", "", alias.strip(), flags=re.I)
            for alias in record["Acronym or former name"].split("/") if alias.strip()]


def term_id(name):
    text = unicodedata.normalize("NFKD", name.casefold())
    slug = "-".join(re.findall(r"[a-z0-9]+", text))
    # Keep Word bookmarks within 40 characters as well as unique in HTML.
    if len(slug) > 30 or not slug:
        slug = slug[:22] + "-" + hashlib.sha256(name.encode()).hexdigest()[:7]
    return "term-" + slug


def style_name(group):
    return "Primer" + group.title().replace("-", "")


def legend():
    items = "".join(f'<li class="term-{key}">{label}</li>' for key, (label, _) in PALETTE.items())
    return f'<div class="term-legend"><strong>Term colors</strong><ul>{items}</ul></div>'


def stylesheet():
    colors = "\n".join(f'.term-{key}, a.term-{key}:visited, .term-{key} a, .term-{key} strong {{color: {color}; font-weight: 400}}'
                       for key, (_, color) in PALETTE.items())
    return colors + """
.term-legend { margin: 1rem 0; padding: .75rem 0; border-top: 1px solid #ccc; font-size: .85rem; text-align: left }
.term-legend ul { list-style: none; padding: 0; margin: .35rem 0 0 }
.term-legend li { margin: .15rem 0 }
a[class*="term-"] { text-decoration: none }
a[class*="term-"]:hover, a[class*="term-"]:focus-visible { text-decoration: underline }
@media (max-width: 767px) {
  main table.table { display: block; max-width: 100%; overflow-x: auto }
  #quarto-sidebar { max-width: 100% }
  #quarto-sidebar .sidebar-item-container { white-space: normal }
}
"""


def style_word_copy(docx, printable):
    """Apply the shared palette to Pandoc character styles and set print pagination."""
    replacement = docx.with_suffix(".styled.docx")
    with ZipFile(docx) as source, ZipFile(replacement, "w") as target:
        for item in source.infolist():
            data = source.read(item)
            if item.filename == "word/styles.xml":
                # Preserve all namespace declarations and compatibility attributes.
                styles = minidom.parseString(data)
                colors = {style_name(key): color[1:] for key, (_, color) in PALETTE.items()}
                for style in styles.getElementsByTagName("w:style"):
                    style_id = style.getAttribute("w:styleId")
                    if printable and style_id in {"Heading1", "TOCHeading"}:
                        props = style.getElementsByTagName("w:pPr")[0]
                        flag = styles.createElement("w:pageBreakBefore")
                        flag.setAttribute("w:val", "1" if style_id == "Heading1" else "0")
                        following = next((child for child in props.childNodes
                                          if child.nodeName not in {"w:pStyle", "w:keepNext", "w:keepLines"}), None)
                        props.insertBefore(flag, following)
                    if printable and style_id == "BodyText":
                        spacing = style.getElementsByTagName("w:spacing")[0]
                        spacing.setAttribute("w:before", "100")
                        spacing.setAttribute("w:after", "100")
                    color = colors.get(style_id)
                    if color:
                        props = style.getElementsByTagName("w:rPr")
                        props = props[0] if props else style.appendChild(styles.createElement("w:rPr"))
                        node = props.appendChild(styles.createElement("w:color"))
                        node.setAttribute("w:val", color)
                        for tag in ("w:b", "w:bCs"):
                            for bold in list(props.getElementsByTagName(tag)):
                                props.removeChild(bold)
                            bold = props.appendChild(styles.createElement(tag))
                            bold.setAttribute("w:val", "0")
                data = styles.toxml(encoding="utf-8")
            elif item.filename == "word/document.xml":
                document = minidom.parseString(data)
                ends = {node.getAttribute("w:id"): node
                        for node in document.getElementsByTagName("w:bookmarkEnd")}
                for start in list(document.getElementsByTagName("w:bookmarkStart")):
                    # Pandoc wraps a whole section in a body-level bookmark.
                    # LibreOffice can export its destination at the section's
                    # end. Place a point bookmark at the heading instead.
                    if start.parentNode.nodeName != "w:body":
                        continue
                    heading = start.nextSibling
                    while heading and heading.nodeType == heading.TEXT_NODE:
                        heading = heading.nextSibling
                    if not heading or heading.nodeName != "w:p":
                        continue
                    styles = heading.getElementsByTagName("w:pStyle")
                    if not styles or not styles[0].getAttribute("w:val").startswith("Heading"):
                        continue
                    end = ends[start.getAttribute("w:id")]
                    first = next((child for child in heading.childNodes if child.nodeName != "w:pPr"), None)
                    start.parentNode.removeChild(start)
                    end.parentNode.removeChild(end)
                    heading.insertBefore(start, first)
                    heading.insertBefore(end, first)
                data = document.toxml(encoding="utf-8")
            target.writestr(item, data)
    replacement.replace(docx)


def normalize(text):
    return re.sub(r"\s+", " ", text.translate(str.maketrans("’‑–", "'--"))).casefold()


class TermMatcher:
    def __init__(self, records):
        self.entries = {}
        self.references = {}
        labels = set()
        for record in records:
            name = record["Name"]
            if reference := record.get("Reference passage", "").strip():
                self.references[term_id(name)] = reference
            variants = [name, *aliases(record), *record["Mention variants"].split("|")]
            for label in set(v.strip() for v in variants if v.strip()):
                key = normalize(label)
                pair = (name, record["Affiliation"])
                if pair not in self.entries.setdefault(key, []):
                    self.entries[key].append(pair)
                labels.add(label)

        patterns = []
        for label in sorted(labels, key=lambda x: (-len(x), x)):
            literal = re.escape(label.translate(str.maketrans("’‑–", "'--")))
            literal = literal.replace(r"\ ", r"\s+").replace("'", "['’]").replace(r"\-", "[-‑–]")
            # Preserve acronym case, including mixed-case short forms such as SpOC.
            sensitive = label.isupper() or (" " not in label and any(c.isupper() for c in label))
            patterns.append(literal if sensitive else f"(?i:{literal})")
        self.pattern = re.compile(r"(?<!\w)(?:" + "|".join(patterns) + r")(?!\w)")

    def link_target(self, anchor, web, in_index=False):
        """Use the authoritative reference passage in both editions when set."""
        if reference := self.references.get(anchor):
            path, section = reference.split("#", 1)
            return (Path(path).stem + ".html" if web else "") + "#" + section
        return ("name-index.html#" if web and not in_index else "#") + anchor

    def matches(self, text):
        for match in self.pattern.finditer(text):
            entries = self.entries[normalize(match[0])]
            if len(entries) == 1:
                name, group = entries[0]
            else:
                # 'Full name (short form)' identifies the sense locally.
                prefix = normalize(text[:match.start()]).rstrip(" (")
                resolved = [entry for entry in entries if prefix.endswith(normalize(entry[0]))]
                if resolved:
                    name, group = resolved[0]
                else:
                    yield match, "senses-" + term_id(match[0]), "other"
                    continue
            yield match, term_id(name), group
