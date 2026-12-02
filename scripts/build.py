#!/usr/bin/env python3
"""Usage: scripts/build.py

Wraps page.html, the page fragment, in a full HTML document and writes index.html,
the file GitHub Pages serves. Edit page.html, run this, and commit both files.

The fragment has no doctype, <html>, <head> or <body> because the claude.ai artifact
host adds them. The wrapper here is that host's skeleton, with the fragment inside <body>,
so the page is the same document in both places.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# The artifact host's skeleton, copied as served on 2026-12-01. The whole fragment goes inside <body>, as it does there.
HOST = (
    '<!doctype html><html lang="en"><head><meta charset="utf-8">'
    '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
    "<title>{title}</title>"
    # Not in the host skeleton: tells the browser and dark-mode extensions (Noir on iOS repainted the scene) that
    # the page is dark already.
    '<meta name="color-scheme" content="dark"><meta name="theme-color" content="#06090e">'
    "<style>:root{{color-scheme:light;box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);"
    "padding-bottom:env(safe-area-inset-bottom,0px)}}html{{scroll-padding-top:env(safe-area-inset-top,0px)}}"
    "body{{margin:0;padding:0;font:14px -apple-system,BlinkMacSystemFont,sans-serif;background:#fff;color:#000}}"
    "img{{max-width:100%}}[hidden]:not([hidden=until-found i]){{display:none!important}}</style></head><body>\n"
)

src = (ROOT / "page.html").read_text(encoding="utf-8")
title = src[src.index("<title>") + 7 : src.index("</title>")]
out = HOST.format(title=title) + "<!-- Built from page.html by scripts/build.py. Do not edit. -->\n" + src
if not out.endswith("\n"):
    out += "\n"
out += "</body></html>\n"
(ROOT / "index.html").write_text(out, encoding="utf-8")
print(f"index.html: {len(out.encode()):,} bytes")
