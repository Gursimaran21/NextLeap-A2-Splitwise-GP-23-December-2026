import streamlit as st

st.set_page_config(
    page_title="NL Splitwise GP | Settle Smart",
    page_icon="✅",
    layout="wide",
)

# Keep every top-nav page on a single, centered horizontal line (no "More" dropdown).
st.markdown(
    """
    <style>
    [data-testid="stHeader"] {
        overflow-x: auto !important;
        overflow-y: hidden !important;
    }
    [data-testid="stAppDeployButton"],
    [data-testid="stMainMenu"],
    [data-testid="stToolbarActions"],
    [data-testid="stHeader"] div:has(> [data-testid="stAppDeployButton"]),
    [data-testid="stHeader"] div:has(> [data-testid="stMainMenu"]) {
        display: none !important;
    }
    [data-testid="stTopNav"] {
        width: max-content !important;
        min-width: 1450px !important;
        flex-shrink: 0 !important;
        padding-inline: 0.5rem !important;
        justify-content: center !important;
    }
    @media (max-width: 900px) {
        [data-testid="stTopNav"] {
            min-width: max-content !important;
            justify-content: flex-start !important;
        }
    }
    [data-testid="stTopNav"] a[data-testid="stTopNavLink"],
    [data-testid="stTopNav"] a[data-testid="stTopNavLink"] span {
        font-size: 0.88rem !important;
        white-space: nowrap !important;
    }
    [data-testid="stTopNav"] a[data-testid="stTopNavLink"] {
        padding-inline: 0.4rem !important;
        background-color: #E8F8F2 !important;
    }
    [data-testid="stTopNav"] a[data-testid="stTopNavLink"],
    [data-testid="stTopNav"] a[data-testid="stTopNavLink"]:hover,
    [data-testid="stTopNav"] a[data-testid="stTopNavLink"]:focus,
    [data-testid="stTopNav"] a[data-testid="stTopNavLink"][aria-current="page"],
    [data-testid="stTopNav"] a[data-testid="stTopNavLink"] span,
    [data-testid="stTopNav"] a[data-testid="stTopNavLink"] p {
        color: #1CC29F !important;
    }
    [data-testid="stTopNav"] [data-testid="stTopNavSection"] {
        display: none !important;
    }
    @media (min-width: 1450px) {
        [data-testid="stHeader"] [data-testid="stToolbar"] > div {
            justify-content: center !important;
        }
    }
    /* Keep style-injection spacer small */
    [data-testid="stMainBlockContainer"] > [data-testid="stVerticalBlock"] > [data-testid="stElementContainer"]:first-child:has(style) {
        height: 0 !important;
        margin: 0 !important;
        padding: 0 !important;
        overflow: hidden !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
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
    st.Page("pages/08_User_Testing.py", title="Settle Smart User Testing"),
    st.Page("pages/09_Success_Metrics.py", title="Success Metrics"),
    st.Page("pages/10_Risks_and_Mitigation.py", title="Risks & Mitigation"),
    st.Page("pages/11_AI_Evidence_Log.py", title="AI Evidence Log"),
]

pg = st.navigation(pages, position="top")
pg.run()
