"""Social responsibility profile page."""
import streamlit as st

import cv_data as cv
from common import chips

p = cv.PROFILE
ICONS = {"Community": "🤝", "Volunteering": "🙌", "Mentoring & Education": "🎓",
         "Knowledge Sharing": "📖", "Leadership": "🧭"}

st.markdown(
    f"""
    <div class="social-hero">
      <h1>Social Responsibility</h1>
      <div class="muted" style="font-size:1.05rem;">{p['name']} · community, volunteering and knowledge sharing</div>
    </div>
    """,
    unsafe_allow_html=True,
)
st.write("")
st.write(cv.SOCIAL_INTRO)

roles = cv.SOCIAL_ROLES
cats = sorted({r["category"] for r in roles})
if cv.CAUSES:
    st.markdown(chips(cv.CAUSES, dark=True), unsafe_allow_html=True)

st.write("")
if len(cats) > 1:
    pick = st.segmented_control("Filter", ["All"] + cats, default="All")
else:
    pick = "All"

st.subheader("Contributions")
for r in roles:
    if pick not in (None, "All") and r["category"] != pick:
        continue
    link = f'<br><a href="{r["link"]}" target="_blank">View →</a>' if r.get("link") else ""
    st.markdown(
        f"""
        <div class="card" style="border-left:4px solid #F59F00;">
          <span class="period">{r['period']}</span>
          <h4>{ICONS.get(r['category'], '⭐')} {r['title']}</h4>
          <div class="role" style="color:#E8590C;">{r['org']}</div>
          <div style="margin:0.4rem 0;">{chips([r['category']])}</div>
          <div>{r['description']}{link}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.write("")
st.subheader("Connect")
cols = st.columns(len(cv.SOCIAL_LINKS))
for col, (label, emoji, url) in zip(cols, cv.SOCIAL_LINKS):
    col.link_button(f"{emoji}  {label}", url, width="stretch")

st.write("")
st.page_link("views/professional.py", label="See my professional profile →", icon="💼")
st.divider()
st.caption(f"© 2026 {p['name']} · Built with Streamlit")
