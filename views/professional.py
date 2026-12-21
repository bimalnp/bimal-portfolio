"""Professional profile page."""
import altair as alt
import pandas as pd
import streamlit as st

import cv_data as cv
from common import chips, download_button

p = cv.PROFILE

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
