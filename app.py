
from pathlib import Path
import urllib.parse
import streamlit as st

# ==========================================================
# SH CREATIVE STUDIO 2.0
# Creative Services + Developer & AI Solutions
# ==========================================================

st.set_page_config(
    page_title="SH Creative Studio | Creative & AI Solutions",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="collapsed"
)

ROOT = Path(__file__).parent
IMG = ROOT / "images"
LOGO = IMG / "sh_logo.png"
HERO_VISUAL = IMG / "studio_hero_visual.png"

WHATSAPP_NUMBER = "919866675402"
INSTAGRAM_URL = "https://www.instagram.com/"
BUSINESS_EMAIL = "yourmail@example.com"

# -------------------- DESIGN --------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600;700&family=DM+Sans:wght@300;400;500;600;700&display=swap');

:root {
    --gold: #d8b66b;
    --gold-light: #f5dfa0;
    --green: #062016;
    --cream: #f7f0e2;
}

html { scroll-behavior: smooth; }

.stApp {
    background: radial-gradient(ellipse at 50% -10%, #194832 0%, #071b13 48%, #030a07 100%);
    color: var(--cream);
}

header, #MainMenu, footer { visibility: hidden; }

.block-container {
    max-width: 1450px;
    padding-top: 1rem;
    padding-bottom: 3rem;
}

h1, h2, h3, h4 {
    font-family: 'Cormorant Garamond', serif !important;
}

p { line-height: 1.7; }

.gold-rule {
    height: 1px;
    background: linear-gradient(90deg, transparent, var(--gold), transparent);
    margin: 1.5rem 0;
}

.eyebrow {
    color: var(--gold-light);
    font-size: .72rem;
    letter-spacing: .25em;
    text-transform: uppercase;
    font-weight: 600;
}

.hero-heading {
    font-family: 'Cormorant Garamond', serif;
    font-size: clamp(3rem, 6vw, 5.5rem);
    line-height: .98;
    color: #f7e7be;
    margin: .5rem 0 1rem;
}

.section-heading {
    font-family: 'Cormorant Garamond', serif;
    font-size: clamp(2.2rem, 4vw, 3.4rem);
    line-height: 1.05;
    color: #f5e4bb;
    margin: .3rem 0 .7rem;
}

.section-sub {
    color: #c9c9bb;
    max-width: 850px;
}

.tag {
    display: inline-block;
    border: 1px solid #d8b66b88;
    color: #f4dfa5;
    border-radius: 99px;
    padding: 6px 12px;
    margin: 3px;
    font-size: .72rem;
    letter-spacing: .06em;
}

.service-card, .solution-card, .portfolio-tile {
    padding: 22px;
    border: 1px solid #c9a45b66;
    border-radius: 17px;
    background: linear-gradient(145deg, #173c2bdd, #071810f2);
    box-shadow: 0 12px 34px #0004;
    min-height: 190px;
    height: 100%;
}

.service-card h3, .solution-card h3, .portfolio-tile h3 {
    color: #f2d993;
    font-size: 1.5rem;
    margin-bottom: 8px;
}

.service-card p, .solution-card p, .portfolio-tile p {
    font-size: .88rem;
    color: #cfcec2;
}

.panel {
    padding: 25px;
    border: 1px solid #c9a45b66;
    border-radius: 18px;
    background: #0b241a;
}

.step-number {
    font-family: 'Cormorant Garamond', serif;
    color: var(--gold);
    font-size: 2.4rem;
}

.cta {
    padding: 35px;
    border: 1px solid #d8b66b99;
    border-radius: 24px;
    background: linear-gradient(120deg, #19442f, #06170f);
    text-align: center;
}

div.stButton > button,
div.stLinkButton > a,
button[kind="primary"] {
    border-radius: 99px !important;
    border: 1px
