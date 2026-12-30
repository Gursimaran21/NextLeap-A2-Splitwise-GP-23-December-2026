import json
import streamlit as st

st.title("4) User Research")
st.caption("Validate AI discovery with primary research. No PII/payment details.")

st.warning("Do not collect UPI IDs, bank details, payment screenshots, phone numbers, or names of people in respondents' groups.")

st.subheader("Target segment")
segment = st.selectbox("Chosen segment", ["Trip groups (friends, 3-8 people)", "Flatmates (2-5 people)", "Office colleagues", "Couples", "Families", "Other"])
scenario = st.text_area("Scenario in group-expense journey", "After a weekend trip, expenses are added during/after the trip but some participants delay settling their share because the split feels unclear or socially awkward to resolve.")

st.subheader("Research plan")
st.markdown("""
**Method (suggested):** 5–6 user interviews + short survey.  
**Recruiting criteria:** shared at least one expense with a group in last 3 months.  
**Coverage:** include fast settlers and slow settlers; cover more than one group type.  
**Do not collect:** UPI IDs, bank details, screenshots, phone numbers, names of group members.
""")

st.markdown("""
### Research goals
- Validate the top discovery pain points with real user stories.
- Understand what happens between **expense added** and **settlement recorded**.
- Identify why settlement is delayed beyond 7 days (confusion, trust, timing, social friction, forgetting to record).
- Learn what the user checks before settling and what would help them act confidently.

### Hypotheses to validate
1. Users delay settling when they are unsure the split is correct.
2. Users sometimes pay outside the app but do not record/confirm it quickly.
3. Small amounts and post-trip fatigue reduce “settle now” behavior.
4. Users avoid reminding others because it feels socially awkward (context only; product must not nudge others).

### Participant mix (recommended)
| Segment | Why include | Target |
|---|---|---:|
| Trip group members | High-complexity splits, post-trip delays | 2 |
| Flatmates | Recurring shared expenses, partial settlements | 2 |
| Office/friends one-off | Small amounts, informal settlement | 1–2 |

### What to capture (evidence)
- Context: group type, expense type, rough amount band (not exact sensitive details)
- Timeline: when added, when viewed, when settled/recorded
- Behavior: what they checked, what confused them, what they did next
- Outcome: settled within 7 days? if not, why
- Quotes/paraphrases (anonymized)
""")
st.markdown("### Interview guide")
st.markdown("""
1. Tell me about a recent shared expense. How did it come about? Who paid?
2. When was it added to the app? What happened after that?
3. What did you do (or not do) about the balance? Why?
4. What did you check in the app? What did you trust or doubt?
5. How did settling actually happen (in-app / UPI / cash)? What was recorded?
6. What did you say to others in the group? What did you leave unsaid?
7. What would have made settling happen sooner for you?
8. Was this settled within 7 days? If not, what blocked it?
""")

st.markdown("""
### Synthesis template (use after interviews)
- **Top pain points (ranked):**  
- **What blocks settlement within 7 days:**  
- **What users checked before paying:**  
- **What built/destroyed trust in the split:**  
- **Behaviors Splitwise can influence (without nudging others):**  
- **Out of scope (by constraint):** reminders to owers, incentives, payment/UPI changes

### Quality & bias checks
- Avoid leading questions ("Did you hate reminders?"); ask for real stories.
- Separate observed behavior from opinions.
- Cover both fast and slow settlers to avoid survivorship bias.
- Keep notes anonymized and remove any accidental PII/payment details.
""")

st.subheader("Capture findings (paste/summarize)")
interviews = st.text_area("Interview synthesis (5-6 interviews)", height=180, placeholder="Participant A (flatmate, slow settler): ...")
survey = st.text_area("Survey synthesis (optional)", height=120)

if st.button("Save research notes"):
    st.session_state["research"] = {
        "segment": segment,
        "scenario": scenario,
        "interviews": interviews,
        "survey": survey,
    }
    # keep compatibility with problem page
    existing = st.session_state.get("problem", {})
    existing.update({"segment": segment, "scenario": scenario, "interviews": interviews, "survey": survey})
    st.session_state["problem"] = existing
    st.success("Saved to session.")

if "research" in st.session_state:
    st.json(st.session_state["research"])
