import sys
sys.path.insert(0, '/home/claude/hal-site')
from site_common import (logomark_fullcolor_svg, logotype_svg, icon_wave, icon_heart, icon_compass,
                          icon_quote, icon_shield, icon_leaf, line_border_svg, ph, font_face_calsans,
                          WINE, BABY_BLUE, PEACH, GOLD, BRONZE, CREAM)

# Single long scrolling page, anchor nav, modeled more closely on the actual
# Showit "Arizona" template demo flow: centered minimal nav -> centered hero
# with a big headline over a single wide photo -> centered "Meet [name]"
# portrait+tagline section -> two-column "Offerings" cards -> 3-card
# testimonials -> FAQ accordion -> centered consult/contact block -> a
# multi-column footer. The multi-color "Full Color" logomark is used
# everywhere (nav, badges, footer) — no other logomark color is used.

with open('/home/claude/hal-site/assets/couch_b64.txt') as f:
    COUCH = f.read()
with open('/home/claude/hal-site/assets/stock_11337_b64.txt') as f:
    STOCK_ABSTRACT = f.read()

LOGOMARK = logomark_fullcolor_svg(w=72, h=87)
LOGOMARK_SMALL = logomark_fullcolor_svg(w=38, h=46)
LOGOTYPE = logotype_svg(WINE, w=200, h=38)
LOGOTYPE_FOOTER = logotype_svg(WINE, w=150, h=29)

def offering_card(img_data, title, body, cta_label, cta_href, alt=''):
    return f'''<div class="card" style="padding:0; overflow:hidden;">
      <div style="width:100%; height:220px; overflow:hidden;">
        <img src="data:image/jpeg;base64,{img_data}" alt="{alt}" style="display:block; width:100%; height:100%; object-fit:cover;">
      </div>
      <div style="padding:30px 28px;">
        <h3 style="font-size:23px; color:{WINE};">{title}</h3>
        <p style="font-size:15.5px; line-height:1.65; color:#5a4038; margin-top:10px;">{body}</p>
        <a href="{cta_href}" style="display:inline-block; margin-top:16px; font-weight:700; font-size:15px; border-bottom:2px solid {PEACH}; padding-bottom:2px;">{cta_label} &rarr;</a>
      </div>
    </div>'''

def testimonial_card(initials, quote):
    return f'''<div class="card" style="text-align:center;">
      <div style="width:56px; height:56px; border-radius:50%; background:{BABY_BLUE}; color:{WINE}; display:flex; align-items:center; justify-content:center; margin:0 auto; font-family:'Cal Sans',sans-serif; font-size:18px;">{initials}</div>
      <p style="font-size:15.5px; line-height:1.65; color:#5a4038; margin-top:18px;">{quote}</p>
      <div class="eyebrow" style="justify-content:center; display:flex; margin-top:14px;">&mdash; {ph('Client initials')}</div>
    </div>'''

def qa(q, a):
    return f'''<div style="padding:22px 0; border-bottom:1.5px solid #eadfc2;">
      <h3 style="font-size:18px; color:{WINE};">{q}</h3>
      <p style="font-size:15.5px; line-height:1.6; color:#5a4038; margin-top:8px;">{a}</p>
    </div>'''

FAQS = [
    ("What is EMDR therapy?", "EMDR is a structured therapy that uses guided bilateral stimulation &mdash; like eye movements or gentle tapping &mdash; to help your brain reprocess distressing memories so they carry less charge, without requiring you to narrate every detail out loud."),
    ("How many sessions will I need?", ph('this varies person to person — add your typical range or how you approach treatment length')),
    ("Do you accept insurance?", ph('add your insurance, private-pay, and rate information')),
    ("Do you offer virtual sessions?", "Yes &mdash; sessions are available in-person in San Diego and via telehealth for clients located anywhere in California."),
    ("What happens in a first session?", ph('describe your intake / consultation process')),
    ("Do you work with LGBTQ+ clients, artists, or neurodivergent people?", "Yes &mdash; this is a core part of my practice. Sessions are identity-affirming, and I especially love working with LGBTQ+ folks, artists and creatives, and neurodivergent adults."),
    ("Do you see clients outside of San Diego?", "Yes &mdash; in addition to in-person sessions in San Diego, I offer telehealth EMDR therapy to clients anywhere in California."),
    ("How do I know if we're a good fit?", "The free 15-minute consultation is built for exactly this &mdash; a low-pressure way to ask questions before committing to anything."),
]

SEO_TITLE = 'EMDR Therapy in San Diego, CA | Hallie Parker, ' + ph('license type — e.g. LMFT/LCSW')
SEO_DESCRIPTION = ('Licensed EMDR therapist in San Diego, California, specializing in trauma therapy for LGBTQ+ clients, '
                   'artists, and neurodivergent adults. Free 15-minute consultation, in-person and telehealth across California.')
JSON_LD = '''<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Psychotherapist",
  "name": "Hallie Parker",
  "description": "Licensed EMDR therapist in San Diego, CA offering trauma-focused, LGBTQ+ affirming EMDR therapy for artists and neurodivergent adults, in-person and via telehealth across California.",
  "areaServed": [
    { "@type": "City", "name": "San Diego" },
    { "@type": "State", "name": "California" }
  ],
  "medicalSpecialty": "EMDR (Eye Movement Desensitization and Reprocessing)",
  "audience": { "@type": "PeopleAudience", "audienceType": "LGBTQ+ people, artists and creatives, neurodivergent adults" }
}
</script>'''

HTML = '''<!doctype html>
<html>
<head>
  <meta charset="utf-8">
  <title>''' + SEO_TITLE + '''</title>
  <meta name="description" content="''' + SEO_DESCRIPTION + '''">
  <meta property="og:title" content="EMDR Therapy in San Diego, CA | Hallie Parker">
  <meta property="og:description" content="''' + SEO_DESCRIPTION + '''">
  ''' + JSON_LD + '''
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
    html { scroll-behavior: smooth; }
    body { margin: 0; background: ''' + CREAM + '''; color: #3a2620; }
    h1, h2, h3, h4 { font-family: 'Cal Sans', 'Segoe UI', sans-serif; font-weight: 400; margin: 0; letter-spacing: 0.2px; }
    p, span, a, li, button, label { font-family: 'Poppins', 'Segoe UI', sans-serif; }
    a { color: ''' + WINE + '''; text-decoration: none; }
    a:hover { color: #b5401a; }
    .container { max-width: 1080px; margin: 0 auto; padding: 0 48px; }
    .eyebrow { font-family: 'Courier Prime', monospace; font-weight: 700; letter-spacing: 1.6px; text-transform: uppercase; font-size: 13px; color: #b5401a; }
    .btn-primary { display: inline-flex; align-items: center; gap: 8px; background: ''' + WINE + '''; color: ''' + CREAM + '''; font-family: 'Poppins', sans-serif; font-weight: 700; font-size: 16px; padding: 15px 32px; border-radius: 999px; border: none; cursor: pointer; }
    .btn-primary:hover { background: #6b0e17; }
    .card { background: #ffffff; border-radius: 22px; padding: 32px 28px; }
    .pill-tag { font-family: 'Courier Prime', monospace; font-weight: 700; font-size: 12.5px; letter-spacing: 0.4px; color: ''' + WINE + '''; background: ''' + BABY_BLUE + '''; padding: 7px 16px; border-radius: 999px; }
    @media (max-width: 860px) {
      .container { padding: 0 24px; }
      .nav-links { display: none !important; }
      .offerings-grid { grid-template-columns: 1fr !important; }
      .testimonial-grid { grid-template-columns: 1fr !important; }
      .footer-grid { grid-template-columns: 1fr !important; text-align:center; }
      h1 { font-size: 38px !important; line-height: 1.2 !important; }
      h2 { font-size: 28px !important; }
    }
  </style>
</helmet>

<div style="width:100%; background:''' + CREAM + '''; overflow:hidden;">

  <!-- MINIMAL CENTERED NAV, Arizona-style -->
  <div style="width:100%; padding: 26px 0;">
    <div class="container" style="display:flex; align-items:center; justify-content:space-between;">
      <a href="#top" style="display:flex; align-items:center; gap:10px;">''' + LOGOMARK_SMALL + LOGOTYPE + '''</a>
      <div class="nav-links" style="display:flex; align-items:center; gap:34px;">
        <a href="#about" style="font-weight:600; font-size:15px;">About</a>
        <a href="#offerings" style="font-weight:600; font-size:15px;">Offerings</a>
        <a href="#faq" style="font-weight:600; font-size:15px;">FAQ</a>
        <a href="#contact" style="font-weight:600; font-size:15px;">Contact</a>
      </div>
      <a href="#contact" class="btn-primary" style="padding:12px 24px; font-size:14px;">Book a Consult</a>
    </div>
  </div>

  <!-- HERO: centered headline, single wide photo beneath -->
  <div id="top" class="container" style="padding: 40px 48px 0; text-align:center;">
    <div class="eyebrow" style="justify-content:center; display:flex;">EMDR Therapy in San Diego, CA &middot; Licensed Psychotherapist</div>
    <h1 style="font-size:54px; line-height:1.15; color:''' + WINE + '''; margin:20px auto 0; max-width:760px;">Healing that helps your body believe what your mind already knows.</h1>
    <p style="font-size:18.5px; line-height:1.65; color:#5a4038; max-width:600px; margin:22px auto 0;">
      I&rsquo;m Hallie Parker (she/they), a licensed psychotherapist and certified EMDR practitioner in San Diego, California, offering identity-affirming trauma therapy for <strong>LGBTQ+ people, artists, and neurodivergent adults</strong> &mdash; in person and via telehealth throughout California.
    </p>
    <div style="display:flex; align-items:center; justify-content:center; gap:14px; margin-top:22px; flex-wrap:wrap;">
      <span class="pill-tag">LGBTQ+ Affirming</span>
      <span class="pill-tag">Artist &amp; Creative Affirming</span>
      <span class="pill-tag">Neurodivergent Affirming</span>
    </div>
    <div style="display:flex; align-items:center; justify-content:center; gap:26px; margin-top:28px; flex-wrap:wrap;">
      <a href="#contact" class="btn-primary">Book a Free Consultation</a>
      <a href="#offerings" style="font-weight:700; font-size:15px; border-bottom:2px solid ''' + PEACH + '''; padding-bottom:2px;">See how EMDR works &darr;</a>
    </div>
  </div>

  <div class="container" style="padding: 44px 48px 0;">
    <div style="position:relative;">
      <div style="border-radius:56px; overflow:hidden; box-shadow:0 24px 56px rgba(77,5,12,0.16);">
        <img src="hallie_1.jpg" alt="Hallie Parker, EMDR therapist in San Diego, California" style="display:block; width:100%; height:440px; object-fit:cover; object-position:50% 14%;">
      </div>
      <div style="position:absolute; z-index:2; left:36px; bottom:-26px; background:''' + CREAM + '''; border-radius:50%; padding:12px; box-shadow:0 10px 22px rgba(77,5,12,0.2);">
        ''' + LOGOMARK + '''
      </div>
    </div>
  </div>

  <div class="container" style="padding-top:56px;">
    <div class="trust-strip" style="display:flex; align-items:center; justify-content:center; gap:36px; flex-wrap:wrap; font-weight:600; font-size:14.5px; color:''' + WINE + '''; padding:18px 0; border-top:1.5px solid #eee0c3; border-bottom:1.5px solid #eee0c3;">
      <span>Licensed Psychotherapist</span>
      <span style="color:#d3b878;">&bull;</span>
      <span>MSW, UCLA</span>
      <span style="color:#d3b878;">&bull;</span>
      <span>''' + ph('EMDR certification — e.g. EMDRIA-Certified') + '''</span>
      <span style="color:#d3b878;">&bull;</span>
      <span>''' + ph('Telehealth licensed in [state(s)]') + '''</span>
    </div>
  </div>

  ''' + line_border_svg(BABY_BLUE, WINE, height=22) + '''

  <!-- MEET HALLIE: centered portrait + punchy tagline, Arizona-style -->
  <div id="about" class="container" style="padding:96px 48px; text-align:center;">
    <div style="display:flex; justify-content:center; margin-bottom:26px;">
      <div style="width:190px; height:190px; border-radius:50%; overflow:hidden; border:7px solid ''' + PEACH + '''; box-shadow:0 18px 36px rgba(77,5,12,0.16);">
        <img src="hallie_2.jpg" alt="Hallie Parker, licensed EMDR therapist and psychotherapist" style="display:block; width:100%; height:100%; object-fit:cover; object-position:50% 15%;">
      </div>
    </div>
    <div class="eyebrow" style="justify-content:center; display:flex;">Meet your therapist</div>
    <h2 style="font-size:38px; color:''' + WINE + '''; margin-top:14px;">Hi, I&rsquo;m Hallie <span style="font-family:'Poppins',sans-serif; font-size:21px; color:#5a4038;">(she/they)</span></h2>
    <p style="font-size:17px; line-height:1.5; color:#b5401a; font-weight:600; margin-top:10px;">''' + ph('a short, personality-forward one-line tagline about yourself — e.g. "Licensed therapist, EMDR nerd, [a hobby/interest], [where you call home]"') + '''</p>
    <p style="font-size:17.5px; line-height:1.75; color:#5a4038; max-width:640px; margin:22px auto 0;">
      I&rsquo;m a licensed psychotherapist with a Master&rsquo;s in Social Welfare from UCLA and a certified EMDR practitioner. ''' + ph('add your EMDR training and certifying body, years in practice, and what drew you to this work') + '''
    </p>
    <p style="font-size:17.5px; line-height:1.75; color:#5a4038; max-width:640px; margin:16px auto 0;">
      ''' + ph('add a paragraph about your therapeutic style and approach, in your own words — warm, direct, collaborative, etc.') + '''
    </p>
    <p style="font-size:17.5px; line-height:1.75; color:#5a4038; max-width:640px; margin:16px auto 0;">
      I work with a lot of LGBTQ+ folks, artists and creatives, and neurodivergent adults &mdash; ''' + ph('add a sentence on why these communities specifically, or what you love about working with them') + '''
    </p>
  </div>

  <!-- OFFERINGS: two equal cards, Arizona-style -->
  <div id="offerings" style="width:100%; background:#ffffff; padding:96px 0;">
    <div class="container">
      <div style="max-width:620px; margin:0 auto; text-align:center;">
        <div class="eyebrow" style="justify-content:center; display:flex;">What I offer</div>
        <h2 style="font-size:36px; color:''' + WINE + '''; margin-top:14px;">Ways we can work together</h2>
      </div>
      <div class="offerings-grid" style="display:grid; grid-template-columns:repeat(2, minmax(0,1fr)); gap:28px; margin-top:52px;">
        ''' + offering_card(COUCH, 'EMDR Therapy', 'A structured, evidence-based approach to reprocessing distressing memories and experiences &mdash; so they carry less charge and stop feeling as raw or ever-present.', 'See how it works', '#emdr-detail', alt='EMDR therapy session space, San Diego') + '''
        ''' + offering_card(STOCK_ABSTRACT, 'Free Consultation', 'A low-pressure, 15-minute call to ask questions and get a feel for working together before booking a first session.', 'Book a consult', '#contact', alt='Free EMDR therapy consultation') + '''
      </div>
    </div>
  </div>

  ''' + line_border_svg(PEACH, WINE, height=16) + '''

  <!-- EMDR DETAIL: the fuller explainer, anchored from the offering card above -->
  <div id="emdr-detail" class="container" style="padding:96px 48px;">
    <div style="max-width:660px; margin:0 auto; text-align:center;">
      <div class="eyebrow" style="justify-content:center; display:flex;">How EMDR helps</div>
      <h2 style="font-size:36px; color:''' + WINE + '''; margin-top:14px;">A different way to move through what&rsquo;s stuck</h2>
      <p style="font-size:17px; line-height:1.7; color:#5a4038; margin-top:18px;">
        EMDR (Eye Movement Desensitization and Reprocessing) is a structured, evidence-based therapy that helps your brain reprocess distressing memories and experiences, without needing to relive every detail out loud.
      </p>
    </div>
    <div class="offerings-grid" style="display:grid; grid-template-columns:repeat(3, minmax(0,1fr)); gap:26px; margin-top:52px;">
      <div class="card">
        <div style="width:52px; height:52px; border-radius:50%; background:''' + BABY_BLUE + '''; display:flex; align-items:center; justify-content:center;">''' + icon_wave(WINE) + '''</div>
        <h3 style="font-size:19px; color:''' + WINE + '''; margin-top:16px;">''' + ph('Specialty 1 — e.g. Single-Incident Trauma') + '''</h3>
        <p style="font-size:15px; line-height:1.6; color:#5a4038; margin-top:8px;">''' + ph('1–2 sentences on who this helps') + '''</p>
      </div>
      <div class="card">
        <div style="width:52px; height:52px; border-radius:50%; background:''' + BABY_BLUE + '''; display:flex; align-items:center; justify-content:center;">''' + icon_heart(WINE) + '''</div>
        <h3 style="font-size:19px; color:''' + WINE + '''; margin-top:16px;">''' + ph('Specialty 2 — e.g. Anxiety & Panic') + '''</h3>
        <p style="font-size:15px; line-height:1.6; color:#5a4038; margin-top:8px;">''' + ph('1–2 sentences on who this helps') + '''</p>
      </div>
      <div class="card">
        <div style="width:52px; height:52px; border-radius:50%; background:''' + BABY_BLUE + '''; display:flex; align-items:center; justify-content:center;">''' + icon_compass(WINE) + '''</div>
        <h3 style="font-size:19px; color:''' + WINE + '''; margin-top:16px;">''' + ph('Specialty 3 — e.g. Complex / Developmental Trauma') + '''</h3>
        <p style="font-size:15px; line-height:1.6; color:#5a4038; margin-top:8px;">''' + ph('1–2 sentences on who this helps') + '''</p>
      </div>
    </div>
    <p style="text-align:center; font-size:15px; color:#8a746b; margin-top:40px;">
      Sessions are offered ''' + ph('in-person / virtual') + ''', typically ''' + ph('session length & frequency') + '''.
    </p>
  </div>

  <!-- TESTIMONIALS: 3-card, Arizona-style -->
  <div style="width:100%; background:''' + BABY_BLUE + '''; padding:88px 0;">
    <div class="container">
      <div style="text-align:center; margin-bottom:14px;">''' + icon_quote(PEACH) + '''</div>
      <div class="testimonial-grid" style="display:grid; grid-template-columns:repeat(3, minmax(0,1fr)); gap:24px;">
        ''' + testimonial_card('J.R.', ph('Add a client testimonial here once you have permission to share one.')) + '''
        ''' + testimonial_card('M.K.', ph('Add a second client testimonial here once you have permission to share one.')) + '''
        ''' + testimonial_card('S.T.', ph('Add a third client testimonial here once you have permission to share one.')) + '''
      </div>
    </div>
  </div>

  <!-- SEO / LOCATION CONTENT -->
  <div style="width:100%; background:#ffffff; padding:80px 0;">
    <div class="container" style="max-width:760px; text-align:center;">
      <div class="eyebrow" style="justify-content:center; display:flex;">Serving San Diego &amp; California</div>
      <h2 style="font-size:32px; color:''' + WINE + '''; margin-top:14px;">EMDR Therapy in San Diego &amp; Across California</h2>
      <p style="font-size:16.5px; line-height:1.75; color:#5a4038; margin-top:18px;">
        I offer EMDR therapy in San Diego, CA for clients who want in-person sessions, and online EMDR therapy for clients located anywhere in California who prefer telehealth. Whether you&rsquo;re searching for an <strong>EMDR therapist in San Diego</strong>, an <strong>EMDR therapist in California</strong>, or an <strong>LGBTQ+ affirming trauma therapist</strong> who understands artists and neurodivergent minds, I&rsquo;d love to talk.
      </p>
      <div style="display:flex; flex-wrap:wrap; justify-content:center; gap:10px; margin-top:26px;">
        <span class="pill-tag">EMDR Therapist San Diego</span>
        <span class="pill-tag">EMDR Therapy California</span>
        <span class="pill-tag">Trauma Therapist San Diego</span>
        <span class="pill-tag">Online EMDR California</span>
        <span class="pill-tag">LGBTQ+ Affirming Therapist</span>
      </div>
    </div>
  </div>

  ''' + line_border_svg(BABY_BLUE, PEACH, height=14) + '''

  <!-- FAQ -->
  <div id="faq" class="container" style="padding:96px 48px; max-width:800px;">
    <div class="eyebrow" style="justify-content:center; display:flex;">Good to know</div>
    <h2 style="font-size:36px; color:''' + WINE + '''; margin-top:14px; text-align:center;">Frequently asked questions</h2>
    <div style="margin-top:36px; display:flex; flex-direction:column;">
      ''' + ''.join(qa(q, a) for q, a in FAQS) + '''
    </div>
  </div>

  ''' + line_border_svg(WINE, BABY_BLUE, height=16) + '''

  <!-- CONTACT: centered consult block, Arizona "get the recipes" style -->
  <div id="contact" style="width:100%; background:''' + WINE + '''; padding:100px 0;">
    <div class="container" style="text-align:center; max-width:620px;">
      <h2 style="font-size:38px; color:''' + CREAM + ''';">Ready to feel like yourself again?</h2>
      <p style="font-size:17px; line-height:1.6; color:#e9c9c2; margin-top:16px;">Reach out for a free 15-minute consultation to see if we&rsquo;re a good fit &mdash; no pressure, just a conversation.</p>
      <div style="margin-top:32px; background:''' + CREAM + '''; border-radius:22px; padding:32px; text-align:left;">
        <div style="display:grid; grid-template-columns:1fr 1fr; gap:16px;">
          <div>
            <label style="font-size:13px; font-weight:700; color:''' + WINE + ''';">Name</label>
            <div style="margin-top:6px; border:1.5px solid #e6d9b8; border-radius:10px; padding:12px 14px; color:#a89a86; font-size:14.5px;">Jordan Rivera</div>
          </div>
          <div>
            <label style="font-size:13px; font-weight:700; color:''' + WINE + ''';">Email</label>
            <div style="margin-top:6px; border:1.5px solid #e6d9b8; border-radius:10px; padding:12px 14px; color:#a89a86; font-size:14.5px;">jordan@email.com</div>
          </div>
          <div style="grid-column:1 / -1;">
            <label style="font-size:13px; font-weight:700; color:''' + WINE + ''';">What brings you here?</label>
            <div style="margin-top:6px; border:1.5px solid #e6d9b8; border-radius:10px; padding:12px 14px; color:#a89a86; font-size:14.5px;">A few sentences about what you're looking for support with...</div>
          </div>
        </div>
        <a href="#" class="btn-primary" style="width:100%; justify-content:center; margin-top:20px;">Send Request</a>
        <p style="text-align:center; font-size:13.5px; color:#a89a86; margin-top:12px;">Visual placeholder for now &mdash; connect to your booking tool of choice.</p>
      </div>
      <p style="font-size:15px; color:#e9c9c2; margin-top:26px;">Or email ''' + ph('your booking/contact email', '#7a2530', '#f3d9c9') + '''</p>
    </div>
  </div>

  <!-- FOOTER: multi-column, Arizona-style -->
  <div style="width:100%; background:''' + CREAM + '''; padding:64px 0 40px;">
    <div class="container footer-grid" style="display:grid; grid-template-columns:1.1fr 1fr 1fr 1fr; gap:32px;">
      <div>
        <div style="display:flex; align-items:center; gap:10px;">''' + logomark_fullcolor_svg(w=34, h=41) + LOGOTYPE_FOOTER + '''</div>
        <p style="font-size:14px; color:#8a746b; margin-top:14px; max-width:240px;">LGBTQ+ affirming EMDR therapy for artists, creatives, and neurodivergent adults.</p>
        <p style="font-size:13px; color:#a89a86; margin-top:10px; max-width:240px;">Serving San Diego, CA in person &middot; telehealth throughout California</p>
      </div>
      <div>
        <div class="eyebrow" style="margin-bottom:14px;">Explore</div>
        <div style="display:flex; flex-direction:column; gap:10px; font-size:14.5px; font-weight:600;">
          <a href="#about">About</a><a href="#offerings">Offerings</a><a href="#faq">FAQ</a>
        </div>
      </div>
      <div>
        <div class="eyebrow" style="margin-bottom:14px;">Get in touch</div>
        <div style="display:flex; flex-direction:column; gap:10px; font-size:14.5px; font-weight:600;">
          <span>''' + ph('contact email') + '''</span>
          <a href="#contact">Book a Consult</a>
        </div>
      </div>
      <div>
        <div class="eyebrow" style="margin-bottom:14px;">More</div>
        <div style="display:flex; flex-direction:column; gap:10px; font-size:14.5px; font-weight:600;">
          <span>''' + ph('instagram handle') + '''</span>
          <span>&copy; 2026 Hallie Parker, ''' + ph('license type — e.g. LMFT/LCSW') + '''</span>
        </div>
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
print('Main (one-page site) wrote', len(HTML), 'bytes')
