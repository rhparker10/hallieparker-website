import sys
sys.path.insert(0, '/home/claude/hal-site')
from site_common import (logomark_fullcolor_svg, logotype_svg, line_border_svg, ph, font_face_calsans,
                          WINE, BABY_BLUE, PEACH, GOLD, BRONZE, CREAM, INK, INK_SOFT)

# Simple, whimsical-minimalist "coming soon" landing page — holds hallieparker.com's
# spot while the full site is still being finished, using real brand assets
# (Full Color logomark, Line Boarder checker stripe, Cal Sans/Courier Prime/Poppins).

LOGOMARK = logomark_fullcolor_svg(w=104, h=126)
LOGOTYPE = logotype_svg(WINE, w=280, h=54)

HTML = '''<!doctype html>
<html>
<head>
  <meta charset="utf-8">
  <title>Hallie Parker, EMDR Therapy | Coming Soon</title>
  <meta name="description" content="Hallie Parker, licensed EMDR therapist in San Diego, California. New website coming soon.">
  <script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link href="https://fonts.googleapis.com/css2?family=Courier+Prime:wght@400;700&family=Poppins:ital,wght@0,400;0,500;0,600;0,700;1,400&display=swap" rel="stylesheet">
  <style>
    ''' + font_face_calsans() + '''
    * { box-sizing: border-box; }
    html, body { margin: 0; height: 100%; }
    body {
      background: ''' + CREAM + ''';
      color: ''' + INK + ''';
      display: flex;
      align-items: center;
      justify-content: center;
      min-height: 100vh;
    }
    h1 { font-family: 'Cal Sans', 'Segoe UI', sans-serif; font-weight: 400; margin: 0; letter-spacing: 0.2px; }
    p, a, span { font-family: 'Poppins', 'Segoe UI', sans-serif; }
    a { color: ''' + WINE + '''; text-decoration: none; border-bottom: 1.5px solid ''' + PEACH + '''; }
    a:hover { color: ''' + BRONZE + '''; }
    .eyebrow {
      font-family: 'Courier Prime', monospace;
      font-weight: 700;
      letter-spacing: 3px;
      text-transform: uppercase;
      font-size: 13px;
      color: ''' + BRONZE + ''';
    }
    @media (max-width: 640px) {
      h1 { font-size: 30px !important; }
      .wrap { padding: 32px 24px !important; }
    }
  </style>
</helmet>

<div class="wrap" style="width:100%; max-width:640px; margin:0 auto; padding:56px 40px; text-align:center;">

  <div style="display:flex; justify-content:center; margin-bottom:6px;">''' + LOGOMARK + '''</div>
  <div style="display:flex; justify-content:center; margin-bottom:34px;">''' + LOGOTYPE + '''</div>

  ''' + line_border_svg(WINE, PEACH, height=12) + '''

  <div style="margin-top:36px;">
    <div class="eyebrow" style="margin-bottom:18px;">EMDR Therapy &middot; San Diego, CA</div>
    <h1 style="font-size:38px; line-height:1.28; margin-bottom:40px; color:''' + WINE + ''';">Coming Soon</h1>
  </div>

  ''' + line_border_svg(BABY_BLUE, GOLD, height=12) + '''

  <div style="margin-top:32px; font-size:13px; color:#8a746b;">
    &copy; 2026 Hallie Parker, LCSW
  </div>

</div>
</x-dc>
</body>
</html>
'''

with open('/home/claude/hal-site/ComingSoon.dc.html', 'w') as f:
    f.write(HTML)
print('ComingSoon wrote', len(HTML), 'bytes')
