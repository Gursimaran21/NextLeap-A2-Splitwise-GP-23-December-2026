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
st.caption("Constraint-safe risks for a clarity/trust/recording MVP (no nudges to people who owe, no incentives, and no payment-flow changes).")

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">⚠️ Risks &amp; mitigation</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">Constraint-safe risks, mitigations, signals to monitor, and validation experiments.</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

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

def _risks_table_html(df: pd.DataFrame) -> str:
    if df is None or df.empty:
        return "<div style='color:#5F7C76;font-size:13px;'>No risks added yet.</div>"
    headers = ["Risk", "Category", "Why likely", "Severity", "Mitigation", "Signal to monitor", "Experiment"]
    cols = ["risk", "category", "why_likely", "severity", "mitigation", "signal_to_monitor", "experiment"]
    rows = []
    for _, r in df.fillna("").iterrows():
        tds = []
        for c in cols:
            val = str(r.get(c, "")).strip()
            safe = val.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            if c == "severity":
                colors = {"high": ("#FDECEC", "#C44B4B", "#F2CACA"), "medium": ("#FFF8E8", "#B7791F", "#F2DEA8"), "low": ("#EEF5FF", "#3A6EA5", "#D6E5F8")}
                bg, fg, bd = colors.get(val.lower(), ("#F7FCFA", "#5F7C76", "#D7EFE7"))
                cell = f"<span style='display:inline-block;background:{bg};color:{fg};border:1px solid {bd};border-radius:999px;padding:3px 10px;font-weight:800;font-size:12px;white-space:nowrap;'>{safe or '—'}</span>"
            elif c == "category":
                cell = f"<span style='display:inline-block;background:#EAF9F3;color:#127A63;border:1px solid #CFEDE2;border-radius:999px;padding:3px 10px;font-weight:700;font-size:11px;white-space:nowrap;'>{safe}</span>"
            elif c == "risk":
                cell = f"<span style='color:#163B33;font-size:12px;font-weight:700;line-height:1.6;'>{safe}</span>"
            else:
                cell = f"<span style='color:#35524B;font-size:12px;line-height:1.6;'>{safe}</span>"
            tds.append(f"<td style='padding:12px 10px;border-bottom:1px solid #E7F2EE;vertical-align:top;'>{cell}</td>")
        rows.append("<tr>" + "".join(tds) + "</tr>")
    head = "".join([f"<th style='text-align:left;padding:10px 10px;border-bottom:2px solid #D7EFE7;color:#127A63;font-size:11px;letter-spacing:0.3px;text-transform:uppercase;'>{h}</th>" for h in headers])
    return f"""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);overflow:hidden;margin:8px 0 10px 0;">
  <div style="padding:12px 14px;border-bottom:1px solid #EAF3F0;background:linear-gradient(180deg,#F7FCFA 0%,#FFFFFF 100%);">
    <div style="font-size:13px;font-weight:800;color:#163B33;">⚠️ Risks &amp; mitigation table</div>
    <div style="font-size:11px;color:#5F7C76;margin-top:3px;">What could go wrong, why, how we mitigate, and how we validate.</div>
  </div>
  <div style="overflow-x:auto;">
    <table style="width:100%;border-collapse:collapse;min-width:1200px;">
      <thead><tr style="background:#F7FCFA;">{head}</tr></thead>
      <tbody>{''.join(rows)}</tbody>
    </table>
  </div>
</div>
"""

st.markdown(_risks_table_html(risks), unsafe_allow_html=True)

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">🛠️ Mitigation priorities (now)</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">The highest-priority actions to reduce risk before/while testing the MVP.</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

_priorities = [
    ("Prevent harmful AI errors", "Schema + no-invent + confirmation + ambiguity flags."),
    ("Protect privacy", "No PII/payment details; anonymized evidence and inputs."),
    ("Validate real root cause", "Clarity/trust vs recording drift vs timing."),
    ("Keep UX low-friction and user-side only", "No nudges/incentives/payment changes; keep the task simple."),
]
_items = "".join([
    f"""<div style="display:flex;gap:14px;padding:14px 16px;border-bottom:1px solid #E7F2EE;align-items:flex-start;">
  <div style="min-width:34px;height:34px;border-radius:999px;background:#1CC29F;color:#FFFFFF;display:flex;align-items:center;justify-content:center;font-size:13px;font-weight:800;flex:0 0 34px;">{i}</div>
  <div>
    <div style="color:#163B33;font-size:13px;font-weight:800;margin-bottom:4px;">{t}</div>
    <div style="color:#35524B;font-size:12px;line-height:1.7;">{d}</div>
  </div>
</div>""" for i,(t,d) in enumerate(_priorities, start=1)
])
st.markdown(f"""<div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:14px;overflow:hidden;box-shadow:0 1px 2px rgba(16,24,40,0.03);">{_items}</div>""", unsafe_allow_html=True)

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">📡 What to monitor after MVP tests</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">Signals to track after testing to judge quality, usability, behavior change, and outcome impact.</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

_monitor = [
    ("Quality", "Critical AI error rate, correction rate, ambiguity-flag usefulness."),
    ("UX", "Task completion time, completion rate, user confidence/comfort."),
    ("Behavior (directional)", "Viewed -> action taken, paid-outside -> recorded."),
    ("Outcome", "% shared expenses fully settled/recorded within 7 days (north-star)."),
]
_cards = "".join([
    f"""<div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px 16px;">
  <div style="color:#127A63;font-size:11px;font-weight:800;letter-spacing:0.04em;text-transform:uppercase;margin-bottom:6px;">{t}</div>
  <div style="color:#35524B;font-size:13px;line-height:1.7;">{d}</div>
</div>""" for t,d in _monitor
])
st.markdown(f"""<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;">{_cards}</div>""", unsafe_allow_html=True)

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">🧯 Pre-mortem (if this fails, why?)</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">If the MVP fails, these are the most likely reasons - and the mitigation for each.</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

_premortem = [
    ("AI was wrong but looked confident", "Users lost trust.", "Show assumptions, require confirmation, evaluate with golden set."),
    ("We solved the wrong problem", "It was timing/cash-flow, not clarity, so no metric movement.", "Validate with interviews and segment by reason."),
    ("Users still didn't record outside-app payments", "Balances stayed stale.", "Make recording/confirmation easier in user-side flow."),
    ("Solution felt like effort", "Low adoption.", "Keep flow under 2 minutes and show immediate clarity value."),
    ("Privacy slip (PII entered/shared)", "Trust/compliance risk.", "PII warnings/checks and anonymized logs."),
]
_cards = "".join([
    f"""<div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px 16px;">
  <div style="color:#C44B4B;font-size:11px;font-weight:800;letter-spacing:0.04em;text-transform:uppercase;margin-bottom:6px;">Failure mode</div>
  <div style="color:#163B33;font-size:13px;font-weight:800;line-height:1.5;margin-bottom:8px;">{f}</div>
  <div style="color:#35524B;font-size:12px;line-height:1.7;margin-bottom:8px;"><b style="color:#5F7C76;">Impact:</b> {impact}</div>
  <div style="color:#35524B;font-size:12px;line-height:1.7;"><b style="color:#127A63;">Mitigation:</b> {mit}</div>
</div>""" for f,impact,mit in _premortem
])
st.markdown(f"""<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;">{_cards}</div>""", unsafe_allow_html=True)

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">✅ Launch/readiness checklist</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">Minimum checks before sharing the MVP as mentor-ready.</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

_checks = [
    "Golden-set evaluation reviewed (including error cases)",
    "PII warning and no-payment-credentials rule visible in MVP",
    "AI outputs labeled as suggestions; user confirmation required",
    "No nudges to others, no incentives, no payment/UPI changes",
    "User test completed (task completion + trust/comfort feedback)",
    "Clear plan for what metric/signal to monitor next",
]
_items = "".join([
    f"""<div style="display:flex;gap:10px;align-items:flex-start;padding:10px 0;border-bottom:1px solid #E7F2EE;">
  <div style="width:18px;height:18px;border-radius:5px;border:1px solid #BFE3D5;background:#FFFFFF;flex:0 0 18px;margin-top:1px;"></div>
  <div style="color:#35524B;font-size:13px;line-height:1.7;">{c}</div>
</div>""" for c in _checks
])
st.markdown(f"""<div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:6px 14px;">{_items}</div>""", unsafe_allow_html=True)

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">🗺️ Risk-to-metric mapping</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">How key risks connect to leading signals and the north-star outcome.</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

risk_map = pd.DataFrame([
    {"risk":"AI wrong summary/status","leading_signal":"Correction rate / critical error rate","north_star_impact":"Users lose trust -> delays settlement/recording"},
    {"risk":"Paid outside but not recorded","leading_signal":"% users reporting paid-outside-not-recorded","north_star_impact":"Balances remain unresolved in-app"},
    {"risk":"Confusion about split/amount","leading_signal":"Edit/dispute/confusion feedback","north_star_impact":"Users delay action past 7 days"},
    {"risk":"Low adoption / extra effort","leading_signal":"Task completion/drop-off","north_star_impact":"No behavior change, metric unchanged"},
    {"risk":"Social awkwardness perception","leading_signal":"Comfort/trust score","north_star_impact":"Users avoid using feature"},
])

def _risk_map_html(df: pd.DataFrame) -> str:
    headers = ["Risk", "Leading signal", "North-star impact"]
    cols = ["risk", "leading_signal", "north_star_impact"]
    rows = []
    for _, r in df.fillna("").iterrows():
        tds = []
        for c in cols:
            val = str(r.get(c, "")).strip()
            safe = val.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            if c == "risk":
                cell = f"<span style='color:#163B33;font-size:12px;font-weight:700;line-height:1.6;'>{safe}</span>"
            elif c == "leading_signal":
                cell = f"<span style='display:inline-block;background:#EAF9F3;color:#127A63;border:1px solid #CFEDE2;border-radius:999px;padding:4px 10px;font-weight:700;font-size:11px;line-height:1.5;'>{safe}</span>"
            else:
                cell = f"<span style='color:#35524B;font-size:12px;line-height:1.6;'>{safe}</span>"
            tds.append(f"<td style='padding:12px 10px;border-bottom:1px solid #E7F2EE;vertical-align:top;'>{cell}</td>")
        rows.append("<tr>" + "".join(tds) + "</tr>")
    head = "".join([f"<th style='text-align:left;padding:10px 10px;border-bottom:2px solid #D7EFE7;color:#127A63;font-size:11px;letter-spacing:0.3px;text-transform:uppercase;'>{h}</th>" for h in headers])
    return f"""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);overflow:hidden;margin:8px 0 10px 0;">
  <div style="padding:12px 14px;border-bottom:1px solid #EAF3F0;background:linear-gradient(180deg,#F7FCFA 0%,#FFFFFF 100%);">
    <div style="font-size:13px;font-weight:800;color:#163B33;">🗺️ Risk-to-metric mapping table</div>
    <div style="font-size:11px;color:#5F7C76;margin-top:3px;">Connect each risk to the signal to watch and the expected impact on the north-star metric.</div>
  </div>
  <div style="overflow-x:auto;">
    <table style="width:100%;border-collapse:collapse;min-width:900px;">
      <thead><tr style="background:#F7FCFA;">{head}</tr></thead>
      <tbody>{''.join(rows)}</tbody>
    </table>
  </div>
</div>
"""

st.markdown(_risk_map_html(risk_map), unsafe_allow_html=True)

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">🔁 If-then response plan</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">Predefined responses so the team knows what to change when a risk signal appears.</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

_plans = [
    ("If AI error rate is high", "Tighten schema/prompt, add more ambiguity flags, and reduce unsupported outputs."),
    ("If users don't trust output", "Show evidence/assumptions more clearly and require explicit confirmation."),
    ("If recording drift is the main issue", "Prioritize \"record/confirm settlement\" UX over explanation-only features."),
    ("If users complete task but metric doesn't move", "Revisit problem framing (timing/cash-flow vs clarity) using interviews."),
    ("If users drop off", "Simplify inputs and shorten the flow to under 2 minutes."),
]
_items = "".join([
    f"""<div style="display:flex;gap:14px;padding:14px 16px;border-bottom:1px solid #E7F2EE;align-items:flex-start;">
  <div style="min-width:34px;height:34px;border-radius:999px;background:#EAF8F3;border:1px solid #BFE8D8;color:#127A63;display:flex;align-items:center;justify-content:center;font-size:12px;font-weight:800;flex:0 0 34px;">IF</div>
  <div>
    <div style="color:#163B33;font-size:13px;font-weight:800;margin-bottom:4px;">{cond}</div>
    <div style="color:#35524B;font-size:12px;line-height:1.7;"><b style="color:#127A63;">Then:</b> {action}</div>
  </div>
</div>""" for cond,action in _plans
])
st.markdown(f"""<div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:14px;overflow:hidden;box-shadow:0 1px 2px rgba(16,24,40,0.03);">{_items}</div>""", unsafe_allow_html=True)

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">📎 Assumptions &amp; dependencies</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">What must be true (or available) for this MVP and risk plan to work.</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

_items = [
    ("Assumption", "Users are willing to use a user-side clarity tool before/after paying."),
    ("Assumption", "Survey signal (paid outside but forgot to update, 6/11) reflects a real recording gap."),
    ("Dependency", "Users provide enough input text/details for a useful summary."),
    ("Dependency", "Gemini/API availability and quota for live AI mode (fallback/demo mode must still work)."),
    ("Dependency", "Real user testing/interviews to validate root cause beyond survey (n=11)."),
]
_cards = "".join([
    f"""<div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px 16px;">
  <div style="display:inline-block;padding:3px 10px;border-radius:999px;background:#EAF9F3;border:1px solid #CFEDE2;color:#127A63;font-size:10px;font-weight:800;letter-spacing:0.04em;text-transform:uppercase;margin-bottom:8px;">{kind}</div>
  <div style="color:#35524B;font-size:13px;line-height:1.7;">{text_}</div>
</div>""" for kind,text_ in _items
])
st.markdown(f"""<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;">{_cards}</div>""", unsafe_allow_html=True)

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">📚 Evidence used for this risk log</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">Inputs that informed the risks, mitigations, and monitoring plan.</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

_evidence = [
    ("Metric decomposition", "Drop-off points and high-influence steps in the 7-day closure funnel."),
    ("AI discovery themes", "Public feedback patterns (confusion, trust/awkwardness, delayed settlement/recording)."),
    ("Primary survey synthesis", "n=11 anonymized responses (directional)."),
    ("Product constraints", "No nudges, no incentives, no payment-flow changes, no PII/payment credentials."),
]
_cards = "".join([
    f"""<div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px 16px;">
  <div style="color:#163B33;font-size:13px;font-weight:800;margin-bottom:6px;">{t}</div>
  <div style="color:#35524B;font-size:12px;line-height:1.7;">{d}</div>
</div>""" for t,d in _evidence
])
st.markdown(f"""<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;">{_cards}</div>""", unsafe_allow_html=True)

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">📐 Severity rubric (simple)</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">How to interpret High / Medium / Low risk severity in this project.</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

_sev = [
    ("High", "#FDECEC", "#F2CACA", "#C44B4B", "Can mislead users, leak PII, break trust, or invalidate the core metric outcome."),
    ("Medium", "#FFF8E8", "#F2DEA8", "#B7791F", "Degrades adoption/clarity but has a manageable workaround."),
    ("Low", "#EEF5FF", "#D6E5F8", "#3A6EA5", "Minor UX/content issue with limited impact."),
]
_cards = "".join([
    f"""<div style="background:{bg};border:1px solid {border};border-radius:12px;padding:14px 16px;">
  <div style="display:inline-block;padding:3px 10px;border-radius:999px;background:{border};color:{color};font-size:11px;font-weight:800;margin-bottom:8px;">{label}</div>
  <div style="color:#35524B;font-size:13px;line-height:1.7;">{desc}</div>
</div>""" for label,bg,border,color,desc in _sev
])
st.markdown(f"""<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;">{_cards}</div>""", unsafe_allow_html=True)

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">🗓️ Review cadence (template)</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">When to review risks and what to check at each stage.</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

_cadence = [
    ("Before user test", "Check AI errors, PII guardrails, and constraint compliance."),
    ("After each test round", "Update risks, mitigations, and if-then actions based on evidence."),
    ("Before submission/demo", "Confirm launch/readiness checklist and known limitations."),
]
_items = "".join([
    f"""<div style="display:flex;gap:14px;padding:14px 16px;border-bottom:1px solid #E7F2EE;align-items:flex-start;">
  <div style="min-width:34px;height:34px;border-radius:999px;background:#1CC29F;color:#FFFFFF;display:flex;align-items:center;justify-content:center;font-size:12px;font-weight:800;flex:0 0 34px;">{i}</div>
  <div>
    <div style="color:#163B33;font-size:13px;font-weight:800;margin-bottom:4px;">{t}</div>
    <div style="color:#35524B;font-size:12px;line-height:1.7;">{d}</div>
  </div>
</div>""" for i,(t,d) in enumerate(_cadence, start=1)
])
st.markdown(f"""<div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:14px;overflow:hidden;box-shadow:0 1px 2px rgba(16,24,40,0.03);">{_items}</div>""", unsafe_allow_html=True)

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">⚑ Known limitations (current, evidence-based)</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">Current constraints and evidence gaps to keep in mind when interpreting this MVP and risk log.</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

_limits = [
    ("Small primary sample", "Survey insights are based on n=11 anonymized responses (directional, not statistically generalizable)."),
    ("No interview synthesis yet", "Deeper \"why/timeline\" evidence is still limited."),
    ("Public-data bias", "Discovery relies on public feedback sources, which can over-represent complaints/friction."),
    ("AI output limits", "Gemini results can be wrong/incomplete; live checks depend on API key/quota/model availability."),
    ("No real product-event baseline", "North-star baseline/target is not yet measured from Splitwise product analytics in this project."),
    ("Prototype scope", "MVP is user-side only (no money movement, no nudges, no payment-flow changes), so some delays remain outside product control."),
]
_cards = "".join([
    f"""<div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px 16px;">
  <div style="color:#163B33;font-size:13px;font-weight:800;margin-bottom:6px;">{t}</div>
  <div style="color:#35524B;font-size:12px;line-height:1.7;">{d}</div>
</div>""" for t,d in _limits
])
st.markdown(f"""<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;">{_cards}</div>""", unsafe_allow_html=True)

st.caption("Add/adjust risks based on your own MVP tests and research findings.")
