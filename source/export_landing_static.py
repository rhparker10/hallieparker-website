"""
Exports ComingSoon.dc.html into a clean, standalone, production-ready
index.html (same approach as export_static.py, but for the holding page).
"""
import re, os

SRC = '/home/claude/hal-site/ComingSoon.dc.html'
OUT = '/home/claude/hal-site/dist_landing/index.html'

with open(SRC) as f:
    src = f.read()

head_match = re.search(r'<head>(.*?)</head>', src, re.S)
head_content = head_match.group(1)
head_content = head_content.replace('<script src="./support.js"></script>', '').strip()
head_content = head_content.replace('<meta charset="utf-8">', '', 1).strip()

helmet_match = re.search(r'<helmet>(.*?)</helmet>', src, re.S)
helmet_content = helmet_match.group(1).strip()

body_match = re.search(r'</helmet>(.*?)</x-dc>', src, re.S)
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

os.makedirs('/home/claude/hal-site/dist_landing', exist_ok=True)
with open(OUT, 'w') as f:
    f.write(doc)

print(f'wrote {OUT} — {len(doc):,} bytes')
