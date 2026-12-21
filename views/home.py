"""Landing page: visitors choose a profile."""
import streamlit as st

import cv_data as cv
from common import footer, stat_row

p = cv.PROFILE
st.markdown(
    f"""
    <div style="text-align:center; margin: 1.2rem 0 0.6rem;">
      <div class="avatar" style="margin: 0 auto 0.8rem;">BS</div>
      <div class="eyebrow">Welcome</div>
      <div class="hero-name">{p['name']}</div>
      <div class="hero-title">{p['short_headline']}</div>
      <div class="hero-meta">{p['title']} · {p['location']}</div>
    </div>
    """,
    unsafe_allow_html=True,
)
st.write("")

left, right = st.columns(2, gap="large")
with left:
    st.markdown(
        """<div class="choice pro"><span class="tag">Career</span>
        <h3>Professional profile</h3>
        <p>Experience in AI data-center liquid cooling and commissioning, expertise, education,
        peer-reviewed papers with links, and downloadable CVs in English and Korean.</p></div>""",
        unsafe_allow_html=True,
    )
    st.write("")
    if st.button("View professional profile", icon=":material/arrow_forward:", type="primary",
                 width="stretch", key="go_pro"):
        st.switch_page("views/professional.py")
with right:
    st.markdown(
        """<div class="choice soc"><span class="tag">Community</span>
        <h3>Social responsibility</h3>
        <p>20+ years of service: NRNA leadership across Asia Pacific, Nepali student organizations in Korea,
        2015 earthquake relief, and the Nepal Red Cross.</p></div>""",
        unsafe_allow_html=True,
    )
    st.write("")
    if st.button("View social responsibility", icon=":material/arrow_forward:", width="stretch", key="go_soc"):
        st.switch_page("views/social.py")

st.write("")
st.write("")
stat_row(cv.HIGHLIGHTS)
footer()
