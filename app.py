from pathlib import Path
import urllib.parse
import streamlit as st

# ==========================================================
# SH CREATIVE STUDIO — Luxury creative services landing page
# Replace the contact placeholders before publishing.
# ==========================================================

st.set_page_config(
    page_title="SH Creative Studio | Where Creativity Becomes Reality",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="collapsed",
)

ROOT = Path(__file__).parent
IMG = ROOT / "images"
LOGO = IMG / "sh_logo.png"
HERO_VISUAL = IMG / "studio_hero_visual.png"

# IMPORTANT: Update these three details before deployment.
WHATSAPP_NUMBER = "919866675402"  # India country code + your WhatsApp number
INSTAGRAM_URL = "https://www.instagram.com/"  # Your studio Instagram profile
BUSINESS_EMAIL = "yourmail@example.com"  # Your business email

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600;700&family=DM+Sans:wght@300;400;500;600;700&display=swap');
:root{--gold:#d8b66b;--gold-light:#f5dfa0;--green:#062016;--green2:#0d3022;--cream:#f7f0e2;--ink:#10251b;}
html{scroll-behavior:smooth}
.stApp{background:radial-gradient(ellipse at 50% -10%,#194832 0%,#071b13 48%,#030a07 100%);color:var(--cream)}
header,#MainMenu,footer{visibility:hidden}
.block-container{max-width:1500px;padding-top:1rem;padding-bottom:3rem}
h1,h2,h3,h4,.serif{font-family:'Cormorant Garamond',serif!important}
p{line-height:1.7}
.gold-rule{height:1px;background:linear-gradient(90deg,transparent,var(--gold),transparent);margin:1.4rem 0}
.eyebrow{color:var(--gold-light);font-size:.72rem;letter-spacing:.28em;text-transform:uppercase;font-weight:600}
.hero-heading{font-family:'Cormorant Garamond',serif;font-size:clamp(3rem,6vw,6rem);line-height:.92;color:#f7e7be;margin:.5rem 0 1rem;text-shadow:0 8px 30px #0008}
.hero-sub{color:#ded8c8;font-size:1.05rem;max-width:700px}
.section-heading{font-family:'Cormorant Garamond',serif;font-size:clamp(2.25rem,4vw,3.5rem);line-height:1;color:#f5e4bb;margin:.25rem 0 .6rem}
.section-sub{color:#c9c9bb;max-width:850px}
.tag{display:inline-block;border:1px solid #d8b66b88;color:#f4dfa5;border-radius:99px;padding:6px 12px;margin:3px;font-size:.72rem;letter-spacing:.08em}
.service-card{height:100%;min-height:205px;padding:22px 20px;border:1px solid #c9a45b66;border-radius:17px;background:linear-gradient(145deg,#173c2bdd,#071810f2);box-shadow:0 12px 34px #0004;transition:.25s}
.service-card:hover{transform:translateY(-4px);border-color:#f1d58e;box-shadow:0 18px 40px #0006}
.service-icon{font-size:1.7rem;margin-bottom:10px}
.service-card h3{font-size:1.5rem;color:#f2d993;margin:0 0 8px}
.service-card p{font-size:.87rem;color:#cfcec2;line-height:1.6;margin:0}
.portfolio-tile{padding:18px;border:1px solid #d4b46c66;border-radius:15px;background:linear-gradient(145deg,#173a2a,#091a12);min-height:125px}
.portfolio-tile h3{color:#f3d995;font-size:1.35rem;margin:0 0 4px}
.portfolio-tile p{color:#c8c8bc;font-size:.83rem;margin:0}
.panel{padding:24px;border:1px solid #c9a45b66;border-radius:18px;background:#0b241a}
.step-number{font-family:'Cormorant Garamond',serif;color:var(--gold);font-size:2.4rem}
.cta{padding:clamp(25px,5vw,55px);border:1px solid #d8b66b99;border-radius:24px;background:linear-gradient(120deg,#19442f,#06170f);text-align:center;box-shadow:0 25px 65px #0005}
div.stButton>button,div.stLinkButton>a{border-radius:99px!important;border:1px solid #e4c77e!important;background:linear-gradient(110deg,#f5dfa0,#c49a48)!important;color:#13251a!important;font-weight:700!important;padding:.65rem 1.25rem!important}
div.stButton>button:hover,div.stLinkButton>a:hover{filter:brightness(1.08)}
label{color:#f1dfb6!important}
input,textarea,div[data-baseweb="select"]>div{background:#10271d!important;color:#fff8e8!important;border-color:#987a45!important}
div[data-testid="stForm"]{border:1px solid #c9a45b66;border-radius:18px;padding:22px;background:#0a2017}
a{color:#f3d995}
.small{font-size:.78rem;color:#aeb4a7}
div[data-testid="stImage"] img{border-radius:15px}
@media(max-width:700px){.hero-heading{font-size:3.2rem}.block-container{padding-left:1rem;padding-right:1rem}.service-card{min-height:160px}}
</style>
""", unsafe_allow_html=True)

# Floating WhatsApp button — visible while visitors scroll the landing page.
st.markdown(f"""
<a href="https://wa.me/{WHATSAPP_NUMBER}?text={urllib.parse.quote('Hello SH Creative Studio! I would like to enquire about your services.')}"
   target="_blank"
   style="
      position:fixed; right:24px; bottom:24px; z-index:999999;
      display:flex; align-items:center; gap:9px;
      background:linear-gradient(120deg,#f5dfa0,#c49a48);
      color:#10251b; text-decoration:none; font-weight:700;
      padding:13px 19px; border-radius:999px;
      border:1px solid #fff0bd; box-shadow:0 8px 28px #0008;
      font-family:'DM Sans',sans-serif; font-size:14px;">
   <span style="font-size:20px">☏</span> WhatsApp Us
</a>
""", unsafe_allow_html=True)

# Header / navigation
h1, h2 = st.columns([1, 4], vertical_alignment="center")
with h1:
    if LOGO.exists():
        st.image(str(LOGO), width=115)
with h2:
    st.markdown("""
    <div style="text-align:right;padding:12px 0">
      <span class="tag">HOME</span><span class="tag">SERVICES</span>
      <span class="tag">PORTFOLIO</span><span class="tag">OUR PROCESS</span>
      <span class="tag">CONTACT</span>
    </div>""", unsafe_allow_html=True)

st.markdown('<div class="gold-rule"></div>', unsafe_allow_html=True)

# Hero
left, right = st.columns([1.05, 1], gap="large", vertical_alignment="center")
with left:
    st.markdown('<div class="eyebrow">A one-stop creative studio · Personal · Family · Business</div>', unsafe_allow_html=True)
    st.markdown('<div class="hero-heading">Where your<br>ideas become<br><span style="color:#d8b66b">beautiful stories.</span></div>', unsafe_allow_html=True)
    st.markdown('<p class="hero-sub">From once-in-a-lifetime celebrations to standout business branding, SH Creative Studio creates personalised videos, AI-powered visuals, designs and digital experiences — with elegance in every detail.</p>', unsafe_allow_html=True)
    st.markdown('<div style="margin:15px 0 20px"><span class="tag">VIDEO CREATION</span><span class="tag">AI CREATIVITY</span><span class="tag">PHOTO DESIGN</span><span class="tag">BRANDING</span></div>', unsafe_allow_html=True)
    wa_hello = f"https://wa.me/{WHATSAPP_NUMBER}?text=" + urllib.parse.quote("Hello SH Creative Studio! I would like to discuss a creative project.")
    st.link_button("✦  GET A PERSONALIZED QUOTE", wa_hello)
with right:
    if HERO_VISUAL.exists():
        st.image(str(HERO_VISUAL), use_container_width=True)
    else:
        st.markdown('<div class="panel"><h2>SH Creative Studio</h2><p>Where Creativity Becomes Reality</p></div>', unsafe_allow_html=True)

st.markdown('<div class="gold-rule"></div>', unsafe_allow_html=True)

# Services
st.markdown('<div class="eyebrow">Explore what we create</div><div class="section-heading">Creative services for every moment</div><p class="section-sub">One studio, many possibilities. Select a service below and tell us the look, feeling and story you want to bring to life.</p>', unsafe_allow_html=True)

services = [
    ("💍","Wedding Invitation Videos","Elegant animated wedding invitations, couple names, dates, venue details, cultural themes and cinematic invite films."),
    ("🎞️","Wedding & Event Films","Wedding highlights, reception edits, engagement videos, event teasers, anniversary films and memorable recap videos."),
    ("🌅","Pre-Wedding & Couple Videos","Love-story films, save-the-date videos, proposal edits, couple montages, romantic reels and engagement announcements."),
    ("🍼","Baby Shower & Seemantham","Baby shower invitations, Seemantham videos, maternity announcements, pregnancy reveals and family celebration films."),
    ("👶","Newborn & Naming Ceremony","Newborn welcome videos, baby name reveals, cradle ceremony invitations, naming ceremony edits and monthly baby milestones."),
    ("🎂","Birthday Videos & Invitations","Birthday invitation videos, surprise edits, photo montages, themed birthday reels, countdowns and milestone celebrations."),
    ("🎶","Personalized Songs & AI Music","Custom birthday songs, couple songs, family tribute songs, lyrics, background music concepts and lyric videos."),
    ("✨","AI Video & Animation","AI-generated cinematic videos, animated characters, story videos, visual effects, concept scenes and creative promotional videos."),
    ("📸","One Photo – Many Creative Looks","Transform one photo into multiple artistic styles, portraits, themed looks, cinematic edits, posters and creative photo concepts."),
    ("🪄","Photo Editing & Restoration","Background changes, retouching, colour correction, enhancement, old-photo restoration, cut-outs and professional compositions."),
    ("📱","Reels, Shorts & Social Content","Instagram Reels, YouTube Shorts, channel intros, thumbnails, story creatives, festival posts and creator content packages."),
    ("🏷️","Logo Design & Brand Identity","Logo concepts, brand colours, typography, business identity, brand kits, visual guidelines and launch creatives."),
    ("💳","Visiting Cards & Stationery","Digital and print-ready visiting cards, letterheads, business cards, flyers, brochures, menus and certificates."),
    ("📣","Business Ads & Promotions","Product promos, service advertisements, offer posters, launch announcements, business reels, testimonials and campaign creatives."),
    ("🛍️","Product & Catalogue Designs","Product posters, price lists, digital catalogues, social media product cards, menus and promotional banners."),
    ("🎨","Invitations & Digital Designs","Housewarming, engagement, anniversary, festival, religious, school, corporate and family event invitations."),
    ("📚","Presentations & Educational Visuals","Presentation slides, educational posters, explainer visuals, learning videos, worksheets and event certificates."),
    ("🌟","Custom & AI-Powered Creations","Name art, digital keepsakes, festival greetings, caricature-style concepts, AR-inspired visuals and unique ideas.")
]

grid = st.columns(3, gap="medium")
for idx, (icon, title, desc) in enumerate(services):
    with grid[idx % 3]:
        st.markdown(f'<div class="service-card"><div class="service-icon">{icon}</div><h3>{title}</h3><p>{desc}</p></div>', unsafe_allow_html=True)

st.markdown('<div class="gold-rule"></div>', unsafe_allow_html=True)

# Signature collections / portfolio categories
st.markdown('<div class="eyebrow">A glimpse of our creative world</div><div class="section-heading">Explore our collections</div><p class="section-sub">A portfolio can grow with every project. These are the collections your customers can explore when they visit the studio.</p>', unsafe_allow_html=True)
portfolio = [
    ("💒 Wedding Collection","Invitations · Pre-wedding · Highlights · Engagement"),
    ("🧸 Little Moments","Baby shower · Seemantham · Newborn · Birthdays"),
    ("🎼 Music & Motion","AI songs · Lyric videos · AI video · Animation"),
    ("🖼️ Photo Art Studio","Photo transformations · Portraits · Editing · Restoration"),
    ("🏢 Business Identity","Logos · Visiting cards · Branding · Promotions"),
    ("📲 Social Media Studio","Reels · Shorts · Thumbnails · Campaign creatives")
]
pcols = st.columns(3, gap="medium")
for idx,(title,desc) in enumerate(portfolio):
    with pcols[idx%3]:
        st.markdown(f'<div class="portfolio-tile"><h3>{title}</h3><p>{desc}</p></div>',unsafe_allow_html=True)

st.markdown('<div class="gold-rule"></div>', unsafe_allow_html=True)

# Why choose us
st.markdown('<div class="eyebrow">The SH creative touch</div><div class="section-heading">Thoughtful design. Personal meaning. Polished results.</div>', unsafe_allow_html=True)
why = st.columns(4, gap="medium")
why_items = [
    ("✧","Personalised Concepts","Created around your occasion, people, preferences and story."),
    ("♛","Luxury Aesthetic","Elegant layouts, refined typography and carefully balanced visuals."),
    ("∞","Many Services, One Studio","Videos, songs, photos, design, branding and promotions in one place."),
    ("♡","Made with Care","Clear communication, attention to detail and a creative-first approach.")
]
for col,(ico,title,desc) in zip(why,why_items):
    with col:
        st.markdown(f'<div class="panel" style="height:100%"><div style="font-size:1.8rem;color:#e5c777">{ico}</div><h3 style="font-size:1.45rem;color:#f1d895">{title}</h3><p style="font-size:.87rem;color:#c9c9bd">{desc}</p></div>',unsafe_allow_html=True)

st.markdown('<div class="gold-rule"></div>', unsafe_allow_html=True)

# Process
st.markdown('<div class="eyebrow">From first message to final delivery</div><div class="section-heading">Our simple creative process</div>', unsafe_allow_html=True)
steps = [
    ("01","Share your idea","Tell us the occasion, purpose, names, dates and what you have in mind."),
    ("02","Choose your style","Discuss references, colours, mood, format and delivery requirements."),
    ("03","We create your design","We shape the video, song, image, design or brand creative."),
    ("04","Review & receive","Review the agreed draft, share feedback and receive the final files.")
]
sc = st.columns(4, gap="medium")
for col,(n,title,desc) in zip(sc,steps):
    with col:
        st.markdown(f'<div class="panel" style="height:100%"><div class="step-number">{n}</div><h3 style="color:#f2d995;font-size:1.4rem">{title}</h3><p style="font-size:.87rem;color:#c9c9bd">{desc}</p></div>',unsafe_allow_html=True)

# Enquiry / contact
st.markdown('<div class="gold-rule"></div>', unsafe_allow_html=True)
st.markdown('<div class="cta"><div class="eyebrow">Your story deserves a beautiful design</div><div class="section-heading">Let’s create something unforgettable.</div><p class="section-sub" style="margin:0 auto 12px">Share your project details and we’ll get in touch to discuss the creative direction and quote.</p></div>',unsafe_allow_html=True)

with st.form("project_enquiry", clear_on_submit=False):
    c1,c2 = st.columns(2)
    with c1:
        customer_name = st.text_input("Your name *")
        contact = st.text_input("WhatsApp number or email *")
        category = st.selectbox("Select a service", [s[1] for s in services] + ["I have a different creative idea"])
    with c2:
        occasion_date = st.text_input("Event date / required delivery date (optional)")
        style = st.selectbox("Preferred style", ["Luxury & elegant","Traditional","Modern & minimal","Cute & colourful","Cinematic","Not sure — guide me"])
        output = st.selectbox("What do you need?", ["Video","Song / music","Photo design","Branding / business design","Multiple services","Not sure yet"])
    brief = st.text_area("Tell us about your idea", placeholder="Names, event details, text, preferred colours, photos you have, video duration, size or any special instructions…")
    send = st.form_submit_button("PREPARE MY WHATSAPP ENQUIRY")
    if send:
        if not customer_name.strip() or not contact.strip():
            st.error("Please enter your name and a contact detail.")
        elif "X" in WHATSAPP_NUMBER:
            st.warning("Please add your WhatsApp number in app.py before using the enquiry button.")
        else:
            msg = (
                f"Hello SH Creative Studio!%0A"
                f"Name: {urllib.parse.quote(customer_name)}%0A"
                f"Contact: {urllib.parse.quote(contact)}%0A"
                f"Service: {urllib.parse.quote(category)}%0A"
                f"Date: {urllib.parse.quote(occasion_date)}%0A"
                f"Style: {urllib.parse.quote(style)}%0A"
                f"Requirement: {urllib.parse.quote(output)}%0A"
                f"Details: {urllib.parse.quote(brief)}"
            )
            st.success("Your enquiry is ready. Tap the button below to send it on WhatsApp.")
            st.link_button("SEND ENQUIRY ON WHATSAPP", f"https://wa.me/{WHATSAPP_NUMBER}?text={msg}")

st.markdown('<div class="gold-rule"></div>', unsafe_allow_html=True)
f1,f2 = st.columns([2,1])
with f1:
    st.markdown('<div style="font-family:Cormorant Garamond,serif;font-size:2rem;color:#f2d995">SH Creative Studio</div><div class="small">WHERE CREATIVITY BECOMES REALITY · Personal stories, creative visuals and brand experiences.</div>',unsafe_allow_html=True)
with f2:
    st.markdown(f'<div style="text-align:right;font-size:.9rem"> <a href="{INSTAGRAM_URL}">Instagram</a> &nbsp; · &nbsp; <a href="mailto:{BUSINESS_EMAIL}">Email us</a></div>',unsafe_allow_html=True)
st.markdown('<p class="small" style="text-align:center;margin-top:28px">© 2026 SH Creative Studio. All rights reserved.</p>',unsafe_allow_html=True)
