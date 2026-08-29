import sys
sys.path.insert(0, '/home/claude/hal-site')
from site_common import (logomark_svg, logotype_svg, icon_quote, line_border_svg, ph, font_face_calsans,
                          WINE, BABY_BLUE, PEACH, GOLD, BRONZE, CREAM)

# "Bold Editorial" look — Bronze logomark + Gold logotype, Cal Sans / Courier
# Prime / Lora serif, magazine layout, numbered cards, hairline dividers.

with open('/home/claude/hal-site/assets/stock_11337_b64.txt') as f:
    STOCK_PHOTO = f.read()

LOGOMARK = logomark_svg(BRONZE, w=58, h=66)
LOGOTYPE = logotype_svg(GOLD, w=200, h=38)
LOGOTYPE_FOOTER = logotype_svg(WINE, w=170, h=33)

def field(label, ph_text, wide=False):
    span = 'grid-column:1 / -1;' if wide else ''
    return f'''<div style="{span}">
      <label style="font-family:'Courier Prime',monospace; font-size:12.5px; font-weight:700; color:{WINE}; letter-spacing:0.4px;">{label}</label>
      <div style="margin-top:8px; border:1.5px solid {WINE}; border-radius:2px; padding:13px 15px; background:#fffdf6; color:#a89a86; font-family:'Lora',serif; font-size:14.5px;">{ph_text}</div>
    </div>'''

def numcard(n, title, body):
    return f'''<div class="card">
      <div style="font-family:'Courier Prime',monospace; font-weight:700; color:{GOLD}; font-size:13px;">{n}</div>
      <h3 style="font-size:19px; color:{WINE}; margin-top:10px;">{title}</h3>
      <p style="font-size:15px; line-height:1.7; color:#5a4038; margin-top:8px;">{body}</p>
    </div>'''

NAV = f'''<div style="width:100%; padding: 26px 0; border-bottom: 3px solid {WINE};">
    <div class="container" style="display:flex; align-items:center; justify-content:space-between;">
      <a href="index.html" style="display:flex; align-items:center; gap:12px;">{LOGOMARK}{LOGOTYPE}</a>
      <div class="nav-links" style="display:flex; align-items:center; gap:36px;">
        <a href="about.html" style="font-family:'Courier Prime',monospace; font-weight:700; font-size:14px;">About</a>
        <a href="emdr.html" style="font-family:'Courier Prime',monospace; font-weight:700; font-size:14px;">EMDR</a>
        <a href="faq.html" style="font-family:'Courier Prime',monospace; font-weight:700; font-size:14px;">FAQ</a>
        <a href="contact.html" style="font-family:'Courier Prime',monospace; font-weight:700; font-size:14px; border-bottom:2px solid {GOLD};">Contact</a>
      </div>
      <a href="#form" class="btn-primary" style="padding:11px 22px; font-size:13.5px;">Book a Consult</a>
    </div>
  </div>'''

FOOTER = f'''<div style="width:100%; background:{CREAM}; padding:44px 0; border-top:3px solid {WINE};">
    <div class="container" style="display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:20px;">
      <div style="display:flex; align-items:center; gap:14px;">
        {logomark_svg(WINE, w=44, h=50)}{LOGOTYPE_FOOTER}
        <span style="font-family:'Courier Prime',monospace; font-size:13px; color:#8a746b;">&copy; 2026, {ph('license type — e.g. LMFT/LCSW')}</span>
      </div>
      <div class="nav-links" style="display:flex; align-items:center; gap:20px; font-family:'Courier Prime',monospace; font-size:13px; font-weight:700;">
        <a href="index.html">Home</a><a href="about.html">About</a><a href="emdr.html">EMDR</a><a href="faq.html">FAQ</a>
      </div>
      <div style="display:flex; align-items:center; gap:22px; font-family:'Courier Prime',monospace; font-size:13px; font-weight:700;">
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
  <link href="https://fonts.googleapis.com/css2?family=Courier+Prime:wght@400;700&family=Lora:ital,wght@0,400;0,500;0,600;0,700;1,400&display=swap" rel="stylesheet">
  <style>
    ''' + font_face_calsans() + '''
    * { box-sizing: border-box; }
    body { margin: 0; background: ''' + CREAM + '''; color: #3a2620; }
    h1, h2, h3, h4 { font-family: 'Cal Sans', 'Segoe UI', sans-serif; font-weight: 400; margin: 0; letter-spacing: 0.2px; }
    p, span, a, li, button, label { font-family: 'Lora', Georgia, serif; }
    a { color: ''' + WINE + '''; text-decoration: none; }
    a:hover { color: ''' + GOLD + '''; }
    .container { max-width: 1120px; margin: 0 auto; padding: 0 48px; }
    .eyebrow { font-family: 'Courier Prime', monospace; font-weight: 700; letter-spacing: 2px; text-transform: uppercase; font-size: 12.5px; color: ''' + GOLD + '''; }
    .btn-primary { display: inline-flex; align-items: center; gap: 8px; background: ''' + WINE + '''; color: ''' + CREAM + '''; font-family: 'Courier Prime', monospace; font-weight: 700; font-size: 14.5px; padding: 15px 28px; border-radius: 2px; border: none; cursor: pointer; }
    .btn-outline { display: inline-flex; align-items: center; gap: 8px; background: transparent; color: ''' + WINE + '''; font-family: 'Courier Prime', monospace; font-weight: 700; font-size: 13.5px; padding: 12px 22px; border-radius: 2px; border: 2px solid ''' + WINE + '''; }
    .card { background: #ffffff; padding: 0; border-top: 3px solid ''' + GOLD + '''; padding-top: 18px; }
    .divider { border: none; border-top: 1.5px solid #e6d8b8; margin: 0; }
    @media (max-width: 900px) {
      .container { padding: 0 24px; }
      .hero-grid, .about-grid, .cards-grid, .faq-grid { grid-template-columns: 1fr !important; }
      .nav-links { display: none !important; }
      h1 { font-size: 34px !important; line-height: 1.24 !important; }
      h2 { font-size: 26px !important; }
    }
  </style>
</helmet>

<div style="width:100%; background:''' + CREAM + '''; overflow:hidden;">

  ''' + NAV + '''

  <div class="container" style="padding: 64px 48px 56px;">
    <div class="hero-grid" style="display:grid; grid-template-columns: 1.05fr 0.95fr; gap:60px; align-items:start;">
      <div>
        <div class="eyebrow">Get in touch</div>
        <h1 style="font-size:44px; line-height:1.18; color:''' + WINE + '''; margin-top:14px;">Let&rsquo;s see if we&rsquo;re a good fit</h1>
        <p style="font-size:17px; line-height:1.8; color:#5a4038; max-width:480px; margin:20px 0 0;">
          Reach out for a free 15-minute consultation &mdash; a low-pressure chance to ask questions and get a feel for working together before booking a first session.
        </p>
        <div style="margin-top:30px; display:flex; flex-direction:column; gap:18px;">
          <div><div class="eyebrow" style="font-size:11px;">Email</div><div style="font-size:16px; color:''' + WINE + '''; font-weight:600; margin-top:2px;">''' + ph('your booking/contact email') + '''</div></div>
          <div><div class="eyebrow" style="font-size:11px;">Phone</div><div style="font-size:16px; color:''' + WINE + '''; font-weight:600; margin-top:2px;">''' + ph('phone number, if you take calls') + '''</div></div>
          <div><div class="eyebrow" style="font-size:11px;">Location</div><div style="font-size:16px; color:''' + WINE + '''; font-weight:600; margin-top:2px;">''' + ph('city/state, or "Virtual — licensed in [state(s)]"') + '''</div></div>
          <div><div class="eyebrow" style="font-size:11px;">Office hours</div><div style="font-size:16px; color:''' + WINE + '''; font-weight:600; margin-top:2px;">''' + ph('typical availability / days') + '''</div></div>
        </div>
      </div>
      <div style="position:relative;">
        <div style="border-radius:2px; overflow:hidden; border:2px solid ''' + WINE + ''';">
          <img src="stock_photo.jpg" style="display:block; width:100%; height:320px; object-fit:cover; object-position:50% 30%;">
        </div>
        <div style="background:''' + WINE + '''; color:''' + CREAM + '''; padding:22px 24px; margin-top:-1px; position:relative;">
          <div style="display:flex; gap:10px; margin-bottom:6px;">''' + icon_quote(GOLD) + '''</div>
          <p style="font-family:'Cal Sans', sans-serif; font-size:16px; line-height:1.5;">''' + ph('Add a short client testimonial once you have permission to share one.', '#7a2530', '#f3d9c9') + '''</p>
          <div class="eyebrow" style="color:''' + BABY_BLUE + '''; margin-top:10px;">&mdash; ''' + ph('Client initials', '#7a2530', '#f3d9c9') + '''</div>
        </div>
      </div>
    </div>
  </div>

  ''' + line_border_svg(WINE, GOLD, height=20) + '''

  <div class="container" id="form" style="padding:80px 48px;">
    <div class="hero-grid" style="display:grid; grid-template-columns: 0.9fr 1.1fr; gap:56px; align-items:start;">
      <div>
        <div class="eyebrow">How it works</div>
        <h2 style="font-size:30px; color:''' + WINE + '''; margin-top:12px;">Getting started</h2>
        <div class="cards-grid" style="display:grid; grid-template-columns:1fr; gap:26px; margin-top:30px;">
          ''' + numcard('01', 'Send a request', 'Fill out the form, or email directly &mdash; whichever is easier.') + '''
          ''' + numcard('02', 'Free 15-minute consult', 'A short call to talk through what you&rsquo;re looking for and answer questions.') + '''
          ''' + numcard('03', 'First session', ph('describe what a first session covers / how intake works')) + '''
        </div>
      </div>
      <div class="card" style="border-top:3px solid ''' + WINE + '''; padding:26px 30px;">
        <h2 style="font-size:20px; color:''' + WINE + '''; margin-bottom:6px;">Request a free consultation</h2>
        <p style="font-family:'Courier Prime',monospace; font-size:13px; color:#8a746b; margin-bottom:20px;">Visual placeholder &mdash; connect to your booking tool of choice.</p>
        <div style="display:grid; grid-template-columns:1fr 1fr; gap:16px;">
          ''' + field('Name', 'Jordan Rivera') + '''
          ''' + field('Email', 'jordan@email.com') + '''
          ''' + field('Phone (optional)', '(555) 555-5555', wide=True) + '''
          ''' + field("What brings you here?", "A few sentences about what you're looking for support with...", wide=True) + '''
        </div>
        <div style="margin-top:22px;">
          <a href="#" class="btn-primary" style="width:100%; justify-content:center;">Send Request</a>
        </div>
      </div>
    </div>
  </div>

  <hr class="divider">

  <div class="container" style="padding:80px 48px;">
    <div class="eyebrow">Good to know</div>
    <h2 style="font-size:30px; color:''' + WINE + '''; margin-top:12px;">A couple quick questions</h2>
    <div class="faq-grid" style="margin-top:30px; display:grid; grid-template-columns:repeat(2, minmax(0,1fr)); gap:0 48px;">
      <div style="padding:20px 0; border-bottom:1.5px solid #e6d8b8;">
        <h3 style="font-size:17px; color:''' + WINE + ''';">Do you offer virtual sessions?</h3>
        <p style="font-size:15px; line-height:1.7; color:#5a4038; margin-top:8px;">''' + ph('confirm virtual / in-person availability and restrictions') + '''</p>
      </div>
      <div style="padding:20px 0; border-bottom:1.5px solid #e6d8b8;">
        <h3 style="font-size:17px; color:''' + WINE + ''';">Do you accept insurance?</h3>
        <p style="font-size:15px; line-height:1.7; color:#5a4038; margin-top:8px;">''' + ph('add your insurance, private-pay, and rate information') + '''</p>
      </div>
    </div>
    <a href="faq.html" class="btn-outline" style="margin-top:10px;">See all FAQs</a>
  </div>

  <div style="width:100%; background:''' + WINE + '''; padding:76px 0;">
    <div class="container" style="text-align:center; max-width:600px;">
      <h2 style="font-size:30px; color:''' + CREAM + ''';">Not sure where to start?</h2>
      <p style="font-family:'Courier Prime',monospace; font-size:14px; line-height:1.7; color:#e9c9c2; margin-top:14px;">Read more about how EMDR works, or check the FAQ for common questions.</p>
      <div style="margin-top:24px; display:flex; gap:16px; justify-content:center; flex-wrap:wrap;">
        <a href="emdr.html" class="btn-outline" style="border-color:''' + CREAM + '''; color:''' + CREAM + ''';">How EMDR works</a>
        <a href="faq.html" class="btn-outline" style="border-color:''' + CREAM + '''; color:''' + CREAM + ''';">Read the FAQ</a>
      </div>
    </div>
  </div>

  ''' + FOOTER + '''

</div>
</x-dc>
</body>
</html>
'''

HTML = HTML.replace('stock_photo.jpg', 'data:image/jpeg;base64,' + STOCK_PHOTO)

with open('/home/claude/hal-site/Contact.dc.html', 'w') as f:
    f.write(HTML)
print('Contact wrote', len(HTML), 'bytes')
