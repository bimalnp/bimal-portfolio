"""Shared styling and helpers for all pages."""
from pathlib import Path

import streamlit as st

import cv_data as cv

ASSETS = Path(__file__).parent / "assets"

CSS = """
<style>
  .block-container {padding-top: 2.5rem; max-width: 1150px;}
  .hero h1 {margin-bottom: 0.2rem; font-size: 2.6rem; color: #1F3A93;}
  .hero .sub {font-size: 1.1rem; color: #44506a; margin-bottom: 0.4rem;}
  .hero .meta {color: #6b7690; font-size: 0.95rem;}
  .card {border: 1px solid #e3e8f2; border-radius: 12px; padding: 1.1rem 1.3rem;
         margin-bottom: 1rem; background: #fff;}
  .card h4 {margin: 0 0 0.15rem 0; color: #1B1F2A;}
  .card .role {font-weight: 600; color: #1F3A93;}
  .card .period {float: right; color: #6b7690; font-size: 0.9rem;}
  .chip {display: inline-block; padding: 0.15rem 0.6rem; margin: 0.15rem 0.2rem 0.15rem 0;
         border-radius: 999px; background: #EEF2FB; color: #1F3A93; font-size: 0.82rem;}
  .chip.dark {background: #1F3A93; color: #fff;}
  .stat {text-align: center; border-radius: 12px; background: #F2F5FB; padding: 0.9rem 0.5rem;}
  .stat .num {font-size: 1.9rem; font-weight: 700; color: #1F3A93; line-height: 1.1;}
  .stat .lbl {font-size: 0.85rem; color: #44506a;}
  .pub {margin-bottom: 0.9rem;}
  .pub .ttl {font-weight: 600;}
  .muted {color: #6b7690;}
  .choice {border-radius: 16px; padding: 1.6rem 1.6rem 1.2rem; min-height: 230px; color: #fff;}
  .choice.pro {background: linear-gradient(135deg, #1F3A93, #3557c4);}
  .choice.soc {background: linear-gradient(135deg, #E8590C, #F59F00);}
  .choice h3 {color: #fff; margin: 0.3rem 0 0.4rem;}
  .choice p {color: rgba(255,255,255,0.92); margin: 0;}
  .choice .big {font-size: 2.4rem;}
  .social-hero h1 {font-size: 2.6rem; color: #E8590C; margin-bottom: 0.2rem;}
  .greet {text-align: center; border-radius: 12px; background: #FFF4E6; padding: 0.9rem 0.5rem;}
  .greet .word {font-size: 1.5rem; font-weight: 700; color: #E8590C;}
  .greet .lbl {font-size: 0.8rem; color: #6b5a44;}
  .step {border-left: 3px solid #F59F00; padding: 0.1rem 0 0.8rem 1rem; margin-left: 0.6rem;}
  .step b {color: #1B1F2A;}
</style>
"""


def apply_style():
    st.markdown(CSS, unsafe_allow_html=True)


def chips(items, dark=False):
    cls = "chip dark" if dark else "chip"
    return "".join(f'<span class="{cls}">{i}</span>' for i in items)


def download_button(label, filename, key):
    path = ASSETS / filename
    if path.exists():
        st.download_button(label, path.read_bytes(), file_name=filename,
                           mime="application/pdf", width="stretch", key=key)


def sidebar():
    p = cv.PROFILE
    with st.sidebar:
        st.markdown(f"## {p['name']}")
        st.caption("Commissioning · Thermal Engineering · Liquid Cooling")
        st.markdown(
            f"📍 {p['location']}  \n"
            f"🗣️ {p['languages_short']}"
        )
        st.divider()
        for label, emoji, url in cv.SOCIAL_LINKS:
            if url:
                st.markdown(f"{emoji} [{label}]({url})")
        st.divider()
        st.markdown("**Download CV**")
        download_button("📄 English CV (PDF)", "Bimal_Subedi_CV_EN.pdf", "dl_en_side")
        download_button("📄 한국어 이력서 (PDF)", "Bimal_Subedi_CV_KR.pdf", "dl_kr_side")
