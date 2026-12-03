#!/usr/bin/env python3
"""Pandoc JSON filter. Match text after parsing so links, citations and IDs survive."""
import csv
import json
import re
import sys

from terms import PALETTE, ROOT, TermMatcher, style_name


def linked_text(text, matcher, web):
    result = []
    cursor = 0
    for match, anchor, group in matcher.matches(text):
        if cursor < match.start():
            result.extend(text_nodes(text[cursor:match.start()]))
        attr = ["", ["term-" + group], []]
        label = {"t": "Span", "c": [["", [], []], text_nodes(match[0])]}
        if not web:
            label = {"t": "Span", "c": [["", [], [["custom-style", style_name(group)]]], [label]]}
        target = matcher.link_target(anchor, web)
        result.append({"t": "Link", "c": [attr, [label], [target, PALETTE[group][0]]]})
        cursor = match.end()
    result.extend(text_nodes(text[cursor:]))
    return result


def text_nodes(text):
    return [{"t": "Space"} if token.isspace() else {"t": "Str", "c": token}
            for token in re.findall(r"\s+|\S+", text)]


def annotate(node, matcher, web):
    if isinstance(node, dict):
        if node.get("t") not in {"Link", "Image", "Code", "CodeBlock", "Math", "RawInline", "RawBlock"} and "c" in node:
            node["c"] = annotate(node["c"], matcher, web)
            if node.get("t") == "Strong":
                # Keep editorial emphasis on surrounding prose, but let defined
                # terms use their normal-weight character style in both editions.
                parts, bold = [], []
                for child in node["c"]:
                    if child.get("t") == "Link" and any(
                            cls.startswith("term-") for cls in child["c"][0][1]):
                        if bold:
                            parts.append({"t": "Strong", "c": bold})
                            bold = []
                        parts.append(child)
                    else:
                        bold.append(child)
                if parts:
                    if bold:
                        parts.append({"t": "Strong", "c": bold})
                    return {"t": "Span", "c": [["", [], []], parts]}
    elif isinstance(node, list):
        result = []
        buffer = []
        for child in node:
            if isinstance(child, dict) and child.get("t") in {"Str", "Space", "SoftBreak"}:
                buffer.append(child.get("c", " "))
            else:
                if buffer:
                    result.extend(linked_text("".join(buffer), matcher, web))
                    buffer.clear()
                result.append(annotate(child, matcher, web))
        if buffer:
            result.extend(linked_text("".join(buffer), matcher, web))
        return result
    return node


def main():
    doc = json.load(sys.stdin.buffer)
    web = sys.argv[1].startswith("html")
    if not web or doc["meta"].get("primer-glossary", {}).get("c") is True:
        with (ROOT / "data/coverage.csv").open(encoding="utf-8-sig", newline="") as source:
            matcher = TermMatcher(csv.DictReader(source))
        for block in doc["blocks"]:
            # Quarto passes navigation and title labels through hidden Divs.
            # Linking their terms would nest anchors inside sidebar links.
            if (web and block["t"] == "Div" and block["c"][0][0] in
                    {"quarto-navigation-envelope", "quarto-meta-markdown"}):
                continue
            if block["t"] == "Header" and block["c"][0] == 1 and block["c"][1][0] in {"name-and-acronym-index", "sources"}:
                break
            annotate(block, matcher, web)
    json.dump(doc, sys.stdout)


if __name__ == "__main__":
    main()
