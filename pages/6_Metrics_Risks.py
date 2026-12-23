import pandas as pd
import streamlit as st

st.title("6) Success Metrics & Risks")

st.subheader("Business / product metrics")
metrics = pd.DataFrame([
    {"type":"North Star","metric":"% shared expenses fully settled within 7 days of being added","definition":"Settled = every participant's share paid or recorded as paid (in-app/outside) within 7 days of expense creation","measurement":"App event data (if available) / user-reported survey for MVP test","rationale":"Directly matches company goal"},
    {"type":"Leading","metric":"% users who view balance and take a user-side action within 24h","definition":"User views expense and records payment/checks split/copies plan","measurement":"Product events / MVP usage logs (anonymized)","rationale":"Early signal of movement toward settlement"},
    {"type":"Leading","metric":"% expenses with ambiguity flags resolved before day 3","definition":"User confirms/corrects split or missing info","measurement":"MVP structured output + follow-up self-report","rationale":"Reduces trust blockers"},
    {"type":"Leading","metric":"% outside-app payments recorded within 24h","definition":"Payment happened outside but marked recorded in app","measurement":"Event/log or self-report","rationale":"Closes recording gap"},
    {"type":"Guardrail","metric":"Wrong-split/dispute complaints","definition":"User reports incorrect split or unfair amount after using flow","measurement":"Support tickets/survey","rationale":"AI must not create new group problems"},
    {"type":"Guardrail","metric":"User trust score in plan","definition":"'I trust this summary/plan' 1-5","measurement":"Post-task survey","rationale":"Trust is required for action"},
    {"type":"Guardrail","metric":"% outputs with missing/unsafe assumptions","definition":"Human review flags invented facts or unsafe advice","measurement":"Golden-set/manual review","rationale":"Structured output correctness/safety"},
])
st.dataframe(metrics, use_container_width=True)

st.subheader("How to measure structured output correctness")
st.markdown("""
- **Schema pass rate:** % of LLM responses that validate against Pydantic schema (target > 98% after retry).
- **Field accuracy (golden set):** human-labeled 20 cases; measure theme/stage/settlement-signal agreement.
- **Critical error rate:** invented amounts/names, wrong arithmetic, unsafe suggestion (nudge/incentive/payment action). Target 0.
- **Human review:** weekly spot-check of sampled outputs; log rejected/corrected cases in Evidence Log.
""")

st.subheader("How to know solution isn't creating new group problems")
st.markdown("""
- Monitor dispute/complaint rate and "split was wrong" feedback.
- Track whether users report increased awkwardness/conflict (should not increase).
- Ensure drafts are neutral and labeled manual-copy only.
- Check for false certainty: outputs must show ambiguity flags/missing questions when input is incomplete.
""")

st.subheader("Risks & mitigation")
risks = pd.DataFrame([
    {"risk":"AI hallucinates amounts or settlement status","why_likely":"Messy user input","severity":"High","mitigation":"Structured schema, 'do not invent' prompt, ambiguity flags, show confidence, require user confirmation","experiment":"Golden set with messy inputs; measure critical error rate"},
    {"risk":"Users perceive drafts as nagging/socially risky","why_likely":"Money messages are sensitive","severity":"Medium","mitigation":"Neutral tone, manual-copy only, no auto-send, multiple tone options","experiment":"User testing trust/comfort score"},
    {"risk":"Problem is actually payment friction, not clarity","why_likely":"Settling requires action outside product","severity":"Medium","mitigation":"Use research to validate root cause; track if clarity increases self-reported settlement","experiment":"Interview fast vs slow settlers"},
    {"risk":"Low adoption / users don't open tool","why_likely":"Extra step","severity":"Medium","mitigation":"Place at moment of expense review; keep <2 min task","experiment":"MVP task completion/time"},
    {"risk":"Public-data bias misleads discovery","why_likely":"Complaints over-represented","severity":"Medium","mitigation":"Evidence log bias section, include fast-settlement cases, validate with interviews","experiment":"Compare discovery themes to interview findings"},
])
st.dataframe(risks, use_container_width=True)
