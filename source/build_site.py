#!/usr/bin/env python3
"""Build the live page.

Reads source/site/index.src.html, replaces each assets/<file>.png|jpg
reference with an inline base64 data URI, and writes dist/index.html.

Usage:
  python3 source/build_site.py            # writes dist/index.html
  python3 source/build_site.py OUTFILE    # writes OUTFILE instead (for testing)
"""
import base64
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / 'source' / 'site'
SRC = SITE / 'index.src.html'
OUT = ROOT / 'dist' / 'index.html'

REF = re.compile(r'assets/([A-Za-z0-9_.-]+\.(?:png|jpg))')


def inline(match):
    path = SITE / 'assets' / match.group(1)
    data = base64.b64encode(path.read_bytes()).decode('ascii')
    mime = 'image/png' if path.suffix == '.png' else 'image/jpeg'
    return f'data:{mime};base64,{data}'


def main():
    html = REF.sub(inline, SRC.read_text(encoding='utf-8'))
    target = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else OUT
    target.write_text(html, encoding='utf-8')
    print('wrote', target)


if __name__ == '__main__':
    main()
