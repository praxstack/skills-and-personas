#!/usr/bin/env python3
"""Embed a portable reading-theme picker in reviewed authored HTML.

This is an injector, not a sanitizer. It neither executes authored code nor
loads/inlines SVG, images or other references. Existing CSP is preserved;
hosts that block inline CSS/scripts continue to block the picker.
"""
from __future__ import annotations

import argparse
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import re
import shutil
import tempfile

ASSETS = Path(__file__).resolve().parents[1] / "assets" / "reading-themes"
START = "<!-- reading-themes:start -->"
END = "<!-- reading-themes:end -->"
# Match the elements we write, not just the markers, so that an authored comment
# which happens to use the marker text is never mistaken for our block.
BLOCK = re.compile(
    re.escape(START) + r'\s*<style id="reading-themes-style">.*?</style>'
    r'\s*<script id="reading-themes-data" type="application/json">.*?</script>'
    r'\s*<script id="reading-themes-script">.*?</script>\s*' + re.escape(END), re.S)

# Browsers read everything inside these elements as text, not as markup.
TEXT_ONLY = {"textarea", "title", "iframe", "noembed", "noframes", "xmp"}


class _Head(HTMLParser):
    def __init__(self, document: str):
        super().__init__(convert_charrefs=False)
        # HTMLParser.getpos() advances lines only at LF, not Unicode separators.
        self.line_offsets = [0] + [i + 1 for i, char in enumerate(document) if char == "\n"]
        self.head = None
        self.html = None
        self.metadata_end = 0
        self.first_content = None
        self.template_depth = 0
        self.text_element = None
        self.marker_starts = []

    def _offset(self):
        line, col = self.getpos()
        return self.line_offsets[line - 1] + col

    def handle_comment(self, data):
        # Comments are reported only in markup, never inside script or style text.
        # We never write inside a template, so a block found there is authored.
        inert = self.template_depth or self.text_element is not None
        if not inert and f"<!--{data}-->" == START:
            self.marker_starts.append(self._offset())

    def handle_startendtag(self, tag, attrs):
        # HTML ignores the slash in <template/>, so it still opens a template.
        self.handle_starttag(tag, attrs)

    def handle_endtag(self, tag):
        if self.text_element is not None:
            if tag == self.text_element:
                self.text_element = None
        elif tag == "template" and self.template_depth:
            self.template_depth -= 1

    def handle_data(self, data):
        content = data.lstrip("\ufeff \t\r\n\f")
        if self.first_content is None and content:
            self.first_content = self._offset() + len(data) - len(content)

    def handle_starttag(self, tag, attrs):
        if self.first_content is None:
            self.first_content = self._offset()
        if self.text_element is not None:
            return
        if tag in TEXT_ONLY:
            self.text_element = tag
        if tag == "template":
            self.template_depth += 1
        if self.template_depth:
            return  # Template contents are inert: a picker placed there never runs.
        end = self._offset() + len(self.get_starttag_text())
        if tag == "meta" and _is_early_metadata(dict(attrs)):
            self.metadata_end = max(self.metadata_end, end)
        if tag in ("head", "html") and getattr(self, tag) is None:
            setattr(self, tag, end)


def _is_early_metadata(values: dict) -> bool:
    """Return whether a meta tag declares the encoding or a CSP."""
    if "charset" in values:
        return True
    # An attribute written without a value is parsed as None.
    kind = (values.get("http-equiv") or "").strip().lower()
    if kind == "content-type":
        return "charset=" in re.sub(r"\s", "", values.get("content") or "").lower()
    return kind == "content-security-policy"


def _remove_block(document: str) -> str:
    """Remove our injected blocks, leaving marker text in authored content."""
    parser = _Head(document)
    parser.feed(document)
    for start in reversed(parser.marker_starts):
        match = BLOCK.match(document, start)
        if match:
            document = document[:start] + document[match.end():]
    return document


def _palette_css(palettes: list[dict]) -> str:
    rules = []
    for p in palettes:
        if not re.fullmatch(r"[a-z]+", p["id"]):
            raise ValueError("Unsafe palette ID")
        tokens = {key: p[key] for key in ("bg", "panel", "ink", "muted", "accent", "border")}
        tokens["blue"] = "#adc7e6" if p["group"] == "Night" else "#9ecbff"
        if any(not re.fullmatch(r"#[0-9a-fA-F]{6}", color) for color in tokens.values()):
            raise ValueError("Palette colors must be six-digit hex")
        body = ";".join(f"--rt-{key}:{color} !important" for key, color in tokens.items())
        rules.append(f':root[data-reading-theme="{p["id"]}"]{{{body}}}')
    return "\n".join(rules)


def embed_reading_themes(document: str) -> str:
    """Return reviewed authored HTML with one early, self-contained theme block.

    Re-injection replaces only our marked block. No references are fetched and
    no existing policies, scripts, media, geometry or content are rewritten.
    """
    document = _remove_block(document)
    data = json.loads((ASSETS / "themes.json").read_text(encoding="utf-8"))
    encoded = json.dumps(data, ensure_ascii=True, separators=(",", ":")).replace("<", "\\u003c")
    css = _palette_css(data["palettes"]) + "\n" + (ASSETS / "themes.css").read_text(encoding="utf-8")
    js = (ASSETS / "themes.js").read_text(encoding="utf-8").replace("</script", "<\\/script")
    block = (START + '\n<style id="reading-themes-style">\n' + css + '</style>\n'
             + '<script id="reading-themes-data" type="application/json">' + encoded + '</script>\n'
             + '<script id="reading-themes-script">\n' + js + '</script>\n' + END)
    parser = _Head(document)
    parser.feed(document)
    if parser.head is not None:
        position = max(parser.head, parser.metadata_end)
        return document[:position] + block + document[position:]
    # A headless document can omit both start tags while retaining its doctype.
    # Insert after the leading prolog, before actual content, to preserve mode.
    position = max(parser.html or 0, parser.metadata_end,
                   parser.first_content if parser.first_content is not None else len(document))
    return document[:position] + "<head>" + block + "</head>" + document[position:]


def _replace_file(path: Path, content: bytes) -> None:
    """Write beside the target, then swap, so an interruption keeps the original."""
    path = path.resolve()
    handle, name = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}.")
    try:
        with os.fdopen(handle, "wb") as temporary:
            temporary.write(content)
        if path.exists():
            shutil.copymode(path, name)
        else:
            umask = os.umask(0)
            os.umask(umask)
            os.chmod(name, 0o666 & ~umask)
        os.replace(name, path)
    except BaseException:
        os.unlink(name)
        raise


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("-o", "--output", required=True, type=Path)
    args = parser.parse_args()
    result = embed_reading_themes(args.input.read_bytes().decode("utf-8"))
    _replace_file(args.output, result.encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
