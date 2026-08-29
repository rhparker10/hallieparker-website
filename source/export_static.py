"""
Exports Main.dc.html (the Claude Design canvas artboard source) into a clean,
standalone, production-ready index.html with no design-canvas scaffolding
(no <x-dc>/<helmet> wrapper tags, no support.js reference).

Run after every python3 build_onepage.py, before pushing to GitHub.
"""
import re

SRC = '/home/claude/hal-site/Main.dc.html'
OUT = '/home/claude/hal-site/dist/index.html'

with open(SRC) as f:
    src = f.read()

# 1. Head content = everything inside <head>...</head> in the outer document,
#    minus the <script src="./support.js"></script> line (canvas-only, would 404 live).
head_match = re.search(r'<head>(.*?)</head>', src, re.S)
assert head_match, 'could not find <head>...</head>'
head_content = head_match.group(1)
head_content = head_content.replace('<script src="./support.js"></script>', '').strip()
head_content = head_content.replace('<meta charset="utf-8">', '', 1).strip()

# 2. Strip any HTML tags inside <title>...</title> — <title> can only hold plain
#    text; the placeholder-span styling markup doesn't belong there.
def clean_title(m):
    raw = m.group(1)
    text = re.sub(r'<[^>]+>', '', raw)
    return f'<title>{text}</title>'
head_content = re.sub(r'<title>(.*?)</title>', clean_title, head_content, flags=re.S)

# 3. Helmet content (fonts + <style>) from inside <x-dc><helmet>...</helmet>.
helmet_match = re.search(r'<helmet>(.*?)</helmet>', src, re.S)
assert helmet_match, 'could not find <helmet>...</helmet>'
helmet_content = helmet_match.group(1).strip()

# 4. Body content = everything between </helmet> and </x-dc>.
body_match = re.search(r'</helmet>(.*?)</x-dc>', src, re.S)
assert body_match, 'could not find body content between </helmet> and </x-dc>'
body_content = body_match.group(1).strip()

doc = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{head_content}
{helmet_content}
</head>
<body>
{body_content}
</body>
</html>
'''

import os
os.makedirs('/home/claude/hal-site/dist', exist_ok=True)
with open(OUT, 'w') as f:
    f.write(doc)

print(f'wrote {OUT} — {len(doc):,} bytes')
