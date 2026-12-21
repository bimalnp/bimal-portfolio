"""Social responsibility profile page."""
import altair as alt
import pandas as pd
import streamlit as st

import cv_data as cv
from common import chips

p = cv.PROFILE
ICONS = {"Social Services": "🤝", "Civil Rights & Social Action": "⚖️",
         "Disaster & Humanitarian Relief": "⛑️", "Knowledge Sharing": "📖"}

st.markdown(
    f"""
    <div class="social-hero">
      <h1>Social Responsibility</h1>
      <div class="muted" style="font-size:1.05rem;">{p['name']} · community leadership, humanitarian relief and the Nepali diaspora in Korea</div>
    </div>
    """,
    unsafe_allow_html=True,
)
st.write("")
st.write(cv.SOCIAL_INTRO)

cols = st.columns(len(cv.SOCIAL_IMPACT))
for col, (num, lbl) in zip(cols, cv.SOCIAL_IMPACT):
    col.markdown(f'<div class="greet"><div class="word">{num}</div><div class="lbl">{lbl}</div></div>',
                 unsafe_allow_html=True)
st.write("")
st.markdown(chips(cv.ORGS), unsafe_allow_html=True)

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
        color=alt.Color("Category:N", scale=alt.Scale(range=["#E8590C", "#F59F00", "#1F3A93", "#2B8A3E"]),
                        legend=alt.Legend(orient="top", title=None, labelLimit=260)),
        tooltip=["Role", "Period", "Category"],
    ).properties(height=330)
)
st.altair_chart(chart, width="stretch")

# ---- Roles ----
st.subheader("Roles")
cats = sorted({r["category"] for r in cv.SOCIAL_ROLES})
pick = st.segmented_control("Filter by area", ["All"] + cats, default="All")
for r in cv.SOCIAL_ROLES:
    if pick not in (None, "All") and r["category"] != pick:
        continue
    desc = f"<div>{r['description']}</div>" if r.get("description") else ""
    bullets = "".join(f"<li>{b}</li>" for b in r.get("bullets", []))
    bullets = f'<ul style="margin:0.3rem 0 0;">{bullets}</ul>' if bullets else ""
    link = f'<div style="margin-top:0.3rem;"><a href="{r["link"]}" target="_blank">View →</a></div>' if r.get("link") else ""
    st.markdown(
        f"""
        <div class="card" style="border-left:4px solid #F59F00;">
          <span class="period">{r['period']}</span>
          <h4>{ICONS.get(r['category'], '⭐')} {r['title']}</h4>
          <div class="role" style="color:#E8590C;">{r['org']}</div>
          <div style="margin:0.4rem 0;">{chips([r['category']])}</div>
          {desc}{bullets}{link}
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
