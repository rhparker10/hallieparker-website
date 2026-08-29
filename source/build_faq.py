import sys
sys.path.insert(0, '/home/claude/hal-site')
from site_common import (logomark_svg, logotype_svg, line_border_svg, ph, font_face_calsans,
                          WINE, BABY_BLUE, PEACH, GOLD, BRONZE, CREAM)

# "Baby Blue Calm" look — Baby Blue logomark + Bronze logotype, Cal Sans / Work
# Sans, full-bleed photo hero with scrim, minimal nav, single-column, calm.

with open('/home/claude/hal-site/assets/stock_11300_b64.txt') as f:
    STOCK_HERO = f.read()

LOGOMARK = logomark_svg(BABY_BLUE, w=52, h=59)
LOGOMARK_BADGE = logomark_svg(BRONZE, w=64, h=73)
LOGOTYPE = logotype_svg(BRONZE, w=180, h=35)

def qa(q, a):
    return f'''<div style="padding:22px 0; border-bottom:1.5px solid rgba(39,69,82,0.18); text-align:left;">
      <h3 style="font-size:17px; color:{WINE};">{q}</h3>
      <p style="font-size:15px; line-height:1.65; color:#274552; margin-top:8px;">{a}</p>
    </div>'''

FAQS = [
    ("What is EMDR therapy?", "EMDR is a structured therapy that uses guided bilateral stimulation &mdash; like eye movements or gentle tapping &mdash; to help your brain reprocess distressing memories so they carry less charge, without requiring you to narrate every detail out loud."),
    ("How many sessions will I need?", ph('this varies person to person — add your typical range or how you approach treatment length')),
    ("Do you accept insurance?", ph('add your insurance, private-pay, and rate information')),
    ("Do you offer virtual sessions?", ph('confirm virtual / in-person availability and any location or licensure restrictions')),
    ("What happens in a first session?", ph('describe your intake / consultation process')),
    ("Is EMDR evidence-based?", ph('add a short note on the research/evidence base if you want to include it')),
    ("What if I've never done trauma-focused therapy before?", ph('reassure first-timers — what you do to help people feel safe and paced')),
    ("How do I know if we're a good fit?", "The free 15-minute consultation is built for exactly this &mdash; a low-pressure way to ask questions before committing to anything."),
]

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
  <link href="https://fonts.googleapis.com/css2?family=Work+Sans:ital,wght@0,400;0,500;0,600;0,700;1,400&display=swap" rel="stylesheet">
  <style>
    ''' + font_face_calsans() + '''
    * { box-sizing: border-box; }
    body { margin: 0; background: ''' + BABY_BLUE + '''; color: #274552; }
    h1, h2, h3, h4 { font-family: 'Cal Sans', 'Segoe UI', sans-serif; font-weight: 400; margin: 0; letter-spacing: 0.2px; }
    p, span, a, li, button { font-family: 'Work Sans', 'Segoe UI', sans-serif; }
    a { color: ''' + WINE + '''; text-decoration: none; }
    a:hover { color: ''' + BRONZE + '''; }
    .container { max-width: 900px; margin: 0 auto; padding: 0 48px; }
    .eyebrow { font-family: 'Work Sans', sans-serif; font-weight: 600; letter-spacing: 2px; text-transform: uppercase; font-size: 13px; color: ''' + BRONZE + '''; }
    .btn-primary { display: inline-flex; align-items: center; gap: 8px; background: ''' + WINE + '''; color: #ffffff; font-family: 'Work Sans', sans-serif; font-weight: 600; font-size: 16px; padding: 16px 32px; border-radius: 10px; border: none; cursor: pointer; }
    .btn-secondary-inverse { display: inline-flex; align-items: center; gap: 8px; background: #ffffff; color: ''' + WINE + '''; font-family: 'Work Sans', sans-serif; font-weight: 600; font-size: 16px; padding: 16px 32px; border-radius: 10px; border: none; cursor: pointer; }
    .card { background: #ffffff; border-radius: 18px; padding: 26px 24px; }
    @media (max-width: 780px) {
      .container { padding: 0 24px; }
      .nav-links { display: none !important; }
      h1 { font-size: 32px !important; line-height: 1.24 !important; }
      h2 { font-size: 26px !important; }
      .hero-overlay-text { padding: 28px !important; }
    }
  </style>
</helmet>

<div style="width:100%; background:''' + BABY_BLUE + '''; overflow:hidden;">

  <div style="width:100%; padding: 22px 0; position:absolute; top:0; left:0; right:0; z-index:5;">
    <div class="container" style="display:flex; align-items:center; justify-content:space-between; max-width:1100px;">
      <a href="index.html" style="display:flex; align-items:center; gap:10px;">''' + LOGOMARK + logotype_svg('#ffffff', w=170, h=33) + '''</a>
      <div class="nav-links" style="display:flex; align-items:center; gap:26px;">
        <a href="about.html" style="color:#fff; font-weight:600; font-size:14px;">About</a>
        <a href="emdr.html" style="color:#fff; font-weight:600; font-size:14px;">EMDR</a>
        <a href="faq.html" style="color:#fff; font-weight:700; font-size:14px; border-bottom:2px solid #fff;">FAQ</a>
      </div>
      <a href="contact.html" style="background:#ffffff; color:''' + WINE + '''; padding:11px 22px; border-radius:8px; font-weight:600; font-size:14px;">Book a Consult</a>
    </div>
  </div>

  <div style="position:relative; width:100%; height:380px;">
    <img src="stock_hero.jpg" style="position:absolute; inset:0; width:100%; height:100%; object-fit:cover; object-position:50% 30%;">
    <div style="position:absolute; inset:0; background:linear-gradient(180deg, rgba(39,69,82,0.1) 0%, rgba(39,69,82,0.25) 40%, rgba(39,69,82,0.85) 100%);"></div>
    <div class="hero-overlay-text" style="position:absolute; left:0; right:0; bottom:0; padding:44px 56px; max-width:1100px; margin:0 auto;">
      <div class="eyebrow" style="color:''' + BABY_BLUE + ''';">Good to know</div>
      <h1 style="font-size:38px; line-height:1.2; color:#ffffff; margin-top:10px;">Frequently asked questions</h1>
      <p style="font-size:15.5px; line-height:1.6; color:#e7f3f8; max-width:520px; margin:12px 0 0;">Can&rsquo;t find what you&rsquo;re looking for? Reach out directly &mdash; happy to answer questions before you book.</p>
    </div>
  </div>

  ''' + line_border_svg(BABY_BLUE, BRONZE, height=18) + '''

  <div class="container" style="padding:64px 48px; background:''' + CREAM + ''';">
    <div class="card" style="padding:8px 30px;">
      ''' + ''.join(qa(q, a) for q, a in FAQS[:4]) + '''
    </div>
  </div>

  <div style="width:100%; background:''' + BABY_BLUE + '''; padding:20px 0 64px;">
    <div class="container">
      <div class="card" style="padding:8px 30px;">
        ''' + ''.join(qa(q, a) for q, a in FAQS[4:]) + '''
      </div>
    </div>
  </div>

  <div style="width:100%; background:''' + CREAM + '''; padding:72px 0; text-align:center;">
    <div class="container" style="max-width:600px;">
      <h2 style="font-size:28px; color:''' + WINE + ''';">Still have a question?</h2>
      <p style="font-size:15.5px; color:#4a3830; margin-top:10px;">Email ''' + ph('your booking/contact email') + ''' or book a free consult.</p>
      <div style="margin-top:24px;">
        <a href="contact.html" class="btn-primary">Book a Free Consultation</a>
      </div>
    </div>
  </div>

  <div style="width:100%; background:''' + BABY_BLUE + '''; padding:44px 0;">
    <div class="container" style="display:flex; align-items:center; justify-content:center; flex-direction:column; gap:12px; text-align:center;">
      <div style="display:flex; align-items:center; gap:12px;">''' + LOGOMARK_BADGE + LOGOTYPE + '''</div>
      <div style="display:flex; align-items:center; gap:18px; font-size:13.5px; font-weight:600; color:''' + WINE + ''';">
        <a href="index.html" style="color:''' + WINE + ''';">Home</a>
        <a href="about.html" style="color:''' + WINE + ''';">About</a>
        <a href="emdr.html" style="color:''' + WINE + ''';">EMDR</a>
        <a href="contact.html" style="color:''' + WINE + ''';">Contact</a>
      </div>
      <span style="font-size:13.5px; color:#5f7680;">&copy; 2026 Hallie Parker, ''' + ph('license type — e.g. LMFT/LCSW') + ''' &nbsp;&middot;&nbsp; ''' + ph('contact email') + ''' &nbsp;&middot;&nbsp; ''' + ph('instagram handle') + '''</span>
    </div>
  </div>

</div>
</x-dc>
</body>
</html>
'''

HTML = HTML.replace('stock_hero.jpg', 'data:image/jpeg;base64,' + STOCK_HERO)

with open('/home/claude/hal-site/FAQ.dc.html', 'w') as f:
    f.write(HTML)
print('FAQ wrote', len(HTML), 'bytes')
