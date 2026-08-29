import sys
sys.path.insert(0, '/home/claude/hal-site')
from site_common import (logomark_fullcolor_svg, logotype_svg, icon_wave, icon_heart, icon_compass,
                          icon_quote, line_border_svg, ph, font_face_calsans,
                          WINE, BABY_BLUE, PEACH, GOLD, BRONZE, CREAM)

# --- Restored to the original "Sunrise Split" homepage exactly as first shown,
# with only the nav/footer hrefs updated so they link to the new site pages
# instead of same-page anchors. ---

LOGOMARK = logomark_fullcolor_svg(w=72, h=87)
LOGOTYPE = logotype_svg(WINE, w=220, h=42)
LOGOTYPE_FOOTER = logotype_svg(WINE, w=150, h=29)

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
  <link href="https://fonts.googleapis.com/css2?family=Courier+Prime:wght@400;700&family=Poppins:ital,wght@0,400;0,500;0,600;0,700;1,400&display=swap" rel="stylesheet">
  <style>
    ''' + font_face_calsans() + '''
    * { box-sizing: border-box; }
    body { margin: 0; background: ''' + CREAM + '''; color: #3a2620; }
    h1, h2, h3, h4 { font-family: 'Cal Sans', 'Segoe UI', sans-serif; font-weight: 400; margin: 0; letter-spacing: 0.2px; }
    p, span, a, li, button { font-family: 'Poppins', 'Segoe UI', sans-serif; }
    a { color: ''' + WINE + '''; text-decoration: none; }
    a:hover { color: #b5401a; }
    .container { max-width: 1120px; margin: 0 auto; padding: 0 48px; }
    .eyebrow { font-family: 'Courier Prime', monospace; font-weight: 700; letter-spacing: 1.6px; text-transform: uppercase; font-size: 13px; color: #b5401a; }
    .btn-primary { display: inline-flex; align-items: center; gap: 8px; background: ''' + WINE + '''; color: ''' + CREAM + '''; font-family: 'Poppins', sans-serif; font-weight: 700; font-size: 16px; padding: 15px 30px; border-radius: 999px; border: none; cursor: pointer; }
    .btn-primary:hover { background: #6b0e17; }
    .btn-secondary-inverse { display: inline-flex; align-items: center; gap: 8px; background: ''' + CREAM + '''; color: ''' + WINE + '''; font-family: 'Poppins', sans-serif; font-weight: 700; font-size: 16px; padding: 15px 30px; border-radius: 999px; border: none; cursor: pointer; }
    .btn-secondary-inverse:hover { background: #ffffff; }
    .card { background: #ffffff; border-radius: 22px; padding: 32px 28px; }
    @media (max-width: 860px) {
      .container { padding: 0 24px; }
      .hero-grid { grid-template-columns: 1fr !important; }
      .hero-grid > div:first-child { order: 2; }
      .hero-grid > div:last-child { order: 1; }
      .about-grid { grid-template-columns: 1fr !important; }
      .cards-grid { grid-template-columns: 1fr !important; }
      .trust-strip { flex-wrap: wrap !important; gap: 10px 24px !important; }
      .nav-links { display: none !important; }
      h1 { font-size: 40px !important; line-height: 1.18 !important; }
      h2 { font-size: 30px !important; }
    }
  </style>
</helmet>

<div style="width:100%; background:''' + CREAM + '''; overflow:hidden;">

  <div style="width:100%; padding: 26px 0;">
    <div class="container" style="display:flex; align-items:center; justify-content:space-between;">
      <a href="index.html" style="display:flex;">''' + LOGOTYPE + '''</a>
      <div class="nav-links" style="display:flex; align-items:center; gap:40px;">
        <a href="about.html" style="font-weight:600; font-size:15.5px;">About</a>
        <a href="emdr.html" style="font-weight:600; font-size:15.5px;">EMDR</a>
        <a href="faq.html" style="font-weight:600; font-size:15.5px;">FAQ</a>
        <a href="contact.html" style="font-weight:600; font-size:15.5px;">Contact</a>
      </div>
      <a href="contact.html" class="btn-primary" style="padding:12px 24px; font-size:14.5px;">Book a Consult</a>
    </div>
  </div>

  <div class="container" style="padding: 28px 48px 76px;">
    <div class="hero-grid" style="display:grid; grid-template-columns: 1.05fr 0.95fr; gap:64px; align-items:center;">
      <div>
        <div class="eyebrow" style="margin-bottom:18px;">EMDR Therapy &middot; Licensed Psychotherapist</div>
        <h1 style="font-size:56px; line-height:1.14; color:''' + WINE + '''; max-width:560px;">Healing that helps your body believe what your mind already knows.</h1>
        <p style="font-size:19px; line-height:1.6; color:#5a4038; max-width:490px; margin:26px 0 0;">
          I&rsquo;m Hallie Parker (she/they), a licensed psychotherapist and certified EMDR practitioner helping people move through ''' + ph('who you work with — e.g. trauma, anxiety, big life transitions') + ''' with steadier ground under them.
        </p>
        <div style="display:flex; align-items:center; gap:28px; margin-top:36px; flex-wrap:wrap;">
          <a href="contact.html" class="btn-primary">Book a Free Consultation</a>
          <a href="emdr.html" style="font-weight:700; font-size:15.5px; border-bottom:2px solid ''' + PEACH + '''; padding-bottom:2px;">See how EMDR works &darr;</a>
        </div>
      </div>
      <div style="position:relative; display:flex; justify-content:center;">
        <div style="position:absolute; width:340px; height:400px; background:''' + BABY_BLUE + '''; border-radius:170px 170px 40px 40px; top:18px; right:14px; z-index:0;"></div>
        <div style="position:relative; z-index:1; border-radius:170px 170px 32px 32px; border:8px solid ''' + PEACH + '''; overflow:hidden; width:300px; box-shadow:0 24px 48px rgba(77,5,12,0.16);">
          <img src="hallie_1.jpg" style="display:block; width:100%; height:auto;">
        </div>
        <div style="position:absolute; z-index:2; left:-6px; bottom:-18px; background:''' + CREAM + '''; border-radius:50%; padding:10px; box-shadow:0 8px 20px rgba(77,5,12,0.18);">
          ''' + LOGOMARK + '''
        </div>
      </div>
    </div>
  </div>

  <div style="width:100%; background:#F3E4C7; padding:22px 0;">
    <div class="container trust-strip" style="display:flex; align-items:center; justify-content:center; gap:40px; flex-wrap:wrap; font-weight:600; font-size:15px; color:''' + WINE + ''';">
      <span>Licensed Psychotherapist</span>
      <span style="color:#c99a4a;">&bull;</span>
      <span>MSW, UCLA</span>
      <span style="color:#c99a4a;">&bull;</span>
      <span>''' + ph('EMDR certification — e.g. EMDRIA-Certified') + '''</span>
      <span style="color:#c99a4a;">&bull;</span>
      <span>''' + ph('Telehealth licensed in [state(s)]') + '''</span>
    </div>
  </div>

  ''' + line_border_svg(BABY_BLUE, WINE, height=16) + '''

  <div class="container" id="about" style="padding:96px 48px;">
    <div class="about-grid" style="display:grid; grid-template-columns: 0.85fr 1.15fr; gap:72px; align-items:center;">
      <div style="position:relative;">
        <div style="position:absolute; width:300px; height:360px; background:''' + PEACH + '''; opacity:0.18; border-radius:40px; top:-20px; left:-20px;"></div>
        <div style="position:relative; border-radius:32px; overflow:hidden; box-shadow:0 24px 48px rgba(77,5,12,0.14);">
          <img src="hallie_2.jpg" style="display:block; width:100%; height:auto;">
        </div>
      </div>
      <div>
        <div class="eyebrow" style="margin-bottom:16px;">Meet your therapist</div>
        <h2 style="font-size:38px; color:''' + WINE + ''';">Hi, I&rsquo;m Hallie (she/they)</h2>
        <p style="font-size:17.5px; line-height:1.7; color:#5a4038; margin-top:22px;">
          I&rsquo;m a licensed psychotherapist with a Master&rsquo;s in Social Welfare from UCLA and a certified EMDR practitioner. ''' + ph('add your EMDR training and certifying body, years in practice, and what drew you to this work') + '''
        </p>
        <p style="font-size:17.5px; line-height:1.7; color:#5a4038; margin-top:18px;">
          ''' + ph('add a paragraph about your therapeutic style and approach, in your own words — warm, direct, collaborative, etc.') + '''
        </p>
        <a href="about.html" style="display:inline-block; margin-top:20px; font-weight:700; font-size:15.5px; border-bottom:2px solid ''' + PEACH + '''; padding-bottom:2px;">More about my approach &rarr;</a>
      </div>
    </div>
  </div>

  <div id="emdr" style="width:100%; background:#ffffff; padding:96px 0;">
    <div class="container">
      <div style="max-width:640px; margin:0 auto; text-align:center;">
        <div class="eyebrow" style="justify-content:center;">How EMDR helps</div>
        <h2 style="font-size:38px; color:''' + WINE + '''; margin-top:14px;">A different way to move through what&rsquo;s stuck</h2>
        <p style="font-size:17.5px; line-height:1.7; color:#5a4038; margin-top:20px;">
          EMDR (Eye Movement Desensitization and Reprocessing) is a structured, evidence-based therapy that helps your brain reprocess distressing memories and experiences, so they stop feeling as raw or ever-present &mdash; without needing to relive every detail out loud.
        </p>
      </div>

      <div class="cards-grid" style="display:grid; grid-template-columns:repeat(3, minmax(0,1fr)); gap:28px; margin-top:56px;">
        <div class="card">
          <div style="width:56px; height:56px; border-radius:50%; background:''' + BABY_BLUE + '''; display:flex; align-items:center; justify-content:center;">''' + icon_wave(WINE) + '''</div>
          <h3 style="font-size:21px; color:''' + WINE + '''; margin-top:20px;">''' + ph('Specialty 1 — e.g. Single-Incident Trauma') + '''</h3>
          <p style="font-size:16px; line-height:1.6; color:#5a4038; margin-top:10px;">''' + ph('1–2 sentences on who this helps and how you work with it') + '''</p>
        </div>
        <div class="card">
          <div style="width:56px; height:56px; border-radius:50%; background:''' + BABY_BLUE + '''; display:flex; align-items:center; justify-content:center;">''' + icon_heart(WINE) + '''</div>
          <h3 style="font-size:21px; color:''' + WINE + '''; margin-top:20px;">''' + ph('Specialty 2 — e.g. Anxiety & Panic') + '''</h3>
          <p style="font-size:16px; line-height:1.6; color:#5a4038; margin-top:10px;">''' + ph('1–2 sentences on who this helps and how you work with it') + '''</p>
        </div>
        <div class="card">
          <div style="width:56px; height:56px; border-radius:50%; background:''' + BABY_BLUE + '''; display:flex; align-items:center; justify-content:center;">''' + icon_compass(WINE) + '''</div>
          <h3 style="font-size:21px; color:''' + WINE + '''; margin-top:20px;">''' + ph('Specialty 3 — e.g. Complex / Developmental Trauma') + '''</h3>
          <p style="font-size:16px; line-height:1.6; color:#5a4038; margin-top:10px;">''' + ph('1–2 sentences on who this helps and how you work with it') + '''</p>
        </div>
      </div>

      <p style="text-align:center; font-size:15.5px; color:#8a746b; margin-top:44px;">
        Sessions are offered ''' + ph('in-person / virtual') + ''', typically ''' + ph('session length & frequency') + '''.
      </p>
    </div>
  </div>

  <div style="width:100%; background:''' + BABY_BLUE + '''; padding:88px 0;">
    <div class="container" style="max-width:760px; text-align:center;">
      <div style="display:flex; justify-content:center; margin-bottom:8px;">''' + icon_quote(PEACH) + '''</div>
      <p style="font-size:24px; line-height:1.55; color:''' + WINE + '''; font-family:'Cal Sans', sans-serif; font-weight:400;">
        ''' + ph('Add a client testimonial here once you have permission to share one — this space is left open until then.') + '''
      </p>
      <div class="eyebrow" style="justify-content:center; margin-top:22px; color:''' + WINE + ''';">&mdash; ''' + ph('Client initials') + '''</div>
    </div>
  </div>

  <div class="container" id="faq" style="padding:96px 48px; max-width:840px;">
    <div class="eyebrow">Good to know</div>
    <h2 style="font-size:38px; color:''' + WINE + '''; margin-top:14px;">Frequently asked questions</h2>

    <div style="margin-top:40px; display:flex; flex-direction:column;">
      <div style="padding:26px 0; border-bottom:1.5px solid #eadfc2;">
        <h3 style="font-size:19px; color:''' + WINE + ''';">What is EMDR therapy?</h3>
        <p style="font-size:16.5px; line-height:1.65; color:#5a4038; margin-top:10px;">EMDR is a structured therapy that uses guided bilateral stimulation &mdash; like eye movements or gentle tapping &mdash; to help your brain reprocess distressing memories so they carry less charge, without requiring you to narrate every detail.</p>
      </div>
      <div style="padding:26px 0; border-bottom:1.5px solid #eadfc2;">
        <h3 style="font-size:19px; color:''' + WINE + ''';">How many sessions will I need?</h3>
        <p style="font-size:16.5px; line-height:1.65; color:#5a4038; margin-top:10px;">''' + ph('this varies person to person — add your typical range or how you approach treatment length') + '''</p>
      </div>
      <div style="padding:26px 0; border-bottom:1.5px solid #eadfc2;">
        <h3 style="font-size:19px; color:''' + WINE + ''';">Do you accept insurance?</h3>
        <p style="font-size:16.5px; line-height:1.65; color:#5a4038; margin-top:10px;">''' + ph('add your insurance, private-pay, and rate information') + '''</p>
      </div>
      <div style="padding:26px 0;">
        <h3 style="font-size:19px; color:''' + WINE + ''';">Do you offer virtual sessions?</h3>
        <p style="font-size:16.5px; line-height:1.65; color:#5a4038; margin-top:10px;">''' + ph('confirm virtual / in-person availability and any location or licensure restrictions') + '''</p>
      </div>
    </div>
    <a href="faq.html" style="display:inline-block; margin-top:8px; font-weight:700; font-size:15.5px; border-bottom:2px solid ''' + PEACH + '''; padding-bottom:2px;">See all FAQs &rarr;</a>
  </div>

  <div id="contact" style="width:100%; background:''' + WINE + '''; padding:96px 0;">
    <div class="container" style="text-align:center; max-width:640px;">
      <h2 style="font-size:38px; color:''' + CREAM + ''';">Ready to feel like yourself again?</h2>
      <p style="font-size:17.5px; line-height:1.6; color:#e9c9c2; margin-top:16px;">Reach out for a free 15-minute consultation to see if we&rsquo;re a good fit.</p>
      <div style="margin-top:32px;">
        <a href="contact.html" class="btn-secondary-inverse">Book a Free Consultation</a>
      </div>
      <p style="font-size:15px; color:#e9c9c2; margin-top:22px;">Or email ''' + ph('your booking/contact email') + '''</p>
    </div>
  </div>

  <div style="width:100%; background:''' + CREAM + '''; padding:52px 0;">
    <div class="container" style="display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:20px;">
      <div style="display:flex; align-items:center; gap:14px;">
        <div style="transform:scale(0.62); transform-origin:left center;">''' + LOGOMARK + '''</div>
        <span style="font-size:14px; color:#8a746b;">&copy; 2026 Hallie Parker, ''' + ph('license type — e.g. LMFT/LCSW') + '''</span>
      </div>
      <div style="display:flex; align-items:center; gap:24px; font-size:14.5px; font-weight:600;">
        <span>''' + ph('contact email') + '''</span>
        <span>''' + ph('instagram handle') + '''</span>
      </div>
    </div>
  </div>

</div>
</x-dc>
</body>
</html>
'''

with open('/home/claude/hal-site/Main.dc.html', 'w') as f:
    f.write(HTML)
print('Main (Home) wrote', len(HTML), 'bytes')
