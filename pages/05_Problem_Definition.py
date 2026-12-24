import streamlit as st

st.title("5) Problem Definition")
st.caption("Define the problem based on discovery + primary research.")

problem = st.session_state.get("problem", {})
research = st.session_state.get("research", {})

st.subheader("Context (from research)")
st.write(f"**Target segment:** {research.get('segment', problem.get('segment', 'Not set yet'))}")
st.write(f"**Scenario:** {research.get('scenario', problem.get('scenario', 'Not set yet'))}")

st.subheader("Problem statement")
col1, col2 = st.columns(2)
with col1:
    product_outcome = st.text_input("Product outcome to influence", value=problem.get("product_outcome", "Increase % of expenses where all shares are settled/recorded within 7 days"))
    root_cause = st.text_area("Root cause", value=problem.get("root_cause", "Users delay settling when they are unsure the split is correct and feel social friction in clarifying; they lack a personal, low-friction way to validate and act on their own share."), height=140)
    workarounds = st.text_area("Existing workarounds", value=problem.get("workarounds", "Manual WhatsApp calculations, UPI screenshots in chat, paying outside app and forgetting to record, waiting for payer to ask, settling in bulk later."), height=140)
with col2:
    user_value = st.text_area("Why meaningful user value", value=problem.get("user_value", "Reduces confusion and awkwardness, gives confidence the amount is fair, helps users close their own loop faster."), height=140)
    business_value = st.text_area("Why business sense", value=problem.get("business_value", "Faster settlement increases trust and repeat use of Splitwise for group expenses; reduces 'open clutter' that makes balances feel unreliable."), height=140)
    evolution = st.text_area("How thinking evolved (discovery vs research)", value=problem.get("evolution", "Metric -> decomposition showed trust/clarity + recording gaps -> AI discovery surfaced trust/awkwardness/recording themes -> research validated/challenged..."), height=140)

if st.button("Save problem definition"):
    merged = dict(problem)
    merged.update({
        "segment": research.get("segment", problem.get("segment", "")),
        "scenario": research.get("scenario", problem.get("scenario", "")),
        "interviews": research.get("interviews", problem.get("interviews", "")),
        "survey": research.get("survey", problem.get("survey", "")),
        "product_outcome": product_outcome,
        "root_cause": root_cause,
        "workarounds": workarounds,
        "user_value": user_value,
        "business_value": business_value,
        "evolution": evolution,
    })
    st.session_state["problem"] = merged
    st.success("Saved to session.")

st.subheader("Evolution trail (visual)")
cols = st.columns(5)
steps = ["Business Metric", "Product Outcomes", "AI Discovery", "Primary Research", "Problem Definition"]
for col, step in zip(cols, steps):
    col.markdown(f"<div style='padding:10px;border:1px solid #ddd;border-radius:8px;text-align:center'><b>{step}</b></div>", unsafe_allow_html=True)
st.caption("Show how evidence changed/refined your understanding at each step.")

if "problem" in st.session_state:
    st.json(st.session_state["problem"])
