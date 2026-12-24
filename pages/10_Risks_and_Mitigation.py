import pandas as pd
import streamlit as st

st.title("10) Risks & Mitigation")

st.subheader("Risks & mitigation")
risks = pd.DataFrame([
    {"risk":"AI hallucinates amounts or settlement status","why_likely":"Messy user input","severity":"High","mitigation":"Structured schema, 'do not invent' prompt, ambiguity flags, show confidence, require user confirmation","experiment":"Golden set with messy inputs; measure critical error rate"},
    {"risk":"Users perceive drafts as nagging/socially risky","why_likely":"Money messages are sensitive","severity":"Medium","mitigation":"Neutral tone, manual-copy only, no auto-send, multiple tone options","experiment":"User testing trust/comfort score"},
    {"risk":"Problem is actually payment friction, not clarity","why_likely":"Settling requires action outside product","severity":"Medium","mitigation":"Use research to validate root cause; track if clarity increases self-reported settlement","experiment":"Interview fast vs slow settlers"},
    {"risk":"Low adoption / users don't open tool","why_likely":"Extra step","severity":"Medium","mitigation":"Place at moment of expense review; keep <2 min task","experiment":"MVP task completion/time"},
    {"risk":"Public-data bias misleads discovery","why_likely":"Complaints over-represented","severity":"Medium","mitigation":"Evidence log bias section, include fast-settlement cases, validate with interviews","experiment":"Compare discovery themes to interview findings"},
])
st.dataframe(risks, use_container_width=True)

st.caption("Add/adjust risks based on your own MVP tests and research findings.")
