from pathlib import Path
import streamlit as st
import urllib.parse

# =====================================================
# SH CREATIVE STUDIO 2.0
# Creative Services + Developer & AI Solutions
# =====================================================

st.set_page_config(
    page_title="SH Creative Studio | Creative & AI Solutions",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="collapsed"
)

ROOT = Path(__file__).parent
IMG = ROOT / "images"
LOGO = IMG / "sh_logo.png"
HERO = IMG / "studio_hero_visual.png"

WHATSAPP_NUMBER = "919866675402"
INSTAGRAM_URL = "https://www.instagram.com/"
BUSINESS_EMAIL = "yourmail@example.com"


def wa_link(message):
    return (
        f"https://wa.me/{WHATSAPP_NUMBER}"
        f"?text={urllib.parse.quote(message)}"
    )


# =====================================================
# DESIGN
# =====================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600;700&family=DM+Sans:wght@300;400;500;600;700&display=swap');

:root {
    --gold:#d8b66b;
    --gold-light:#f5dfa0;
    --cream:#f7f0e2;
}

html { scroll-behavior:smooth; }

.stApp {
    background:radial-gradient(ellipse at 50% -10%,#194832 0%,#071b13 48%,#030a07 100%);
    color:var(--cream);
}

header,#MainMenu,footer { visibility:hidden; }

.block-container {
    max-width:1450px;
    padding-top:1rem;
    padding-bottom:3rem;
}

h1,h2,h3,h4 {
    font-family:'Cormorant Garamond',serif!important;
}

p { line-height:1.7; }

.gold-rule {
    height:1px;
    background:linear-gradient(90deg,transparent,var(--gold),transparent);
    margin:1.5rem 0;
}

.eyebrow {
    color:var(--gold-light);
    font-size:.72rem;
    letter-spacing:.25em;
    text-transform:uppercase;
    font-weight:600;
}

.hero-heading {
    font-family:'Cormorant Garamond',serif;
    font-size:clamp(3rem,6vw,5.5rem);
    line-height:.98;
    color:#f7e7be;
    margin:.5rem 0 1rem;
}

.section-heading {
    font-family:'Cormorant Garamond',serif;
    font-size:clamp(2.2rem,4vw,3.4rem);
    line-height:1.05;
    color:#f5e4bb;
    margin:.3rem 0 .7rem;
}

.section-sub { color:#c9c9bb; max-width:850px; }

.tag {
    display:inline-block;
    border:1px solid #d8b66b88;
    color:#f4dfa5;
    border-radius:99px;
    padding:6px 12px;
    margin:3px;
    font-size:.72rem;
    letter-spacing:.06em;
}

.service-card,.solution-card,.portfolio-tile,.panel {
    padding:22px;
    border:1px solid #c9a45b66;
    border-radius:17px;
    background:linear-gradient(145deg,#173c2bdd,#071810f2);
    box-shadow:0 12px 34px #0004;
    min-height:175px;
    height:100%;
}

.service-card h3,.solution-card h3,.portfolio-tile h3 {
    color:#f2d993;
    font-size:1.5rem;
    margin-bottom:8px;
}

.service-card p,.solution-card p,.portfolio-tile p {
    font-size:.88rem;
    color:#cfcec2;
}

.panel h3 { color:#f2d993; }

.step-number {
    font-family:'Cormorant Garamond',serif;
    color:var(--gold);
    font-size:2.4rem;
}

.cta {
    padding:35px;
    border:1px solid #d8b66b99;
    border-radius:24px;
    background:linear-gradient(120deg,#19442f,#06170f);
    text-align:center;
}

div.stButton>button,div.stLinkButton>a {
    border-radius:99px!important;
    border:1px solid #e4c77e!important;
    background:linear-gradient(110deg,#f5dfa0,#c49a48)!important;
    color:#13251a!important;
    font-weight:700!important;
    padding:.65rem 1.1rem!important;
}

div.stButton>button:hover,div.stLinkButton>a:hover {
    filter:brightness(1.08);
}

label { color:#f1dfb6!important; }

input,textarea,div[data-baseweb="select"]>div {
    background:#10271d!important;
    color:#fff8e8!important;
    border-color:#987a45!important;
}

div[data-testid="stForm"] {
    border:1px solid #c9a45b66;
    border-radius:18px;
    padding:22px;
    background:#0a2017;
}

a { color:#f3d995; }

.small { font-size:.78rem; color:#aeb4a7; }

div[data-testid="stImage"] img { border-radius:15px; }

@media(max-width:700px) {
    .hero-heading { font-size:3rem; }
    .block-container { padding-left:1rem; padding-right:1rem; }
}
</style>
""", unsafe_allow_html=True)


# =====================================================
# CREATIVE SERVICES
# =====================================================

creative_services = [
    ("💍","Wedding Invitation Videos","Elegant animated wedding invitations and cinematic invite films."),
    ("🎞️","Wedding & Event Films","Wedding highlights, reception edits and event recap videos."),
    ("🌅","Pre-Wedding & Couple Videos","Romantic stories, save-the-date videos and couple montages."),
    ("🍼","Baby Shower & Seemantham","Baby shower invitations and maternity announcements."),
    ("👶","Newborn & Naming Ceremony","Newborn welcome videos and naming ceremony invitations."),
    ("🎂","Birthday Videos & Invitations","Birthday invitations, photo montages and celebration reels."),
    ("🎶","Personalized Songs & AI Music","Custom songs, lyrics and family tribute music."),
    ("✨","AI Video & Animation","AI-generated cinematic videos and animated scenes."),
    ("📸","Creative Photo Transformations","Creative portraits, artistic styles and themed photo concepts."),
    ("🪄","Photo Editing & Restoration","Background changes, enhancement and old-photo restoration."),
    ("📱","Reels, Shorts & Social Content","Instagram Reels, YouTube Shorts and thumbnails."),
    ("🏷️","Logo & Brand Identity","Logo concepts, brand colours and visual identity."),
    ("💳","Visiting Cards & Stationery","Business cards, flyers, brochures and letterheads."),
    ("📣","Business Ads & Promotions","Business advertisements, offer posters and promotional reels."),
    ("🛍️","Product & Catalogue Designs","Product posters, digital catalogues and promotional banners."),
    ("🎨","Invitations & Digital Designs","Family, festival, school and corporate invitations."),
    ("📚","Presentations & Educational Visuals","Presentation slides, educational posters and explainer visuals."),
    ("🌟","Custom AI Creations","Unique creative ideas and personalised digital designs.")
]


# =====================================================
# DEVELOPER & AI SOLUTIONS
# =====================================================

developer_solutions = [
    {
        "icon":"🌐",
        "title":"Website Development",
        "desc":"Professional websites for businesses and organisations.",
        "features":[
            "Hospital & Healthcare Websites",
            "Clinic & Doctor Websites",
            "Real Estate & Property Listing Websites",
            "Builders & Construction Websites",
            "Restaurant Websites",
            "Beauty Parlour Websites",
            "Educational Websites",
            "Business & Portfolio Websites",
            "E-commerce Websites"
        ]
    },
    {
        "icon":"💻",
        "title":"Personalized Web Applications",
        "desc":"Custom applications designed around your business workflow.",
        "features":[
            "Smart Billing Systems",
            "Inventory Management",
            "Customer Management",
            "Appointment Booking",
            "Order Management",
            "Employee Management"
        ]
    },
    {
        "icon":"🤖",
        "title":"Customer AI Agents",
        "desc":"AI-powered agents to help businesses respond to customer questions.",
        "features":[
            "Customer Support Agents",
            "WhatsApp Enquiry Agents",
            "Product Information Agents",
            "Appointment Assistance",
            "Lead Collection Agents"
        ]
    },
    {
        "icon":"⚙️",
        "title":"Business Automation",
        "desc":"Automate repetitive business tasks and workflows.",
        "features":[
            "Google Sheets Automation",
            "Form Submission Automation",
            "Email Notifications",
            "Customer Follow-ups",
            "Order Processing",
            "WhatsApp Notifications"
        ]
    },
    {
        "icon":"🧠",
        "title":"AI Assistants",
        "desc":"Custom AI assistants for personal, educational and business tasks.",
        "features":[
            "Personal AI Assistant",
            "Business AI Assistant",
            "Educational AI Assistant",
            "Content Writing Assistant",
            "Customer Query Assistant"
        ]
    },
    {
        "icon":"📲",
        "title":"QR-Based Solutions",
        "desc":"Smart QR experiences for restaurants, shops and businesses.",
        "features":[
            "QR Table Ordering",
            "Restaurant Digital Menu",
            "Product QR Catalogue",
            "Customer Feedback QR",
            "QR Information Pages"
        ]
    },
    {
        "icon":"📊",
        "title":"Data Analytics Dashboards",
        "desc":"Understand business performance through interactive dashboards.",
        "features":[
            "Business Sales Dashboard",
            "Monthly Revenue Dashboard",
            "Customer Analytics",
            "Inventory Reports",
            "Performance Reports"
        ]
    },
    {
        "icon":"✨",
        "title":"Custom AI Solutions",
        "desc":"Custom digital and AI solutions for unique business requirements.",
        "features":[
            "Custom AI Applications",
            "Business-specific AI Tools",
            "Document Assistance Tools",
            "Workflow Solutions",
            "Custom Digital Products"
        ]
    }
]


# =====================================================
# PORTFOLIO PROJECTS
# =====================================================

projects = [
    ("🧾","Smart Billing System",
     "A billing project designed to simplify business transactions.",
     "Web Application"),
    ("📱","Social Media Post Generator",
     "A creative project for preparing social media content.",
     "Creative & AI Tools"),
    ("🍽️","QR Table Ordering System",
     "A QR-based restaurant ordering concept with digital menus.",
     "QR Solutions"),
    ("💄","Sheena Beauty Parlour Website",
     "A beauty parlour website with service information and WhatsApp enquiry.",
     "Website Development"),
    ("🎬","AI Creative Projects",
     "AI-assisted image, video and creative content projects.",
     "Creative Services")
]


# =====================================================
# PAGE NAVIGATION
# =====================================================

if "page" not in st.session_state:
    st.session_state.page = "Home"

if "selected_solution" not in st.session_state:
    st.session_state.selected_solution = 0


def go_to(page):
    st.session_state.page = page
    st.rerun()


# =====================================================
# HEADER
# =====================================================

left,right = st.columns([1,4],vertical_alignment="center")

with left:
    if LOGO.exists():
        st.image(str(LOGO),width=115)
    else:
        st.markdown("## ✨ SH")

with right:
    nav = st.columns(5)

    nav_items = [
        ("HOME","Home"),
        ("SOLUTIONS","Solutions"),
        ("PORTFOLIO","Portfolio"),
        ("ABOUT","About"),
        ("GET QUOTE","Quotation")
    ]

    for col,(label,page) in zip(nav,nav_items):
        with col:
            if st.button(label,key=f"nav_{page}",use_container_width=True):
                go_to(page)

st.markdown('<div class="gold-rule"></div>',unsafe_allow_html=True)


# =====================================================
# HOME
# =====================================================

if st.session_state.page == "Home":

    left,right = st.columns([1.05,1],gap="large",
                            vertical_alignment="center")

    with left:
        st.markdown(
            '<div class="eyebrow">Creative Studio · Digital Solutions · AI</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="hero-heading">Where your ideas become '
            '<span style="color:#d8b66b">beautiful realities.</span></div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<p class="section-sub">From personalised creative experiences '
            'to intelligent business applications, SH Creative Studio '
            'brings creativity and technology together.</p>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<span class="tag">CREATIVE SERVICES</span>'
            '<span class="tag">WEB DEVELOPMENT</span>'
            '<span class="tag">AI SOLUTIONS</span>'
            '<span class="tag">AUTOMATION</span>',
            unsafe_allow_html=True
        )

        if st.button("✦ EXPLORE OUR SOLUTIONS",key="home_explore"):
            go_to("Solutions")

        st.link_button(
            "GET A QUOTATION ON WHATSAPP",
            wa_link("Hello SH Creative Studio! I would like a quotation.")
        )

    with right:
        if HERO.exists():
            st.image(str(HERO),use_container_width=True)
        else:
            st.markdown(
                '<div class="panel"><h2>SH Creative Studio</h2>'
                '<p>Where Creativity Becomes Reality</p></div>',
                unsafe_allow_html=True
            )

    st.markdown('<div class="gold-rule"></div>',unsafe_allow_html=True)

    st.markdown(
        '<div class="eyebrow">Two worlds. One studio.</div>'
        '<div class="section-heading">What We Do</div>',
        unsafe_allow_html=True
    )

    a,b = st.columns(2,gap="large")

    with a:
        st.markdown(
            '<div class="panel"><h2>🎨 Creative Services</h2>'
            '<p>Videos, personalised songs, photo editing, branding, '
            'social media content and promotional designs.</p></div>',
            unsafe_allow_html=True
        )
        if st.button("EXPLORE CREATIVE SERVICES",key="creative_home"):
            go_to("Creative")

    with b:
        st.markdown(
            '<div class="panel"><h2>💻 Developer & AI Solutions</h2>'
            '<p>Websites, business applications, AI agents, automation, '
            'QR solutions and custom digital systems.</p></div>',
            unsafe_allow_html=True
        )
        if st.button("EXPLORE DEVELOPER SOLUTIONS",key="developer_home"):
            go_to("Solutions")


# =====================================================
# CREATIVE SERVICES PAGE
# =====================================================

elif st.session_state.page == "Creative":

    st.markdown('<div class="eyebrow">Our creative world</div>',
                unsafe_allow_html=True)
    st.markdown('<div class="section-heading">Creative Services</div>',
                unsafe_allow_html=True)

    cols = st.columns(3,gap="medium")

    for i,(icon,title,desc) in enumerate(creative_services):
        with cols[i%3]:
            st.markdown(
                f'<div class="service-card">'
                f'<div style="font-size:1.8rem">{icon}</div>'
                f'<h3>{title}</h3><p>{desc}</p></div>',
                unsafe_allow_html=True
            )

            st.link_button(
                "ENQUIRE ON WHATSAPP",
                wa_link(f"Hello! I am interested in {title}."),
                use_container_width=True
            )


# =====================================================
# DEVELOPER SOLUTIONS PAGE
# =====================================================

elif st.session_state.page == "Solutions":

    st.markdown('<div class="eyebrow">Explore our solutions</div>',
                unsafe_allow_html=True)
    st.markdown(
        '<div class="section-heading">Solutions designed for real-world needs</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<p class="section-sub">Explore our Developer & AI Solutions. '
        'Choose a service to learn about its features and possibilities.</p>',
        unsafe_allow_html=True
    )

    cols = st.columns(2,gap="medium")

    for i,item in enumerate(developer_solutions):
        with cols[i%2]:
            st.markdown(
                f'<div class="solution-card">'
                f'<div style="font-size:2rem">{item["icon"]}</div>'
                f'<h3>{item["title"]}</h3>'
                f'<p>{item["desc"]}</p></div>',
                unsafe_allow_html=True
            )

            if st.button(
                f"EXPLORE {item['title'].upper()}",
                key=f"solution_{i}",
                use_container_width=True
            ):
                st.session_state.selected_solution = i
                go_to("Solution Details")

    st.markdown('<div class="gold-rule"></div>',unsafe_allow_html=True)

    st.markdown("### Need a custom solution?")

    st.link_button(
        "GET A QUOTATION ON WHATSAPP",
        wa_link("Hello SH Creative Studio! I need a custom Developer or AI solution.")
    )


# =====================================================
# SOLUTION DETAILS
# =====================================================

elif st.session_state.page == "Solution Details":

    item = developer_solutions[st.session_state.selected_solution]

    st.markdown('<div class="eyebrow">Explore our solutions</div>',
                unsafe_allow_html=True)

    st.markdown(
        f'<div class="section-heading">{item["icon"]} {item["title"]}</div>',
        unsafe_allow_html=True
    )

    st.write(item["desc"])

    st.markdown('<div class="gold-rule"></div>',unsafe_allow_html=True)

    st.markdown("### What we can create")

    for feature in item["features"]:
        st.markdown(f"- {feature}")

    st.markdown('<div class="gold-rule"></div>',unsafe_allow_html=True)

    st.markdown("### Our Development Process")

    a,b,c = st.columns(3)

    with a:
        st.markdown(
            '<div class="panel"><div class="step-number">01</div>'
            '<h3>Understand</h3><p>We understand your business requirements.</p></div>',
            unsafe_allow_html=True
        )

    with b:
        st.markdown(
            '<div class="panel"><div class="step-number">02</div>'
            '<h3>Design & Develop</h3><p>We plan and build your solution.</p></div>',
            unsafe_allow_html=True
        )

    with c:
        st.markdown(
            '<div class="panel"><div class="step-number">03</div>'
            '<h3>Deliver</h3><p>We test the project and discuss delivery.</p></div>',
            unsafe_allow_html=True
        )

    st.markdown('<div class="gold-rule"></div>',unsafe_allow_html=True)

    st.link_button(
        "GET A QUOTATION ON WHATSAPP",
        wa_link(
            f"Hello SH Creative Studio! I am interested in {item['title']}. "
            "Please share the details and quotation."
        )
    )

    if st.button("← BACK TO ALL SOLUTIONS"):
        go_to("Solutions")


# =====================================================
# PORTFOLIO
# =====================================================

elif st.session_state.page == "Portfolio":

    st.markdown('<div class="eyebrow">Our work & projects</div>',
                unsafe_allow_html=True)
    st.markdown(
        '<div class="section-heading">Explore Our Portfolio</div>',
        unsafe_allow_html=True
    )

    st.write("A selection of creative and digital projects from SH Creative Studio.")

    cols = st.columns(2,gap="medium")

    for i,(icon,title,desc,category) in enumerate(projects):
        with cols[i%2]:
            st.markdown(
                f'<div class="portfolio-tile">'
                f'<div style="font-size:2rem">{icon}</div>'
                f'<h3>{title}</h3>'
                f'<p>{desc}</p>'
                f'<span class="tag">{category}</span></div>',
                unsafe_allow_html=True
            )

            st.link_button(
                "ASK ABOUT THIS PROJECT",
                wa_link(f"Hello! I would like to know more about {title}."),
                use_container_width=True
            )

    st.caption(
        "Project descriptions are introductory summaries. "
        "Ask us for available demonstrations."
    )


# =====================================================
# ABOUT
# =====================================================

elif st.session_state.page == "About":

    st.markdown('<div class="eyebrow">About our studio</div>',
                unsafe_allow_html=True)
    st.markdown(
        '<div class="section-heading">Creativity Meets Technology</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="panel"><h2>SH Creative Studio</h2>'
        '<p>We bring creative ideas and digital technology together. '
        'Our services include personalised creative content, website '
        'development, business applications and AI-powered solutions.</p>'
        '<p>Our aim is to understand each requirement and create a '
        'solution that is useful, clear and thoughtfully designed.</p></div>',
        unsafe_allow_html=True
    )

    st.markdown('<div class="gold-rule"></div>',unsafe_allow_html=True)

    a,b = st.columns(2)

    with a:
        st.markdown(
            '<div class="panel"><h3>🎨 Creative Services</h3>'
            '<p>Videos, images, songs, branding, social media content '
            'and promotional designs.</p></div>',
            unsafe_allow_html=True
        )

    with b:
        st.markdown(
            '<div class="panel"><h3>💻 Developer & AI Solutions</h3>'
            '<p>Websites, applications, AI agents, automation, '
            'dashboards and custom digital solutions.</p></div>',
            unsafe_allow_html=True
        )


# =====================================================
# GET A QUOTATION
# =====================================================

elif st.session_state.page == "Quotation":

    st.markdown('<div class="eyebrow">Start your project</div>',
                unsafe_allow_html=True)
    st.markdown(
        '<div class="section-heading">Get a Quotation</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Share your requirement. We will discuss your project "
        "and provide a quotation."
    )

    all_services = (
        [s[1] for s in creative_services]
        + [s["title"] for s in developer_solutions]
        + ["Other / Custom Requirement"]
    )

    with st.form("quotation_form"):

        name = st.text_input("Your Name *")
        phone = st.text_input("WhatsApp Number *")
        business = st.text_input("Business / Organisation Name")

        category = st.selectbox(
            "Select Your Requirement",
            all_services
        )

        budget = st.selectbox(
            "Approximate Budget",
            [
                "Not decided",
                "Below ₹5,000",
                "₹5,000 – ₹10,000",
                "₹10,000 – ₹25,000",
                "₹25,000+"
            ]
        )

        details = st.text_area(
            "Tell us about your project",
            placeholder="Describe your requirements, features and timeline..."
        )

        submit = st.form_submit_button("PREPARE MY WHATSAPP QUOTATION")

        if submit:

            if not name.strip() or not phone.strip():
                st.error("Please enter your name and WhatsApp number.")

            else:
                message = (
                    "Hello SH Creative Studio!\n\n"
                    f"Name: {name}\n"
                    f"Phone: {phone}\n"
                    f"Business: {business}\n"
                    f"Requirement: {category}\n"
                    f"Budget: {budget}\n"
                    f"Project Details: {details}\n\n"
                    "Please contact me with the quotation."
                )

                st.success("Your quotation request is ready.")

                st.link_button(
                    "SEND QUOTATION REQUEST ON WHATSAPP",
                    wa_link(message)
                )


# =====================================================
# FOOTER
# =====================================================

st.markdown('<div class="gold-rule"></div>',unsafe_allow_html=True)

f1,f2 = st.columns([2,1])

with f1:
    st.markdown(
        '<div style="font-family:Cormorant Garamond,serif;'
        'font-size:2rem;color:#f2d995">SH Creative Studio</div>'
        '<div class="small">WHERE CREATIVITY BECOMES REALITY · '
        'Creative Services · Developer & AI Solutions</div>',
        unsafe_allow_html=True
    )

with f2:
    st.markdown(
        f'<div style="text-align:right;font-size:.9rem">'
        f'<a href="{INSTAGRAM_URL}" target="_blank">Instagram</a> '
        f'&nbsp; · &nbsp; <a href="mailto:{BUSINESS_EMAIL}">Email us</a>'
        f'</div>',
        unsafe_allow_html=True
    )

st.markdown(
    '<p class="small" style="text-align:center;margin-top:28px">'
    '© 2026 SH Creative Studio. All rights reserved.</p>',
    unsafe_allow_html=True
)


# =====================================================
# FLOATING WHATSAPP BUTTON
# =====================================================

st.markdown(
    f"""
    <a href="{wa_link('Hello SH Creative Studio! I would like to enquire about your services.')}"
       target="_blank"
       style="
       position:fixed;
       right:22px;
       bottom:22px;
       z-index:999999;
       background:linear-gradient(120deg,#f5dfa0,#c49a48);
       color:#10251b;
       text-decoration:none;
       font-weight:700;
       padding:13px 19px;
       border-radius:999px;
       border:1px solid #fff0bd;
       box-shadow:0 8px 28px #0008;
       font-family:'DM Sans',sans-serif;
       font-size:14px;">
       ☏ WhatsApp Us
    </a>
    """,
    unsafe_allow_html=True
)
# ==========================================
# SH CREATIVE STUDIO AI ASSISTANT
# ==========================================

st.markdown(
    '<div class="gold-rule"></div>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="cta">
    <div class="eyebrow">YOUR DIGITAL ASSISTANT</div>
    <h2 class="section-heading">
        Meet Our AI Assistant
    </h2>
    <p>
        Welcome to SH Creative Studio!
        How can we help you today?
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("### 🤖 Chat With SH Creative Studio")

st.write(
    "Ask our AI Assistant about our services, "
    "AI videos, websites, graphic designing, "
    "business automation and more."
)

# ==========================================
# SH CREATIVE STUDIO AI CHAT
# ==========================================

import streamlit.components.v1 as components

N8N_CHAT_URL = "https://hseena.app.n8n.cloud/webhook/0d66c7a8-eb4b-4719-a97a-f421db7d47bc/chat"

st.markdown('<div class="gold-rule"></div>', unsafe_allow_html=True)

st.markdown("""
<div class="cta">
    <div class="eyebrow">YOUR DIGITAL ASSISTANT</div>
    <h2 class="section-heading">Meet Our AI Assistant</h2>
    <p>Welcome to SH Creative Studio! How can we help you today?</p>
</div>
""", unsafe_allow_html=True)

components.html("""
<link href="https://cdn.jsdelivr.net/npm/@n8n/chat/dist/style.css" rel="stylesheet" />
<div id="n8n-chat" style="height:600px; width:100%;"></div>
<script type="module">
    import { createChat } from 'https://cdn.jsdelivr.net/npm/@n8n/chat/dist/chat.bundle.es.js';

    createChat({
        webhookUrl: 'https://hseena.app.n8n.cloud/webhook/0d66c7a8-eb4b-4719-a97a-f421db7d47bc/chat',
        target: '#n8n-chat',
        mode: 'fullscreen',
        showWelcomeScreen: false,
        initialMessages: [
            'Welcome to SH Creative Studio! How can I help you today?'
        ]
    });
</script>
""", height=650, scrolling=False)

st.markdown(
    '<div class="gold-rule"></div>',
    unsafe_allow_html=True
)

