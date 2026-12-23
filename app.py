import streamlit as st

st.set_page_config(
    page_title="NL Splitwise GP | Settle Clarity",
    page_icon="✅",
    layout="wide",
)

st.title("Splitwise Graduation Project — AI Discovery + MVP")
st.caption("NextLeap PMF | Product: Splitwise (India) | Metric: % shared expenses fully settled within 7 days of being added")

st.markdown(
    """
## What this app contains
Use the pages in the left sidebar:

1. **Discovery Engine** — analyze public feedback at scale, identify themes and opportunity areas.
2. **Metric Decomposition** — break the business metric into product outcomes and behaviors.
3. **Research & Problem** — capture primary research and define the problem.
4. **MVP (Settle Clarity)** — AI-native workflow that helps a user move a real shared expense toward settlement.
5. **User Testing** — document tests with 3+ target users.
6. **Metrics & Risks** — success metrics, guardrails, and risk mitigation.
7. **AI Evidence Log** — sources, golden set, agreement, failures, rejected/corrected AI outputs.
8. **Report Export** — assemble a 10-slide-ready summary.

## Project constraints
- No automated reminders/nudges to people who owe money.
- No monetary incentives, rewards, or gamification.
- No changes to payments/UPI.
- MVP does **not** move money, hold payment credentials, or contact anyone on a user's behalf.
- Uses only user-provided/publicly accessible information.

## Safety / privacy
Do not enter UPI IDs, bank details, payment screenshots, phone numbers, or names of people in respondents' groups.
"""
)

with st.sidebar:
    st.header("Setup")
    st.write("Add `GEMINI_API_KEY` in `.streamlit/secrets.toml` for live AI runs.")
    st.write("Without a key, the app uses demo/sample outputs where available.")
