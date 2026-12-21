"""Social responsibility profile page."""
import altair as alt
import pandas as pd
import streamlit as st

import cv_data as cv
from common import chips, footer, stat_row

p = cv.PROFILE
ICONS = {"Social Services": "🤝", "Civil Rights & Social Action": "⚖️",
         "Disaster & Humanitarian Relief": "⛑️", "Knowledge Sharing": "📖"}

st.markdown(
    f"""<div class="eyebrow" style="color:#C2410C;">Social responsibility</div>
    <div class="soc-name">Giving back to the community</div>
    <div class="hero-meta">{p['name']} · community leadership, humanitarian relief and the Nepali diaspora in Korea</div>""",
    unsafe_allow_html=True,
)
st.write("")
st.write(cv.SOCIAL_INTRO)

stat_row(cv.SOCIAL_IMPACT, warm=True)
st.write("")
st.markdown(chips(cv.ORGS, "warm"), unsafe_allow_html=True)

# ---- Timeline ----
st.subheader("Service timeline")
df = pd.DataFrame([{"Role": f"{r.get('short', r['title'].split(',')[0])} · {r['org'].split('(')[-1].rstrip(')') if '(' in r['org'] else r['org']}",
                    "Start": r["start"], "End": r["end"], "Category": r["category"],
                    "Period": r["period"]} for r in cv.SOCIAL_ROLES])
order = list(df.sort_values("Start", ascending=False)["Role"])
chart = (
    alt.Chart(df).mark_bar(cornerRadius=4, height=16)
    .encode(
        x=alt.X("Start:Q", title=None, scale=alt.Scale(domain=[2002.5, 2027]),
                axis=alt.Axis(format="d", tickMinStep=1)),
        x2="End:Q",
        y=alt.Y("Role:N", sort=order, title=None, axis=alt.Axis(labelLimit=360)),
        color=alt.Color("Category:N", scale=alt.Scale(range=["#C2410C", "#F59E0B", "#1F6FEB", "#9A3412"]),
                        legend=alt.Legend(orient="top", title=None, labelLimit=260)),
        tooltip=["Role", "Period", "Category"],
    ).properties(height=330)
)
st.altair_chart(chart, width="stretch")

# ---- Roles ----
st.subheader("Roles")
cats = sorted({r["category"] for r in cv.SOCIAL_ROLES})
pick = st.segmented_control("Filter by area", ["All"] + cats, default="All", label_visibility="collapsed")
for r in cv.SOCIAL_ROLES:
    if pick not in (None, "All") and r["category"] != pick:
        continue
    desc = f"<div>{r['description']}</div>" if r.get("description") else ""
    bullets = "".join(f"<li>{b}</li>" for b in r.get("bullets", []))
    bullets = f'<ul style="margin:0.3rem 0 0;">{bullets}</ul>' if bullets else ""
    link = f'<div style="margin-top:0.3rem;"><a href="{r["link"]}" target="_blank">View →</a></div>' if r.get("link") else ""
    st.markdown(
        f"""
        <div class="card step-card">
          <span class="date">{r['period']}</span>
          <h4>{r['title']}</h4>
          <div class="sub" style="color:#C2410C;">{r['org']}</div>
          <div style="margin:0.4rem 0;">{chips([r['category']], 'warm')}</div>
          {desc}{bullets}{link}
        </div>
        """,
        unsafe_allow_html=True,
    )

st.write("")
a, b, _ = st.columns([1, 1, 2])
a.link_button("Connect on LinkedIn", p["linkedin"], icon=":material/work:", width="stretch")
if b.button("Professional profile", icon=":material/arrow_forward:", width="stretch"):
    st.switch_page("views/professional.py")
footer()
