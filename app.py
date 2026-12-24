import streamlit as st

st.set_page_config(
    page_title="NL Splitwise GP | Settle Clarity",
    page_icon="✅",
    layout="wide",
)

pages = [
    st.Page("home.py", title="Home", default=True),
    st.Page("pages/1_Discovery_Engine.py", title="Discovery Engine"),
    st.Page("pages/2_Metric_Decomposition.py", title="Metric Decomposition"),
    st.Page("pages/3_Research.py", title="Research"),
    st.Page("pages/4_Problem_Definition.py", title="Problem Definition"),
    st.Page("pages/5_MVP.py", title="MVP"),
    st.Page("pages/6_User_Testing.py", title="User Testing"),
    st.Page("pages/7_Metrics.py", title="Metrics"),
    st.Page("pages/8_Risks.py", title="Risks"),
    st.Page("pages/9_AI_Evidence_Log.py", title="AI Evidence Log"),
    st.Page("pages/10_Report_Export.py", title="Report Export"),
]

pg = st.navigation(pages, position="top")
pg.run()
