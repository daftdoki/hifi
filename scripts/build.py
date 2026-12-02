#!/usr/bin/env python3
"""Usage: scripts/build.py

Wraps page.html, the page fragment, in a full HTML document and writes index.html,
the file GitHub Pages serves. Edit page.html, run this, and commit both files.

The fragment has no doctype, <html>, <head> or <body> because the claude.ai artifact
host adds them. The wrapper here copies that host's skeleton and reset so the page
looks the same in both places.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RESET = (
    ":root{color-scheme:light;padding-top:env(safe-area-inset-top,0px);"
    "padding-bottom:env(safe-area-inset-bottom,0px)}"
    "body{margin:0;font:14px system-ui,-apple-system,'Segoe UI',sans-serif}"
    "img{max-width:100%}[hidden]{display:none!important}"
)

src = (ROOT / "page.html").read_text(encoding="utf-8")
cut = src.index("</style>") + len("</style>")
head, body = src[:cut], src[cut:].lstrip("\n")
out = (
    "<!doctype html>\n<!-- Built from page.html by scripts/build.py. Do not edit. -->\n"
    '<html lang="en">\n<head>\n<meta charset="utf-8">\n'
    '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
    f"<style>{RESET}</style>\n{head}\n</head>\n<body>\n{body}"
)
if not out.endswith("\n"):
    out += "\n"
out += "</body>\n</html>\n"
(ROOT / "index.html").write_text(out, encoding="utf-8")
print(f"index.html: {len(out):,} bytes")
