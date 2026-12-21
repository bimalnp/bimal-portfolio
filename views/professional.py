"""Professional profile page."""
import altair as alt
import pandas as pd
import streamlit as st

import cv_data as cv
from common import chips, download_button, footer, highlight, stat_row

p = cv.PROFILE
current = cv.EXPERIENCE[0]

# ---------------- Hero ----------------
left, right = st.columns([1.65, 1], gap="large")
with left:
    st.markdown('<div class="eyebrow">Professional profile</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="hero-name">{p["name"]}</div>'
                f'<div class="hero-title">{p["headline"]}</div>'
                f'<div class="hero-meta">{p["location"]} · {p["residency"]}</div>',
                unsafe_allow_html=True)
    st.write("")
    st.write(cv.SUMMARY[0] + " " + cv.SUMMARY[2])
    b1, b2, b3 = st.columns(3)
    with b1:
        download_button("Download CV", "Bimal_Subedi_CV_EN.pdf", "dl_en_hero", primary=True)
    b2.link_button("LinkedIn", p["linkedin"], icon=":material/work:", width="stretch")
    b3.link_button("Email me", f"mailto:{p['email']}", icon=":material/mail:", width="stretch")
with right:
    with st.container(border=True):
        st.markdown("**At a glance**")
        st.markdown(
            f":material/work: **Now:** {current['role']}, {current['company']}  \n"
            f":material/school: **Education:** Ph.D., Korea Aerospace University  \n"
            f":material/location_on: **Based in:** {p['location']}  \n"
            f":material/badge: **Status:** {p['residency']}  \n"
            f":material/translate: **Languages:** {p['languages_short']}"
        )
        st.markdown(chips(["Liquid Cooling", "CDU", "Cold Plates", "Commissioning", "Heat Pipes", "HVAC"]),
                    unsafe_allow_html=True)

st.write("")
stat_row(cv.HIGHLIGHTS)
st.write("")

# ---------------- Smart search ----------------
query = st.text_input("Search my profile", placeholder="Try: CDU, vapor chamber, commissioning, Samsung, PUE …",
                      icon=":material/search:", label_visibility="collapsed").strip()
if query:
    q = query.lower()
    hits = []
    for job in cv.EXPERIENCE:
        for b in job["bullets"] + job["tags"]:
            if q in b.lower():
                hits.append((f"{job['role']} · {job['company']}", b))
    for area, skills in cv.EXPERTISE.items():
        for s in skills:
            if q in s.lower() or q in area.lower():
                hits.append((f"Expertise · {area}", s))
    for ed in cv.EDUCATION:
        for b in [ed["degree"], ed["detail"]] + ed["bullets"]:
            if b and q in b.lower():
                hits.append((f"Education · {ed['school']}", b))
    for pub in cv.PUBLICATIONS:
        if q in (pub["title"] + pub["venue"]).lower():
            hits.append((f"Publication · {pub['year']}", pub["title"]))
    for r in cv.SOCIAL_ROLES:
        for b in [r["title"], r.get("description", "")] + r.get("bullets", []):
            if b and q in b.lower():
                hits.append((f"Social responsibility · {r['org']}", b))
    seen, unique = set(), []
    for h in hits:
        if h not in seen:
            seen.add(h)
            unique.append(h)
    with st.container(border=True):
        if unique:
            st.markdown(f"**{len(unique)} match{'es' if len(unique) != 1 else ''} for “{query}”**")
            for where, text in unique[:25]:
                st.markdown(f"<div style='margin:0.35rem 0;'><span class='chip'>{where}</span><br>"
                            f"{highlight(text, query)}</div>", unsafe_allow_html=True)
        else:
            st.markdown(f"No matches for “{query}”. Try a broader term such as *cooling* or *thermal*.")
    st.write("")

# ---------------- Tabs ----------------
t_over, t_exp, t_skill, t_edu, t_pub, t_contact = st.tabs([
    ":material/person: Overview", ":material/work_history: Experience", ":material/construction: Expertise",
    ":material/school: Education", ":material/menu_book: Publications", ":material/mail: Contact",
])

with t_over:
    c1, c2 = st.columns([1.4, 1], gap="large")
    with c1:
        st.subheader("Why work with me")
        for title, text in cv.STRENGTHS:
            st.markdown(f'<div class="card"><h4>{title}</h4><div class="muted" style="margin-top:0.3rem;">'
                        f'{text}</div></div>', unsafe_allow_html=True)
    with c2:
        st.subheader("Career path")
        for job in cv.EXPERIENCE:
            st.markdown(f"**{job['company']}**  \n{job['role']}  \n"
                        f"<span class='muted' style='font-size:0.88rem;'>{job['period']}</span>",
                        unsafe_allow_html=True)
        st.write("")
        st.markdown("**Profile**")
        st.write(cv.SUMMARY[1])

with t_exp:
    rows = [{"Name": j["company"], "Type": "Work", "Start": j["start"], "End": j["end"] or 2027.0,
             "Detail": f"{j['role']} ({j['period']})"} for j in cv.EXPERIENCE]
    rows += [{"Name": f"{e['school']} · {e['degree'].split(',')[0]}", "Type": "Education",
              "Start": e["start"], "End": e["end"], "Detail": f"{e['degree']} ({e['period']})"}
             for e in cv.EDUCATION]
    df = pd.DataFrame(rows)
    chart = (
        alt.Chart(df).mark_bar(cornerRadius=5, height=16)
        .encode(
            x=alt.X("Start:Q", title=None, scale=alt.Scale(domain=[2009, 2027]),
                    axis=alt.Axis(format="d", tickMinStep=1, grid=True)),
            x2="End:Q",
            y=alt.Y("Name:N", sort=list(df.sort_values("Start", ascending=False)["Name"]), title=None,
                    axis=alt.Axis(labelLimit=320)),
            color=alt.Color("Type:N", scale=alt.Scale(domain=["Work", "Education"], range=["#14284B", "#8FB3F5"]),
                            legend=alt.Legend(orient="top", title=None)),
            tooltip=["Name", "Detail"],
        ).properties(height=250)
    )
    st.altair_chart(chart, width="stretch")

    all_tags = sorted({t for j in cv.EXPERIENCE for t in j["tags"]})
    sel = st.pills("Filter roles by area", all_tags, selection_mode="multi")
    for i, job in enumerate(cv.EXPERIENCE):
        if sel and not set(sel) & set(job["tags"]):
            continue
        with st.expander(f"**{job['role']}** · {job['company']}  ·  {job['period']}", expanded=(i == 0)):
            st.markdown(chips(job["tags"]), unsafe_allow_html=True)
            st.markdown("\n".join(f"- {b}" for b in job["bullets"]))

with t_skill:
    c1, c2 = st.columns(2, gap="large")
    for i, (area, skills) in enumerate(cv.EXPERTISE.items()):
        with (c1 if i % 2 == 0 else c2):
            st.markdown(f'<div class="card"><h4>{area}</h4><div style="margin-top:0.5rem;">{chips(skills)}</div></div>',
                        unsafe_allow_html=True)
    st.markdown("**Tools**")
    st.markdown(chips(cv.TOOLS, "dark"), unsafe_allow_html=True)
    st.write("")
    st.markdown("**Languages**")
    stat_row([(lang, lvl) for lang, lvl in cv.LANGUAGES])

with t_edu:
    for ed in cv.EDUCATION:
        bullets = "".join(f"<li>{b}</li>" for b in ed["bullets"])
        detail = f"<div class='muted'>{ed['detail']}</div>" if ed["detail"] else ""
        st.markdown(f"""<div class="card"><span class="date">{ed['period']}</span><h4>{ed['degree']}</h4>
            <div class="sub">{ed['school']}, South Korea</div>{detail}
            {'<ul>' + bullets + '</ul>' if bullets else ''}</div>""", unsafe_allow_html=True)

with t_pub:
    st.subheader("Peer-reviewed journal papers")
    for pub in cv.PUBLICATIONS:
        with st.container(border=True):
            st.markdown(f"<span class='chip dark'>{pub['index']}</span> <span class='chip'>{pub['year']}</span>"
                        f"<div class='pub-title' style='margin-top:0.35rem;'>{pub['title']}</div>"
                        f"<div class='muted' style='font-size:0.9rem;'>{pub['authors']} · <i>{pub['venue']}</i></div>",
                        unsafe_allow_html=True)
            a, b, _ = st.columns([1, 1, 3])
            if pub.get("doi"):
                a.link_button("Read paper", f"https://doi.org/{pub['doi']}", icon=":material/open_in_new:",
                              width="stretch")
            with b.popover("Cite", icon=":material/format_quote:", width="stretch"):
                st.code(f"{pub['authors']} ({pub['year']}). {pub['title']}. {pub['venue']}."
                        + (f" https://doi.org/{pub['doi']}" if pub.get("doi") else ""), language=None, wrap_lines=True)
    st.subheader("Patents")
    for pat in cv.PATENTS:
        with st.container(border=True):
            st.markdown(f"<div class='pub-title'>{pat['title']}</div>"
                        f"<div class='muted' style='font-size:0.9rem;'>{pat['authors']} · {pat['number']}</div>",
                        unsafe_allow_html=True)
            a, _ = st.columns([1, 4])
            a.link_button("View patent", pat["link"], icon=":material/open_in_new:", width="stretch")

with t_contact:
    c1, c2 = st.columns([1.2, 1], gap="large")
    with c1:
        st.subheader("Let's talk")
        st.write("I'm happy to connect about AI and data-center liquid cooling, commissioning, and thermal "
                 "engineering roles or collaborations.")
        st.markdown("**Email** (click the icon to copy)")
        st.code(p["email"], language=None)
        a, b = st.columns(2)
        a.link_button("Send email", f"mailto:{p['email']}", icon=":material/mail:", width="stretch", type="primary")
        b.link_button("Message on LinkedIn", p["linkedin"], icon=":material/work:", width="stretch")
    with c2:
        st.subheader("Download CV")
        download_button("English CV (PDF)", "Bimal_Subedi_CV_EN.pdf", "dl_en_main", primary=True)
        download_button("한국어 이력서 (PDF)", "Bimal_Subedi_CV_KR.pdf", "dl_kr_main")

footer()
