# SH Creative Studio — Luxury Streamlit Landing Page

A responsive, wide-layout luxury landing page for SH Creative Studio, styled in deep emerald green and gold.

## Included
- `app.py` — complete Streamlit landing page
- `requirements.txt` — dependencies
- `images/sh_logo.png` — your supplied SH Creative Studio logo
- `images/studio_hero_visual.png` — custom luxury creative-studio visual

## Run locally
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

## Before deployment
Open `app.py` and update:
- WhatsApp is already configured as **+91 98666 75402**, including a floating WhatsApp button.
- `INSTAGRAM_URL` — your studio Instagram profile
- `BUSINESS_EMAIL` — your business email

## Deploy with GitHub + Streamlit Community Cloud
1. Create a GitHub repository.
2. Upload `app.py`, `requirements.txt`, `README.md`, and the complete `images` folder.
3. Sign in to Streamlit Community Cloud and connect GitHub.
4. Choose the repository and branch, then set `app.py` as the main file.
5. Deploy.

Keep both image files inside `images/` with their current names.
