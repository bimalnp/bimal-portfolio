"""Landing page: visitors choose a profile."""
import streamlit as st

import cv_data as cv

p = cv.PROFILE
st.markdown(
    f"""
    <div class="hero" style="text-align:center; margin-top:1rem;">
      <h1>{p['name']}</h1>
      <div class="sub">Thermal engineer · AI data-center liquid cooling · Seoul</div>
      <div class="meta">Choose how you'd like to get to know me</div>
    </div>
    """,
    unsafe_allow_html=True,
)
st.write("")
st.write("")

left, right = st.columns(2, gap="large")
with left:
    st.markdown(
        """<div class="choice pro"><div class="big">💼</div>
        <h3>Professional profile</h3>
        <p>Experience, expertise, education, publications and patents, with downloadable CVs in English and Korean.</p>
        </div>""",
        unsafe_allow_html=True,
    )
    st.page_link("views/professional.py", label="Open professional profile →", icon="💼")
with right:
    st.markdown(
        """<div class="choice soc"><div class="big">🤝</div>
        <h3>Social responsibility</h3>
        <p>20+ years of community service: NRNA leadership across Asia Pacific, Nepali student organizations in Korea, earthquake relief, and the Nepal Red Cross.</p>
        </div>""",
        unsafe_allow_html=True,
    )
    st.page_link("views/social.py", label="Open social responsibility profile →", icon="🤝")

st.write("")
st.divider()
st.caption(f"© 2026 {p['name']} · Built with Streamlit")
