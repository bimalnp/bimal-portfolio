# Bimal Subedi — Personal Site

Live: https://bimal-subedi.streamlit.app

One Streamlit link, three pages:
- **Home** — visitors choose a profile
- **Professional** — experience, expertise, education, publications, CV downloads (EN/KR)
- **Social Responsibility** — community work, volunteering, mentoring, knowledge sharing

## Run locally
```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

## Update content
All text lives in `cv_data.py`. To add a social-responsibility entry, copy the template in
`SOCIAL_ROLES`. CV PDFs are in `assets/`.

## Deploy
[share.streamlit.io](https://share.streamlit.io) → Create app → repo `bimalnp/bimal-portfolio`,
branch `main`, main file `streamlit_app.py`.
