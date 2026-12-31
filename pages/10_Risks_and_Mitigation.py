import base64
from pathlib import Path

import pandas as pd
import streamlit as st

_icon = Path(__file__).resolve().parents[1] / "assets" / "Risks & Mitigation Badge.png"
if _icon.exists():
    _b64 = base64.b64encode(_icon.read_bytes()).decode()
    st.markdown(
        f"""
<div style="display:flex;align-items:center;gap:10px;margin-bottom:0;">
  <img src="data:image/png;base64,{_b64}" alt="Risks and Mitigation icon" style="width:56px;height:56px;object-fit:contain;" />
  <h1 style="color:#1CC29F;margin:0;">Risks &amp; Mitigation</h1>
</div>
""",
        unsafe_allow_html=True,
    )
else:
    st.markdown('<h1 style="color:#1CC29F;margin-bottom:0;">Risks &amp; Mitigation</h1>', unsafe_allow_html=True)
st.caption("Constraint-safe risks for a clarity/trust/recording MVP (no nudges to owers, no incentives, no payment-flow changes).")

st.subheader("Risks & mitigation")
risks = pd.DataFrame([
    {"risk":"AI hallucinates amounts, people, or settlement status","category":"AI quality / trust","why_likely":"Messy or incomplete user input","severity":"High","mitigation":"Structured schema, 'do not invent' prompt, ambiguity flags, require user confirmation, show source text used","signal_to_monitor":"Critical error rate on golden set; user-reported wrong summary","experiment":"Golden-set evaluation + messy-input tests"},
    {"risk":"Users trust AI output without checking","category":"AI quality / trust","why_likely":"AI summaries feel authoritative","severity":"High","mitigation":"Show 'review before using' UI, highlight assumptions/unknowns, keep human confirmation step","signal_to_monitor":"% outputs edited/corrected; user trust calibration feedback","experiment":"Usability test: can users spot incorrect summary?"},
    {"risk":"Problem is recording drift, not willingness to settle","category":"Problem fit","why_likely":"Survey shows outside-app payment but forgot to update (6/11)","severity":"High","mitigation":"Prioritize user-side recording/confirmation clarity; separate 'not paid' vs 'paid but not recorded' in research","signal_to_monitor":"% users reporting paid-outside-not-recorded","experiment":"Interviews + survey follow-up"},
    {"risk":"Users perceive solution as socially awkward/nagging","category":"UX / adoption","why_likely":"Money conversations are sensitive","severity":"Medium","mitigation":"User-side only actions, neutral tone, no auto-send, no contact-other-person features","signal_to_monitor":"Comfort/trust score in tests; qualitative feedback","experiment":"User testing with realistic scenarios"},
    {"risk":"Low adoption / extra effort","category":"UX / adoption","why_likely":"Users already have workarounds (manual/WhatsApp)","severity":"Medium","mitigation":"Keep task <2 min, clear next step, minimal input, useful summary","signal_to_monitor":"Task completion rate/time; drop-off","experiment":"MVP usability test"},
    {"risk":"Public-data bias misleads discovery","category":"Research quality","why_likely":"Complaints are overrepresented in public reviews","severity":"Medium","mitigation":"Use evidence log, include varied sources, validate with primary survey/interviews","signal_to_monitor":"Mismatch between discovery themes and research findings","experiment":"Compare discovery vs survey/interview synthesis"},
    {"risk":"Privacy/PII leakage in logs or prompts","category":"Privacy / safety","why_likely":"Users may paste names/UPI/phone numbers","severity":"High","mitigation":"PII checks, clear do-not-enter warnings, anonymize examples, no payment credentials","signal_to_monitor":"PII flags in evidence/log review","experiment":"Red-team test inputs with PII-like text"},
    {"risk":"Solution improves clarity but not 7-day settlement","category":"Outcome risk","why_likely":"Some delays are cash-flow/timing/social, outside product control","severity":"Medium","mitigation":"Track leading indicators (view-to-action, recording rate) and keep scope constraint-safe","signal_to_monitor":"Leading indicators + north-star trend","experiment":"Pilot with before/after directional measurement"},
])
st.dataframe(risks, use_container_width=True)

st.subheader("Mitigation priorities (now)")
st.markdown("""
1. **Prevent harmful AI errors** (schema + no-invent + confirmation + ambiguity flags).
2. **Protect privacy** (no PII/payment details; anonymized evidence).
3. **Validate real root cause** (clarity/trust vs recording drift vs timing).
4. **Keep UX low-friction and user-side only** (no nudges/incentives/payment changes).
""")

st.subheader("What to monitor after MVP tests")
st.markdown("""
- **Quality:** critical AI error rate, correction rate, ambiguity-flag usefulness.
- **UX:** task completion time, completion rate, user confidence/comfort.
- **Behavior (directional):** viewed -> action taken, paid-outside -> recorded.
- **Outcome:** % shared expenses fully settled/recorded within 7 days (north-star).
""")

st.subheader("Pre-mortem (if this fails, why?)")
st.markdown("""
- **AI was wrong but looked confident** -> users lost trust. *Mitigation:* show assumptions, require confirmation, evaluate with golden set.
- **We solved the wrong problem** (it was timing/cash-flow, not clarity) -> no metric movement. *Mitigation:* validate with interviews and segment by reason.
- **Users still didn’t record outside-app payments** -> balances stayed stale. *Mitigation:* make recording/confirmation easier in user-side flow.
- **Solution felt like effort** -> low adoption. *Mitigation:* keep flow under 2 minutes and show immediate clarity value.
- **Privacy slip** (PII entered/shared) -> trust/compliance risk. *Mitigation:* PII warnings/checks and anonymized logs.
""")

st.subheader("Launch/readiness checklist")
st.markdown("""
- [ ] Golden-set evaluation reviewed (including error cases)
- [ ] PII warning and no-payment-credentials rule visible in MVP
- [ ] AI outputs labeled as suggestions; user confirmation required
- [ ] No nudges to others, no incentives, no payment/UPI changes
- [ ] User test completed (task completion + trust/comfort feedback)
- [ ] Clear plan for what metric/signal to monitor next
""")

st.subheader("Risk-to-metric mapping")
risk_map = pd.DataFrame([
    {"risk":"AI wrong summary/status","leading_signal":"Correction rate / critical error rate","north_star_impact":"Users lose trust -> delays settlement/recording"},
    {"risk":"Paid outside but not recorded","leading_signal":"% users reporting paid-outside-not-recorded","north_star_impact":"Balances remain unresolved in-app"},
    {"risk":"Confusion about split/amount","leading_signal":"Edit/dispute/confusion feedback","north_star_impact":"Users delay action past 7 days"},
    {"risk":"Low adoption / extra effort","leading_signal":"Task completion/drop-off","north_star_impact":"No behavior change, metric unchanged"},
    {"risk":"Social awkwardness perception","leading_signal":"Comfort/trust score","north_star_impact":"Users avoid using feature"},
])
st.dataframe(risk_map, use_container_width=True)

st.subheader("If-then response plan")
st.markdown("""
- **If AI error rate is high:** tighten schema/prompt, add more ambiguity flags, reduce unsupported outputs.
- **If users don’t trust output:** show evidence/assumptions more clearly and require explicit confirmation.
- **If recording drift is the main issue:** prioritize “record/confirm settlement” UX over explanation-only features.
- **If users complete task but metric doesn’t move:** revisit problem framing (timing/cash-flow vs clarity) using interviews.
- **If users drop off:** simplify inputs and shorten flow to under 2 minutes.
""")

st.subheader("Assumptions & dependencies")
st.markdown("""
- **Assumption:** users are willing to use a user-side clarity tool before/after paying.
- **Assumption:** survey signal (paid outside but forgot to update, 6/11) reflects a real recording gap.
- **Dependency:** users provide enough input text/details for a useful summary.
- **Dependency:** Gemini/API availability and quota for live AI mode (fallback/demo mode must still work).
- **Dependency:** real user testing/interviews to validate root cause beyond survey (n=11).
""")

st.subheader("Evidence used for this risk log")
st.markdown("""
- Metric decomposition (drop-off points and high-influence steps)
- AI discovery themes (public feedback patterns)
- Primary survey synthesis (n=11, anonymized)
- Product constraints (no nudges, no incentives, no payment-flow changes, no PII/payment credentials)
""")

st.subheader("Severity rubric (simple)")
st.markdown("""
- **High:** can mislead users, leak PII, break trust, or invalidate the core metric outcome.
- **Medium:** degrades adoption/clarity but has a manageable workaround.
- **Low:** minor UX/content issue with limited impact.
""")

st.subheader("Review cadence (template)")
st.markdown("""
- **Before user test:** check AI errors, PII guardrails, constraint compliance.
- **After each test round:** update risks, mitigations, and if-then actions based on evidence.
- **Before submission/demo:** confirm launch/readiness checklist and known limitations.
""")

st.subheader("Known limitations (current, evidence-based)")
st.markdown("""
- **Small primary sample:** survey insights are based on **n=11** anonymized responses (directional, not statistically generalizable).
- **No interview synthesis yet:** deeper “why/timeline” evidence is still limited.
- **Public-data bias:** discovery relies on public feedback sources, which can over-represent complaints/friction.
- **AI output limits:** Gemini results can be wrong/incomplete; live checks depend on API key/quota/model availability.
- **No real product-event baseline:** north-star baseline/target is not yet measured from Splitwise product analytics in this project.
- **Prototype scope:** MVP is user-side only (no money movement, no nudges, no payment-flow changes), so some delays remain outside product control.
""")

st.caption("Add/adjust risks based on your own MVP tests and research findings.")
