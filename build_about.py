import sys
sys.path.insert(0, '/home/claude/hal-site')
from site_common import (logomark_svg, logotype_svg, icon_heart, icon_shield, icon_leaf, icon_compass,
                          line_border_svg, ph, font_face_calsans,
                          WINE, BABY_BLUE, PEACH, GOLD, BRONZE, CREAM)

# "Wine Editorial" look — reversed wine nav bar, Baby Blue logotype, all Courier
# Prime (typewriter feel), centered stacked hero, full-width photo banner.

with open('/home/claude/hal-site/assets/stock_11349_b64.txt') as f:
    STOCK_MOOD = f.read()

LOGOMARK = logomark_svg(WINE, w=64, h=73)
LOGOMARK_NAV = logomark_svg(BABY_BLUE, w=40, h=45)
LOGOTYPE_NAV = logotype_svg(BABY_BLUE, w=190, h=37)
LOGOTYPE_FOOTER = logotype_svg(CREAM, w=170, h=33)

def navlink(href, label, active):
    weight = '700' if active else '600'
    opacity = '1' if active else '0.75'
    underline = f'border-bottom:2px solid {BABY_BLUE};' if active else ''
    return f'<a href="{href}" style="font-weight:{weight}; font-size:14px; color:{CREAM}; opacity:{opacity}; {underline} padding-bottom:3px;">{label}</a>'

NAV = f'''<div style="width:100%; background:{WINE}; padding: 22px 0;">
    <div class="container" style="display:flex; align-items:center; justify-content:space-between;">
      <a href="index.html" style="display:flex; align-items:center; gap:12px;">{LOGOMARK_NAV}{LOGOTYPE_NAV}</a>
      <div class="nav-links" style="display:flex; align-items:center; gap:36px;">
        {navlink('about.html', 'About', True)}
        {navlink('emdr.html', 'EMDR', False)}
        {navlink('faq.html', 'FAQ', False)}
        {navlink('contact.html', 'Contact', False)}
      </div>
      <a href="contact.html" style="border:1.5px solid {BABY_BLUE}; color:{BABY_BLUE}; padding:9px 20px; border-radius:4px; font-weight:700; font-size:13.5px;">Book a Consult</a>
    </div>
  </div>'''

FOOTER = f'''<div style="width:100%; background:{WINE}; padding:48px 0;">
    <div class="container" style="display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:20px;">
      <div style="display:flex; align-items:center; gap:14px;">
        {LOGOTYPE_FOOTER}
        <span style="font-size:13px; color:{BABY_BLUE};">&copy; 2026 Hallie Parker, {ph('license type — e.g. LMFT/LCSW', '#7a2530', '#f3d9c9')}</span>
      </div>
      <div class="nav-links" style="display:flex; align-items:center; gap:20px; font-size:13px; font-weight:700;">
        <a href="index.html" style="color:{BABY_BLUE};">Home</a>
        <a href="emdr.html" style="color:{BABY_BLUE};">EMDR</a>
        <a href="faq.html" style="color:{BABY_BLUE};">FAQ</a>
        <a href="contact.html" style="color:{BABY_BLUE};">Contact</a>
      </div>
      <div style="display:flex; align-items:center; gap:22px; font-size:13.5px; font-weight:700; color:{CREAM};">
        <span>{ph('contact email', '#7a2530', '#f3d9c9')}</span>
        <span>{ph('instagram handle', '#7a2530', '#f3d9c9')}</span>
      </div>
    </div>
  </div>'''

HTML = '''<!doctype html>
<html>
<head>
  <meta charset="utf-8">
  <script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link href="https://fonts.googleapis.com/css2?family=Courier+Prime:ital,wght@0,400;0,700;1,400&display=swap" rel="stylesheet">
  <style>
    ''' + font_face_calsans() + '''
    * { box-sizing: border-box; }
    body { margin: 0; background: ''' + CREAM + '''; color: #3a2620; }
    h1, h2, h3, h4 { font-family: 'Cal Sans', 'Segoe UI', sans-serif; font-weight: 400; margin: 0; letter-spacing: 0.2px; }
    p, span, a, li, button { font-family: 'Courier Prime', monospace; }
    a { color: ''' + WINE + '''; text-decoration: none; }
    .container { max-width: 1040px; margin: 0 auto; padding: 0 48px; }
    .eyebrow { font-family: 'Courier Prime', monospace; font-weight: 700; letter-spacing: 3px; text-transform: uppercase; font-size: 12.5px; color: ''' + BRONZE + '''; }
    .btn-primary { display: inline-flex; align-items: center; gap: 8px; background: ''' + WINE + '''; color: ''' + CREAM + '''; font-family: 'Courier Prime', monospace; font-weight: 700; font-size: 15px; padding: 15px 30px; border-radius: 4px; border: none; cursor: pointer; }
    .card { background: #ffffff; border-radius: 6px; padding: 30px 26px; border: 1.5px solid #e6d8b8; }
    @media (max-width: 860px) {
      .container { padding: 0 24px; }
      .about-grid { grid-template-columns: 1fr !important; }
      .cards-grid { grid-template-columns: 1fr !important; }
      .nav-links { display: none !important; }
      h1 { font-size: 36px !important; line-height: 1.2 !important; }
      h2 { font-size: 26px !important; }
    }
  </style>
</helmet>

<div style="width:100%; background:''' + CREAM + '''; overflow:hidden;">

  ''' + NAV + '''

  <div class="container" style="padding: 84px 48px 0; text-align:center;">
    <div class="eyebrow" style="justify-content:center; display:flex;">About</div>
    <h1 style="font-size:48px; line-height:1.18; color:''' + WINE + '''; margin:20px auto 0; max-width:720px;">Hi, I&rsquo;m Hallie <span style="font-family:'Courier Prime',monospace; font-size:24px; color:#5a4038;">(she/they)</span></h1>
    <p style="font-size:17px; line-height:1.8; color:#5a4038; max-width:560px; margin:22px auto 0;">
      A licensed psychotherapist with a Master&rsquo;s in Social Welfare from UCLA, and a certified EMDR practitioner. ''' + ph('add a one-line summary of your approach') + '''
    </p>
  </div>

  <div class="container" style="padding: 52px 48px 0;">
    <div style="position:relative; border-radius:6px; overflow:hidden; border:6px solid ''' + WINE + ''';">
      <img src="hallie_2.jpg" style="display:block; width:100%; height:380px; object-fit:cover; object-position:50% 15%;">
      <div style="position:absolute; right:22px; bottom:-2px; background:''' + BABY_BLUE + '''; border-radius:8px 8px 0 0; padding:10px 14px 6px;">''' + LOGOMARK + '''</div>
    </div>
  </div>

  ''' + line_border_svg(BABY_BLUE, WINE, height=26) + '''

  <div class="container about-grid" style="display:grid; grid-template-columns: 0.85fr 1.15fr; gap:64px; align-items:start; padding:76px 48px;">
    <div style="position:relative;">
      <div style="position:relative; border-radius:6px; overflow:hidden; border:6px solid ''' + BABY_BLUE + ''';">
        <img src="hallie_1.jpg" style="display:block; width:100%; height:auto;">
      </div>
    </div>
    <div>
      <div class="eyebrow" style="margin-bottom:16px;">My story</div>
      <h2 style="font-size:32px; color:''' + WINE + ''';">How I got here</h2>
      <p style="font-size:16px; line-height:1.85; color:#5a4038; margin-top:20px;">
        ''' + ph('add your EMDR training, certifying body, years in practice, and what drew you to this work') + '''
      </p>
      <p style="font-size:16px; line-height:1.85; color:#5a4038; margin-top:16px;">
        ''' + ph('add a paragraph about your therapeutic style and approach, in your own words — warm, direct, collaborative, etc.') + '''
      </p>
    </div>
  </div>

  <div style="width:100%; position:relative;">
    <img src="stock_mood.jpg" style="display:block; width:100%; height:320px; object-fit:cover; object-position:50% 35%;">
    <div style="position:absolute; left:0; right:0; bottom:0; background:linear-gradient(0deg, rgba(77,5,12,0.72), rgba(77,5,12,0));  padding:28px 0;">
      <div class="container">
        <p style="font-family:'Cal Sans',sans-serif; font-size:20px; color:''' + CREAM + '''; max-width:520px;">&ldquo;Warm, communal, a little vintage-inspired&rdquo; &mdash; the feeling I want sessions to have, too.</p>
      </div>
    </div>
  </div>

  <div style="width:100%; background:#ffffff; padding:84px 0; border-top:1.5px solid #e6d8b8; border-bottom:1.5px solid #e6d8b8;">
    <div class="container">
      <div class="eyebrow" style="display:flex;">How I work</div>
      <h2 style="font-size:32px; color:''' + WINE + '''; margin-top:12px;">My approach</h2>
      <div class="cards-grid" style="display:grid; grid-template-columns:repeat(2, minmax(0,1fr)); gap:24px; margin-top:40px;">
        <div class="card">
          <div style="width:48px; height:48px; border-radius:4px; background:''' + BABY_BLUE + '''; display:flex; align-items:center; justify-content:center;">''' + icon_heart(WINE) + '''</div>
          <h3 style="font-size:18px; color:''' + WINE + '''; margin-top:16px;">Warm &amp; collaborative</h3>
          <p style="font-size:14.5px; line-height:1.7; color:#5a4038; margin-top:8px;">''' + ph('describe your relational style — how sessions actually feel') + '''</p>
        </div>
        <div class="card">
          <div style="width:48px; height:48px; border-radius:4px; background:''' + BABY_BLUE + '''; display:flex; align-items:center; justify-content:center;">''' + icon_shield(WINE) + '''</div>
          <h3 style="font-size:18px; color:''' + WINE + '''; margin-top:16px;">Trauma-informed</h3>
          <p style="font-size:14.5px; line-height:1.7; color:#5a4038; margin-top:8px;">''' + ph('note any specific frameworks, modalities, or training you draw on') + '''</p>
        </div>
        <div class="card">
          <div style="width:48px; height:48px; border-radius:4px; background:''' + BABY_BLUE + '''; display:flex; align-items:center; justify-content:center;">''' + icon_leaf(WINE) + '''</div>
          <h3 style="font-size:18px; color:''' + WINE + '''; margin-top:16px;">Paced to you</h3>
          <p style="font-size:14.5px; line-height:1.7; color:#5a4038; margin-top:8px;">''' + ph('describe how you pace EMDR work / client autonomy in sessions') + '''</p>
        </div>
        <div class="card">
          <div style="width:48px; height:48px; border-radius:4px; background:''' + BABY_BLUE + '''; display:flex; align-items:center; justify-content:center;">''' + icon_compass(WINE) + '''</div>
          <h3 style="font-size:18px; color:''' + WINE + '''; margin-top:16px;">Grounded &amp; direct</h3>
          <p style="font-size:14.5px; line-height:1.7; color:#5a4038; margin-top:8px;">''' + ph('anything else that captures how you show up with clients') + '''</p>
        </div>
      </div>
    </div>
  </div>

  <div class="container" style="padding:80px 48px;">
    <div class="eyebrow" style="display:flex;">Credentials</div>
    <h2 style="font-size:32px; color:''' + WINE + '''; margin-top:12px;">Education &amp; training</h2>
    <div style="margin-top:28px; display:flex; flex-direction:column;">
      <div style="padding:20px 0; border-bottom:1.5px solid #e6d8b8; display:flex; justify-content:space-between; gap:20px; flex-wrap:wrap;">
        <span style="font-weight:700; color:''' + WINE + '''; font-size:15.5px;">MSW, Social Welfare</span>
        <span style="color:#5a4038; font-size:14.5px;">University of California, Los Angeles</span>
      </div>
      <div style="padding:20px 0; border-bottom:1.5px solid #e6d8b8; display:flex; justify-content:space-between; gap:20px; flex-wrap:wrap;">
        <span style="font-weight:700; color:''' + WINE + '''; font-size:15.5px;">''' + ph('License type & number — e.g. LMFT #12345') + '''</span>
        <span style="color:#5a4038; font-size:14.5px;">''' + ph('state(s) licensed') + '''</span>
      </div>
      <div style="padding:20px 0;">
        <span style="font-weight:700; color:''' + WINE + '''; font-size:15.5px;">''' + ph('EMDR certification & training body — e.g. EMDRIA-Certified') + '''</span>
      </div>
    </div>
  </div>

  <div style="width:100%; background:''' + BABY_BLUE + '''; padding:64px 0;">
    <div class="container" style="text-align:center;">
      <h2 style="font-size:26px; color:''' + WINE + ''';">Curious if we&rsquo;re a good fit?</h2>
      <div style="margin-top:22px;">
        <a href="contact.html" class="btn-primary">Book a Free Consultation</a>
      </div>
    </div>
  </div>

  ''' + FOOTER + '''

</div>
</x-dc>
</body>
</html>
'''

HTML = HTML.replace('stock_mood.jpg', 'data:image/jpeg;base64,' + STOCK_MOOD)

with open('/home/claude/hal-site/About.dc.html', 'w') as f:
    f.write(HTML)
print('About wrote', len(HTML), 'bytes')
