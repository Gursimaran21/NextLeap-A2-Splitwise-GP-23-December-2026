import streamlit as st

st.title("Splitwise Graduation Project — AI Discovery + MVP")
st.caption("NextLeap PMF | Product: Splitwise (India) | Metric: % shared expenses fully settled within 7 days of being added")

st.markdown(
    """
## What this app contains

1. **Splitwise Competitors** — competitive landscape in India (direct apps, payment-app features, informal substitutes).
2. **Discovery Engine** — analyze public feedback at scale, identify themes and opportunity areas.
3. **Metric Decomposition** — break the business metric into product outcomes and behaviors.
4. **User Research** — capture primary research and synthesis.
5. **Problem Definition** — define target segment, root cause, and problem statement.
6. **About Settle Smart** — product overview, input→output flow, AI rationale, and constraints.
7. **Settle Smart (MVP)** — AI-native workflow that helps a user move a real shared expense toward settlement.
8. **User Testing** — document tests with 3+ target users.
9. **Success Metrics** — success metrics, guardrails, and measurement plan.
10. **Risks & Mitigation** — risks and mitigation plan.
11. **AI Evidence Log** — sources, golden set, agreement, failures, rejected/corrected AI outputs.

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

st.info("Use the top navigation to open each section.")
