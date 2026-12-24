import streamlit as st

st.set_page_config(
    page_title="NL Splitwise GP | Settle Smart",
    page_icon="✅",
    layout="wide",
)

pages = [
    st.Page("00_Splitwise.py", title="Splitwise", default=True),
    st.Page("pages/01_Splitwise_Competitors.py", title="Splitwise Competitors"),
    st.Page("pages/02_Discovery_Engine.py", title="Discovery Engine"),
    st.Page("pages/03_Metric_Decomposition.py", title="Metric Decomposition"),
    st.Page("pages/04_User_Research.py", title="User Research"),
    st.Page("pages/05_Problem_Definition.py", title="Problem Definition"),
    st.Page("pages/06_About_Settle_Smart.py", title="About Settle Smart"),
    st.Page("pages/07_Settle_Smart.py", title="Settle Smart"),
    st.Page("pages/08_User_Testing.py", title="User Testing"),
    st.Page("pages/09_Success_Metrics.py", title="Success Metrics"),
    st.Page("pages/10_Risks_and_Mitigation.py", title="Risks & Mitigation"),
    st.Page("pages/11_AI_Evidence_Log.py", title="AI Evidence Log"),
]

pg = st.navigation(pages, position="top")
pg.run()
