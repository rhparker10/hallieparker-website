import sys
sys.path.insert(0, '/home/claude/hal-site')
from site_common import (logomark_svg, logotype_svg, icon_wave, icon_heart, icon_compass, icon_shield, icon_leaf,
                          line_border_svg, ph, font_face_calsans,
                          WINE, BABY_BLUE, PEACH, GOLD, BRONZE, CREAM)

# "Peach Bright" look — Peach logomark + logotype, Cal Sans / Nunito Sans,
# asymmetric photo-left hero, pill cards, striped dividers.

with open('/home/claude/hal-site/assets/stock_11338_b64.txt') as f:
    STOCK_HERO = f.read()

LOGOMARK = logomark_svg(PEACH, w=70, h=80)
LOGOTYPE = logotype_svg(PEACH, w=210, h=40)
LOGOTYPE_FOOTER = logotype_svg(CREAM, w=170, h=33)

def navlink(href, label, active):
    weight = '800' if active else '700'
    underline = f'border-bottom:2px solid {PEACH};' if active else ''
    return f'<a href="{href}" style="font-weight:{weight}; font-size:15.5px; {underline} padding-bottom:3px;">{label}</a>'

def card(icon, title, body, full=False):
    span = 'grid-column: 1 / -1;' if full else ''
    return f'''<div class="card" style="{span}">
      <div style="width:54px; height:54px; border-radius:50%; background:#ffe6da; display:flex; align-items:center; justify-content:center;">{icon}</div>
      <h3 style="font-size:20px; color:{WINE}; margin-top:18px;">{title}</h3>
      <p style="font-size:15.5px; line-height:1.65; color:#5a4038; margin-top:10px;">{body}</p>
    </div>'''

def step_card(n, title, body):
    return f'''<div class="card">
      <div style="font-family:'Nunito Sans',sans-serif; font-weight:800; color:{PEACH}; font-size:22px;">{n}</div>
      <h3 style="font-size:19px; color:{WINE}; margin-top:10px;">{title}</h3>
      <p style="font-size:15px; line-height:1.65; color:#5a4038; margin-top:8px;">{body}</p>
    </div>'''

NAV = f'''<div style="width:100%; padding: 26px 0;">
    <div class="container" style="display:flex; align-items:center; justify-content:space-between;">
      <a href="index.html" style="display:flex; align-items:center; gap:12px;">{LOGOMARK}{LOGOTYPE}</a>
      <div class="nav-links" style="display:flex; align-items:center; gap:36px;">
        {navlink('about.html', 'About', False)}
        {navlink('emdr.html', 'EMDR', True)}
        {navlink('faq.html', 'FAQ', False)}
        {navlink('contact.html', 'Contact', False)}
      </div>
      <a href="contact.html" class="btn-primary" style="padding:12px 24px; font-size:14.5px;">Book a Consult</a>
    </div>
  </div>'''

FOOTER = f'''<div style="width:100%; background:{CREAM}; padding:48px 0;">
    <div class="container" style="display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:20px;">
      <div style="display:flex; align-items:center; gap:14px;">
        <div style="transform:scale(0.6); transform-origin:left center;">{LOGOMARK}</div>
        <span style="font-size:14px; color:#8a746b;">&copy; 2026 Hallie Parker, {ph('license type — e.g. LMFT/LCSW')}</span>
      </div>
      <div class="nav-links" style="display:flex; align-items:center; gap:20px; font-size:14px; font-weight:700;">
        <a href="index.html">Home</a><a href="about.html">About</a><a href="faq.html">FAQ</a><a href="contact.html">Contact</a>
      </div>
      <div style="display:flex; align-items:center; gap:22px; font-size:14.5px; font-weight:700;">
        <span>{ph('contact email')}</span>
        <span>{ph('instagram handle')}</span>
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
  <link href="https://fonts.googleapis.com/css2?family=Nunito+Sans:ital,wght@0,400;0,600;0,700;0,800;1,400&display=swap" rel="stylesheet">
  <style>
    ''' + font_face_calsans() + '''
    * { box-sizing: border-box; }
    body { margin: 0; background: ''' + CREAM + '''; color: #3a2620; }
    h1, h2, h3, h4 { font-family: 'Cal Sans', 'Segoe UI', sans-serif; font-weight: 400; margin: 0; letter-spacing: 0.2px; }
    p, span, a, li, button { font-family: 'Nunito Sans', 'Segoe UI', sans-serif; }
    a { color: ''' + WINE + '''; text-decoration: none; }
    a:hover { color: ''' + PEACH + '''; }
    .container { max-width: 1160px; margin: 0 auto; padding: 0 48px; }
    .eyebrow { font-family: 'Nunito Sans', sans-serif; font-weight: 800; letter-spacing: 1.4px; text-transform: uppercase; font-size: 13px; color: ''' + PEACH + '''; }
    .btn-primary { display: inline-flex; align-items: center; gap: 8px; background: ''' + PEACH + '''; color: ''' + WINE + '''; font-family: 'Nunito Sans', sans-serif; font-weight: 800; font-size: 16px; padding: 15px 32px; border-radius: 999px; border: none; cursor: pointer; }
    .btn-secondary-inverse { display: inline-flex; align-items: center; gap: 8px; background: ''' + CREAM + '''; color: ''' + WINE + '''; font-family: 'Nunito Sans', sans-serif; font-weight: 800; font-size: 16px; padding: 15px 32px; border-radius: 999px; border: none; cursor: pointer; }
    .card { background: #ffffff; border-radius: 26px; padding: 30px 26px; }
    @media (max-width: 900px) {
      .container { padding: 0 24px; }
      .hero-grid { grid-template-columns: 1fr !important; }
      .cards-grid { grid-template-columns: 1fr !important; }
      .nav-links { display: none !important; }
      h1 { font-size: 34px !important; line-height: 1.2 !important; }
      h2 { font-size: 27px !important; }
    }
  </style>
</helmet>

<div style="width:100%; background:''' + CREAM + '''; overflow:hidden;">

  ''' + NAV + '''

  <div class="container" style="padding: 16px 48px 72px;">
    <div class="hero-grid" style="display:grid; grid-template-columns: 1.25fr 1fr; gap:52px; align-items:center;">
      <div style="position:relative;">
        <div style="position:absolute; width:118%; height:112%; background:''' + PEACH + '''; opacity:0.16; border-radius:48px; top:-16px; left:-22px; z-index:0;"></div>
        <div style="position:relative; z-index:1; border-radius:44px; overflow:hidden; box-shadow:0 24px 48px rgba(77,5,12,0.14);">
          <img src="stock_hero.jpg" style="display:block; width:100%; height:400px; object-fit:cover; object-position:50% 32%;">
        </div>
        <div style="position:absolute; z-index:2; right:-14px; top:-14px; background:#ffffff; border-radius:50%; padding:12px; box-shadow:0 8px 20px rgba(77,5,12,0.16);">
          ''' + logomark_svg(WINE, w=42, h=48) + '''
        </div>
      </div>
      <div>
        <div class="eyebrow" style="margin-bottom:16px;">EMDR Therapy</div>
        <h1 style="font-size:42px; line-height:1.18; color:''' + WINE + ''';">A structured way to move through what&rsquo;s stuck</h1>
        <p style="font-size:16.5px; line-height:1.7; color:#5a4038; margin:20px 0 0;">
          EMDR (Eye Movement Desensitization and Reprocessing) helps your brain reprocess distressing memories and experiences, so they stop feeling as raw or ever-present &mdash; without needing to relive every detail out loud.
        </p>
        <p style="font-size:15.5px; line-height:1.65; color:#5a4038; margin-top:14px;">
          ''' + ph('add a paragraph in your own words on why you use EMDR and what makes it different from talk therapy alone') + '''
        </p>
      </div>
    </div>
  </div>

  ''' + line_border_svg(PEACH, WINE, height=24) + '''

  <div style="width:100%; background:#ffffff; padding:80px 0;">
    <div class="container">
      <div style="max-width:640px; margin:0 auto; text-align:center;">
        <div class="eyebrow" style="justify-content:center; display:flex;">What to expect</div>
        <h2 style="font-size:34px; color:''' + WINE + '''; margin-top:12px;">How a session works</h2>
      </div>
      <div class="cards-grid" style="display:grid; grid-template-columns:repeat(4, minmax(0,1fr)); gap:22px; margin-top:44px;">
        ''' + step_card('01', 'A steady start', ph('check-in / grounding / setting an intention')) + '''
        ''' + step_card('02', 'Identifying the target', ph('how you and the client pick what to work on')) + '''
        ''' + step_card('03', 'Guided reprocessing', ph('the bilateral stimulation process, plainly and reassuringly')) + '''
        ''' + step_card('04', 'Closing &amp; grounding', ph('how you close sessions and support clients between them')) + '''
      </div>
    </div>
  </div>

  ''' + line_border_svg(WINE, PEACH, height=14) + '''

  <div class="container" style="padding:84px 48px;">
    <div style="max-width:640px; margin:0 auto; text-align:center;">
      <div class="eyebrow" style="justify-content:center; display:flex;">Who this helps</div>
      <h2 style="font-size:34px; color:''' + WINE + '''; margin-top:12px;">What EMDR can help with</h2>
    </div>
    <div class="cards-grid" style="display:grid; grid-template-columns:repeat(2, minmax(0,1fr)); gap:26px; margin-top:48px;">
      ''' + card(icon_wave(WINE), ph('Single-incident trauma'), ph('1–2 sentences on who this helps')) + '''
      ''' + card(icon_heart(WINE), ph('Anxiety & panic'), ph('1–2 sentences on who this helps')) + '''
      ''' + card(icon_compass(WINE), ph('Complex / developmental trauma'), ph('1–2 sentences on who this helps')) + '''
      ''' + card(icon_shield(WINE), ph('Grief & loss'), ph('1–2 sentences on who this helps')) + '''
      ''' + card(icon_leaf(WINE), ph('Life transitions'), ph('1–2 sentences on who this helps'), full=True) + '''
    </div>
    <p style="text-align:center; font-size:15px; color:#8a746b; margin-top:40px;">
      Sessions are offered ''' + ph('in-person / virtual') + ''', typically ''' + ph('session length & frequency') + '''.
    </p>
  </div>

  <div style="width:100%; background:''' + WINE + '''; padding:84px 0;">
    <div class="container" style="text-align:center; max-width:640px;">
      <h2 style="font-size:32px; color:''' + CREAM + ''';">Wondering if EMDR is right for you?</h2>
      <p style="font-size:16.5px; line-height:1.6; color:#f7d9c8; margin-top:14px;">A free 15-minute consultation is a low-pressure way to find out.</p>
      <div style="margin-top:28px;">
        <a href="contact.html" class="btn-secondary-inverse">Book a Free Consultation</a>
      </div>
    </div>
  </div>

  ''' + FOOTER + '''

</div>
</x-dc>
</body>
</html>
'''

HTML = HTML.replace('stock_hero.jpg', 'data:image/jpeg;base64,' + STOCK_HERO)

with open('/home/claude/hal-site/EMDR.dc.html', 'w') as f:
    f.write(HTML)
print('EMDR wrote', len(HTML), 'bytes')
