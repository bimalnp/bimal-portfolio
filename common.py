"""Shared styling, helpers and sidebar for all pages."""
import re
from html import escape
from pathlib import Path

import streamlit as st

import cv_data as cv

ASSETS = Path(__file__).parent / "assets"
NAVY = "#14284B"
ACCENT = "#1F6FEB"

CSS = """
<style>
  .block-container {padding-top: 3.6rem; padding-bottom: 3rem; max-width: 1180px;}
  h1, h2, h3, h4 {letter-spacing: -0.01em;}
  /* hero */
  .hero-name {font-size: 2.7rem !important; font-weight: 800; color: #14284B; line-height: 1.1; margin: 0;}
  .hero-title {font-size: 1.15rem !important; font-weight: 600; color: #1F6FEB; margin: 0.35rem 0 0.2rem;}
  .hero-meta {color: #5B6478; font-size: 0.95rem;}
  .eyebrow {text-transform: uppercase; letter-spacing: 0.12em; font-size: 0.74rem;
            font-weight: 700; color: #1F6FEB; margin-bottom: 0.3rem;}
  .avatar {width: 72px; height: 72px; border-radius: 50%; display: flex; align-items: center;
           justify-content: center; font-weight: 800; font-size: 1.6rem; color: #fff;
           background: linear-gradient(135deg, #14284B, #1F6FEB); margin-bottom: 0.6rem;}
  /* cards */
  .card {border: 1px solid #E4E8F0; border-radius: 14px; padding: 1.1rem 1.3rem;
         margin-bottom: 0.9rem; background: #fff; box-shadow: 0 1px 2px rgba(16,24,40,0.04);}
  .card h4 {margin: 0; font-size: 1.08rem; color: #14284B;}
  .card .sub {font-weight: 600; color: #1F6FEB; font-size: 0.95rem;}
  .card .date {float: right; color: #5B6478; font-size: 0.85rem; font-weight: 500;}
  .card ul {margin: 0.45rem 0 0; padding-left: 1.1rem;}
  .card li {margin-bottom: 0.25rem; color: #2A3142; font-size: 0.95rem;}
  .chip {display: inline-block; padding: 0.12rem 0.6rem; margin: 0.12rem 0.25rem 0.12rem 0;
         border-radius: 999px; background: #EEF3FD; color: #1F4FB0; font-size: 0.8rem; font-weight: 500;}
  .chip.dark {background: #14284B; color: #fff;}
  .chip.warm {background: #FFF1E6; color: #B5470B;}
  .stat {border: 1px solid #E4E8F0; border-radius: 14px; padding: 0.95rem 1rem; background: #fff;}
  .stat .num {font-size: 1.75rem; font-weight: 800; color: #14284B; line-height: 1.1;}
  .stat .lbl {font-size: 0.82rem; color: #5B6478; margin-top: 0.15rem;}
  .stat.warm .num {color: #C2410C;}
  .muted {color: #5B6478;}
  .pub-title {font-weight: 600; color: #14284B; font-size: 1rem;}
  mark {background: #FFF3BF; padding: 0 0.1rem; border-radius: 3px;}
  /* landing */
  .choice {border-radius: 18px; padding: 1.7rem 1.7rem 1.4rem; min-height: 235px; color: #fff;}
  .choice.pro {background: linear-gradient(135deg, #14284B 0%, #1F6FEB 100%);}
  .choice.soc {background: linear-gradient(135deg, #9A3412 0%, #F59E0B 100%);}
  .choice h3 {color: #fff; margin: 0.4rem 0 0.5rem; font-weight: 700;}
  .choice p {color: rgba(255,255,255,0.9); margin: 0; font-size: 0.97rem;}
  .choice .tag {display: inline-block; font-size: 0.72rem; font-weight: 700; letter-spacing: 0.1em;
                text-transform: uppercase; background: rgba(255,255,255,0.18); padding: 0.2rem 0.6rem;
                border-radius: 999px;}
  .soc-name {font-size: 2.5rem !important; font-weight: 800; color: #9A3412; margin: 0;}
  .step-card {border-left: 4px solid #F59E0B;}
  footer {visibility: hidden;}
</style>
"""


def apply_style():
    st.markdown(CSS, unsafe_allow_html=True)


def chips(items, kind=""):
    return "".join(f'<span class="chip {kind}">{escape(str(i))}</span>' for i in items)


def highlight(text, query):
    """Escape text and wrap query matches in <mark>."""
    safe = escape(text)
    if not query:
        return safe
    return re.sub(f"({re.escape(escape(query))})", r"<mark>\1</mark>", safe, flags=re.IGNORECASE)


def stat_row(items, warm=False):
    cols = st.columns(len(items))
    for col, (num, lbl) in zip(cols, items):
        col.markdown(f'<div class="stat {"warm" if warm else ""}"><div class="num">{num}</div>'
                     f'<div class="lbl">{lbl}</div></div>', unsafe_allow_html=True)


def download_button(label, filename, key, primary=False):
    path = ASSETS / filename
    if path.exists():
        st.download_button(label, path.read_bytes(), file_name=filename, mime="application/pdf",
                           width="stretch", key=key, icon=":material/download:",
                           type="primary" if primary else "secondary")


def footer():
    st.write("")
    st.divider()
    p = cv.PROFILE
    st.caption(f"© 2026 {p['name']} · {p['location']} · "
               f"[LinkedIn]({p['linkedin']}) · [GitHub]({p['github']}) · [Email](mailto:{p['email']})")


def sidebar():
    p = cv.PROFILE
    with st.sidebar:
        st.markdown('<div class="avatar">BS</div>', unsafe_allow_html=True)
        st.markdown(f"### {p['name']}")
        st.caption(p["short_headline"])
        st.markdown(f":material/location_on: {p['location']}  \n"
                    f":material/badge: {p['residency']}  \n"
                    f":material/translate: {p['languages_short']}")
        st.divider()
        st.markdown("**Contact**")
        st.code(p["email"], language=None)
        c1, c2 = st.columns(2)
        c1.link_button("LinkedIn", p["linkedin"], icon=":material/work:", width="stretch")
        c2.link_button("GitHub", p["github"], icon=":material/code:", width="stretch")
        st.divider()
        st.markdown("**Download CV**")
        download_button("English (PDF)", "Bimal_Subedi_CV_EN.pdf", "dl_en_side", primary=True)
        download_button("한국어 (PDF)", "Bimal_Subedi_CV_KR.pdf", "dl_kr_side")
