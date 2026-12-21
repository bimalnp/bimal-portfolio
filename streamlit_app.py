"""Bimal Subedi — personal site with a Professional and a Social Responsibility profile.

Run locally:  streamlit run streamlit_app.py
All text lives in cv_data.py.
"""
import streamlit as st

from common import apply_style, sidebar

st.set_page_config(
    page_title="Bimal Subedi",
    page_icon=":material/ac_unit:",
    layout="wide",
    initial_sidebar_state="collapsed",
)

home = st.Page("views/home.py", title="Home", icon=":material/home:", default=True)
professional = st.Page("views/professional.py", title="Professional", icon=":material/work:", url_path="professional")
social = st.Page("views/social.py", title="Social Responsibility", icon=":material/volunteer_activism:", url_path="social")

nav = st.navigation([home, professional, social], position="top")
apply_style()
sidebar()
nav.run()
