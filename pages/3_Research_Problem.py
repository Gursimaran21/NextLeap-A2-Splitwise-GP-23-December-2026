import json
import streamlit as st

st.title("3) Research & Problem Definition")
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

st.subheader("Capture findings (paste/summarize)")
interviews = st.text_area("Interview synthesis (5-6 interviews)", height=180, placeholder="Participant A (flatmate, slow settler): ...")
survey = st.text_area("Survey synthesis (optional)", height=120)

st.subheader("Problem definition")
col1, col2 = st.columns(2)
with col1:
    product_outcome = st.text_input("Product outcome to influence", "Increase % of expenses where all shares are settled/recorded within 7 days")
    root_cause = st.text_area("Root cause", "Users delay settling when they are unsure the split is correct and feel social friction in clarifying; they lack a personal, low-friction way to validate and act on their own share.")
    workarounds = st.text_area("Existing workarounds", "Manual WhatsApp calculations, UPI screenshots in chat, paying outside app and forgetting to record, waiting for payer to ask, settling in bulk later.")
with col2:
    user_value = st.text_area("Why meaningful user value", "Reduces confusion and awkwardness, gives confidence the amount is fair, helps users close their own loop faster.")
    business_value = st.text_area("Why business sense", "Faster settlement increases trust and repeat use of Splitwise for group expenses; reduces 'open clutter' that makes balances feel unreliable.")
    evolution = st.text_area("How thinking evolved", "Metric -> decomposition showed trust/clarity + recording gaps -> AI discovery surfaced trust/awkwardness/recording themes -> research validated/challenged...")

if st.button("Save problem definition"):
    st.session_state["problem"] = {
        "segment": segment, "scenario": scenario, "interviews": interviews, "survey": survey,
        "product_outcome": product_outcome, "root_cause": root_cause, "workarounds": workarounds,
        "user_value": user_value, "business_value": business_value, "evolution": evolution,
    }
    st.success("Saved to session.")

st.subheader("Evolution trail (visual)")
cols = st.columns(5)
steps = ["Business Metric", "Product Outcomes", "AI Discovery", "Primary Research", "Problem Definition"]
for col, step in zip(cols, steps):
    col.markdown(f"<div style='padding:10px;border:1px solid #ddd;border-radius:8px;text-align:center'><b>{step}</b></div>", unsafe_allow_html=True)
st.caption("Show how evidence changed/refined your understanding at each step.")

if "problem" in st.session_state:
    st.json(st.session_state["problem"])
