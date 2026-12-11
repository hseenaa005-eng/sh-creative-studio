# ==========================================
# SH CREATIVE STUDIO AI CHAT ASSISTANT
# ==========================================

st.markdown('<div class="gold-rule"></div>',
            unsafe_allow_html=True)

st.markdown("""
<div class="cta">
    <div class="eyebrow">YOUR DIGITAL ASSISTANT</div>
    <h2 class="section-heading">
        Meet Our AI Assistant
    </h2>
    <p>
        Have questions about our services?
        Our AI Assistant is here to help you.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("### 💬 Chat With SH Creative Studio")

st.write(
    "Ask us about AI Videos, Website Development, "
    "Graphic Designing, Business Automation and more."
)

N8N_CHAT_URL = (
    "https://hseena.app.n8n.cloud/webhook/"
    "0d66c7a8-eb4b-4719-a97a-f421db7d47bc/chat"
)

st.link_button(
    "✨ CHAT WITH OUR AI ASSISTANT",
    N8N_CHAT_URL,
    use_container_width=True
)

st.caption(
    "Powered by SH Creative Studio AI"
)

st.markdown('<div class="gold-rule"></div>',
            unsafe_allow_html=True)
