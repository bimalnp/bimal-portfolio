"""Bimal Subedi — interactive CV / portfolio.

Run locally:  streamlit run streamlit_app.py
All content is in cv_data.py.
"""
from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st

import cv_data as cv

ASSETS = Path(__file__).parent / "assets"

st.set_page_config(
    page_title=f"{cv.PROFILE['name']} | Thermal & Liquid-Cooling Engineer",
    page_icon="❄️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
      .block-container {padding-top: 2rem; max-width: 1150px;}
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
    </style>
    """,
    unsafe_allow_html=True,
)


def chips(items, dark=False):
    cls = "chip dark" if dark else "chip"
    return "".join(f'<span class="{cls}">{i}</span>' for i in items)


def download_button(label, filename, key):
    path = ASSETS / filename
    if path.exists():
        st.download_button(label, path.read_bytes(), file_name=filename,
                           mime="application/pdf", width="stretch", key=key)


# ---------------- Sidebar ----------------
p = cv.PROFILE
with st.sidebar:
    st.markdown(f"## {p['name']}")
    st.caption("Commissioning · Thermal Engineering · Liquid Cooling")
    st.markdown(
        f"📍 {p['location']}  \n"
        f"🪪 {p['residency']}  \n"
        f"🗣️ {p['languages_short']}"
    )
    st.divider()
    st.markdown(
        f"✉️ [{p['email']}](mailto:{p['email']})  \n"
        f"💼 [LinkedIn]({p['linkedin']})  \n"
        f"🐙 [GitHub]({p['github']})"
    )
    st.divider()
    st.markdown("**Download CV**")
    download_button("📄 English CV (PDF)", "Bimal_Subedi_CV_EN.pdf", "dl_en_side")
    download_button("📄 한국어 이력서 (PDF)", "Bimal_Subedi_CV_KR.pdf", "dl_kr_side")

# ---------------- Hero ----------------
st.markdown(
    f"""
    <div class="hero">
      <h1>{p['name']}</h1>
      <div class="sub">{p['headline']}</div>
      <div class="meta">{p['location']} · {p['residency']}</div>
    </div>
    """,
    unsafe_allow_html=True,
)
st.write("")

cols = st.columns(len(cv.HIGHLIGHTS))
for col, (num, lbl) in zip(cols, cv.HIGHLIGHTS):
    col.markdown(f'<div class="stat"><div class="num">{num}</div><div class="lbl">{lbl}</div></div>',
                 unsafe_allow_html=True)
st.write("")

tab_about, tab_exp, tab_skills, tab_edu, tab_pubs, tab_contact = st.tabs(
    ["👋 About", "💼 Experience", "🛠️ Expertise", "🎓 Education", "📚 Publications & Patents", "✉️ Contact"]
)

# ---------------- About ----------------
with tab_about:
    left, right = st.columns([3, 2], gap="large")
    with left:
        st.subheader("Professional profile")
        for para in cv.SUMMARY:
            st.write(para)
    with right:
        st.subheader("Focus areas")
        st.markdown(chips(["AI / HPC Cooling", "Direct-to-Chip", "Cold Plates", "CDU / PHE",
                           "Data Center Commissioning", "Vapor Chambers", "Heat Pipes",
                           "HVAC", "Project Management"], dark=True), unsafe_allow_html=True)
        st.write("")
        st.subheader("Career at a glance")
        for job in cv.EXPERIENCE:
            st.markdown(f"**{job['company']}** · {job['role']}  \n<span class='muted'>{job['period']}</span>",
                        unsafe_allow_html=True)

# ---------------- Experience ----------------
with tab_exp:
    rows = []
    now = 2027.0
    for job in cv.EXPERIENCE:
        rows.append({"Name": job["company"], "Type": "Work", "Start": job["start"],
                     "End": job["end"] or now, "Label": job["role"]})
    for ed in cv.EDUCATION:
        rows.append({"Name": ed["school"] + " — " + ed["degree"].split(",")[0], "Type": "Education",
                     "Start": ed["start"], "End": ed["end"], "Label": ed["degree"]})
    df = pd.DataFrame(rows)
    order = list(df.sort_values("Start", ascending=False)["Name"])
    chart = (
        alt.Chart(df)
        .mark_bar(cornerRadius=4, height=18)
        .encode(
            x=alt.X("Start:Q", title=None, scale=alt.Scale(domain=[2009, now]),
                    axis=alt.Axis(format="d", tickMinStep=1)),
            x2="End:Q",
            y=alt.Y("Name:N", sort=order, title=None, axis=alt.Axis(labelLimit=320)),
            color=alt.Color("Type:N", scale=alt.Scale(domain=["Work", "Education"],
                                                      range=["#1F3A93", "#8FA6E0"]),
                            legend=alt.Legend(orient="top", title=None)),
            tooltip=["Name", "Label"],
        )
        .properties(height=260)
    )
    st.subheader("Timeline")
    st.altair_chart(chart, width="stretch")

    st.subheader("Roles")
    for job in cv.EXPERIENCE:
        bullets = "".join(f"<li>{b}</li>" for b in job["bullets"])
        st.markdown(
            f"""
            <div class="card">
              <span class="period">{job['period']} · {job['location']}</span>
              <h4>{job['company']}</h4>
              <div class="role">{job['role']}</div>
              <div style="margin:0.4rem 0;">{chips(job['tags'])}</div>
              <ul style="margin-bottom:0;">{bullets}</ul>
            </div>
            """,
            unsafe_allow_html=True,
        )

# ---------------- Expertise ----------------
with tab_skills:
    areas = list(cv.EXPERTISE.keys())
    pick = st.multiselect("Filter by area", areas, default=areas)
    c1, c2 = st.columns(2, gap="large")
    for i, area in enumerate(pick):
        with (c1 if i % 2 == 0 else c2):
            st.markdown(f"<div class='card'><h4>{area}</h4>{chips(cv.EXPERTISE[area])}</div>",
                        unsafe_allow_html=True)
    st.subheader("Tools")
    st.markdown(chips(cv.TOOLS, dark=True), unsafe_allow_html=True)
    st.subheader("Languages")
    lc = st.columns(len(cv.LANGUAGES))
    for col, (lang, lvl) in zip(lc, cv.LANGUAGES):
        col.markdown(f'<div class="stat"><div class="num" style="font-size:1.2rem">{lang}</div>'
                     f'<div class="lbl">{lvl}</div></div>', unsafe_allow_html=True)

# ---------------- Education ----------------
with tab_edu:
    for ed in cv.EDUCATION:
        bullets = "".join(f"<li>{b}</li>" for b in ed["bullets"])
        detail = f"<div class='muted'>{ed['detail']}</div>" if ed["detail"] else ""
        st.markdown(
            f"""
            <div class="card">
              <span class="period">{ed['period']}</span>
              <h4>{ed['degree']}</h4>
              <div class="role">{ed['school']}, South Korea</div>
              {detail}
              {'<ul style="margin-bottom:0;">' + bullets + '</ul>' if bullets else ''}
            </div>
            """,
            unsafe_allow_html=True,
        )

# ---------------- Publications ----------------
with tab_pubs:
    st.subheader("Journal papers")
    for pub in cv.PUBLICATIONS:
        st.markdown(
            f"""<div class="pub"><span class="chip dark">{pub['index']}</span>
            <span class="ttl">{pub['title']}</span><br>
            <span class="muted">{pub['authors']} ({pub['year']}). <i>{pub['venue']}</i>.</span></div>""",
            unsafe_allow_html=True,
        )
    st.subheader("Patents")
    for pat in cv.PATENTS:
        st.markdown(f"**{pat['title']}** — {pat['number']}  \n<span class='muted'>{pat['authors']}</span>",
                    unsafe_allow_html=True)

# ---------------- Contact ----------------
with tab_contact:
    st.subheader("Get in touch")
    st.write("Open to opportunities in AI/data-center liquid cooling, commissioning, and thermal engineering.")
    a, b, c = st.columns(3)
    a.link_button("✉️ Email", f"mailto:{p['email']}", width="stretch")
    b.link_button("💼 LinkedIn", p["linkedin"], width="stretch")
    c.link_button("🐙 GitHub", p["github"], width="stretch")
    st.write("")
    d1, d2 = st.columns(2)
    with d1:
        download_button("📄 Download English CV (PDF)", "Bimal_Subedi_CV_EN.pdf", "dl_en_main")
    with d2:
        download_button("📄 한국어 이력서 다운로드 (PDF)", "Bimal_Subedi_CV_KR.pdf", "dl_kr_main")

st.divider()
st.caption(f"© 2026 {p['name']} · Built with Streamlit")
