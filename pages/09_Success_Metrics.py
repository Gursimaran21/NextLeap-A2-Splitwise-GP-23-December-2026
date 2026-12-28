import base64
from pathlib import Path

import pandas as pd
import streamlit as st

_icon = Path(__file__).resolve().parents[1] / "assets" / "Success Metrics Analytics Dashboard.png"
if _icon.exists():
    _b64 = base64.b64encode(_icon.read_bytes()).decode()
    st.markdown(
        f"""
<div style="display:flex;align-items:center;gap:10px;margin-bottom:0;">
  <img src="data:image/png;base64,{_b64}" alt="Success Metrics icon" style="width:56px;height:56px;object-fit:contain;" />
  <h1 style="color:#1CC29F;margin:0;">Success Metrics</h1>
</div>
""",
        unsafe_allow_html=True,
    )
else:
    st.markdown('<h1 style="color:#1CC29F;margin-bottom:0;">Success Metrics</h1>', unsafe_allow_html=True)
st.markdown(
    "<div style='color:#5f6b7a;font-size:0.9rem;margin-top:-2px;margin-bottom:0.25rem;'>Measures whether Settle Smart helps more shared expenses get fully settled within 7 days - safely, with no nudges, no money movement, and no auto-contact.</div>",
    unsafe_allow_html=True,
)

st.markdown('<h2 style="color:#1CC29F;margin-bottom:6px;">Business / product metrics</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#2F5E57;font-size:14px;line-height:1.7;margin-bottom:14px;">A focused metric set: one north-star outcome, leading indicators for movement, and guardrails to protect trust and safety.</div>', unsafe_allow_html=True)

metrics = [
    {"type":"North Star","metric":"% shared expenses fully settled within 7 days of being added","definition":"Settled = every participant's share paid or recorded as paid (in-app/outside) within 7 days of expense creation.","measurement":"App event data (if available) / user-reported survey for MVP test.","rationale":"Directly matches company goal."},
    {"type":"Leading","metric":"% users who view balance and take a user-side action within 24h","definition":"User views expense and records payment/checks split/copies plan.","measurement":"Product events / MVP usage logs (anonymized).","rationale":"Early signal of movement toward settlement."},
    {"type":"Leading","metric":"% expenses with ambiguity flags resolved before day 3","definition":"User confirms/corrects split or missing info.","measurement":"MVP structured output + follow-up self-report.","rationale":"Reduces trust blockers."},
    {"type":"Leading","metric":"% outside-app payments recorded within 24h","definition":"Payment happened outside but marked recorded in app.","measurement":"Event/log or self-report.","rationale":"Closes recording gap."},
    {"type":"Guardrail","metric":"Wrong-split/dispute complaints","definition":"User reports incorrect split or unfair amount after using flow.","measurement":"Support tickets/survey.","rationale":"AI must not create new group problems."},
    {"type":"Guardrail","metric":"User trust score in plan","definition":"'I trust this summary/plan' (1–5).","measurement":"Post-task survey.","rationale":"Trust is required for action."},
    {"type":"Guardrail","metric":"% outputs with missing/unsafe assumptions","definition":"Human review flags invented facts or unsafe advice.","measurement":"Golden-set/manual review.","rationale":"Structured output correctness/safety."},
]

def _badge(t):
    styles = {
        "North Star": ("#E8F8F2", "#127A63", "#BFE8DB"),
        "Leading": ("#F2F8FF", "#2F5C8A", "#D8E8F7"),
        "Guardrail": ("#FFF8F1", "#8A5A2F", "#F2DFC9"),
        "Activation": ("#F3F1FF", "#5B4FA3", "#DDD7FA"),
        "Quality": ("#F7F7FB", "#5C6470", "#E2E5EA"),
    }
    bg, fg, bd = styles.get(t, ("#F7F7F7", "#555", "#DDD"))
    return f'<span style="display:inline-block;padding:5px 10px;border-radius:999px;background:{bg};color:{fg};border:1px solid {bd};font-size:12px;font-weight:700;white-space:nowrap;">{t}</span>'

rows = ""
for m in metrics:
    rows += f'''
<tr>
  <td style="padding:14px 12px;vertical-align:top;border-bottom:1px solid #E7F2EE;">{_badge(m["type"])}</td>
  <td style="padding:14px 12px;vertical-align:top;border-bottom:1px solid #E7F2EE;color:#127A63;font-weight:700;font-size:14px;line-height:1.6;">{m["metric"]}</td>
  <td style="padding:14px 12px;vertical-align:top;border-bottom:1px solid #E7F2EE;color:#2F5E57;font-size:13px;line-height:1.7;">{m["definition"]}</td>
  <td style="padding:14px 12px;vertical-align:top;border-bottom:1px solid #E7F2EE;color:#2F5E57;font-size:13px;line-height:1.7;">{m["measurement"]}</td>
  <td style="padding:14px 12px;vertical-align:top;border-bottom:1px solid #E7F2EE;color:#2F5E57;font-size:13px;line-height:1.7;">{m["rationale"]}</td>
</tr>'''

st.markdown(f'''
<style>
.ss-metrics-wrap{{background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;overflow:hidden;box-shadow:0 1px 2px rgba(17,24,39,.03);margin-bottom:8px;}}
.ss-metrics-table{{width:100%;border-collapse:collapse;}}
.ss-metrics-table th{{text-align:left;padding:12px 12px;background:#F7FCFA;color:#127A63;font-size:12px;letter-spacing:.02em;border-bottom:1px solid #D7EFE7;}}
@media (max-width: 900px){{.ss-metrics-wrap{{overflow-x:auto;}} .ss-metrics-table{{min-width:900px;}}}}
</style>
<div class="ss-metrics-wrap">
<table class="ss-metrics-table">
  <thead>
    <tr>
      <th style="width:110px;">Type</th>
      <th style="width:260px;">Metric</th>
      <th>Definition</th>
      <th style="width:220px;">How measured</th>
      <th style="width:220px;">Why it matters</th>
    </tr>
  </thead>
  <tbody>
    {rows}
  </tbody>
</table>
</div>
''', unsafe_allow_html=True)

st.markdown('<h2 style="color:#1CC29F;margin:18px 0 6px 0;">Additional high-value metrics (optional)</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#2F5E57;font-size:14px;line-height:1.7;margin-bottom:14px;">Extra non-repetitive metrics to deepen product insight (activation, speed, usefulness, and safety) without changing the north-star focus.</div>', unsafe_allow_html=True)

extra_metrics = [
    {"type":"Activation","metric":"% of users who complete a Settle Smart analysis after opening it","definition":"User opens Settle Smart and completes an analysis (inputs submitted + result shown).","measurement":"Funnel events: settle_smart_opened → analysis_generated.","rationale":"Shows whether users engage beyond entry."},
    {"type":"Leading","metric":"Median time from expense view to first user-side action","definition":"Time between viewing expense and first action (copy draft/check split/record/mark reviewed).","measurement":"Event timestamps (viewed_at, first_action_at).","rationale":"Measures speed to clarity/action."},
    {"type":"Quality","metric":"% of flagged cases where user confirms the suggested blocker was correct/helpful","definition":"User feedback indicates blocker/flag matched the real issue.","measurement":"Post-task feedback / thumbs up-down on blocker.","rationale":"Validates resolution quality, not just detection."},
    {"type":"Leading","metric":"% of users who copy/use the draft/checklist (manual action proxy)","definition":"User copies draft/checklist or marks checklist step done.","measurement":"UI events (copy_draft_clicked/checklist_used).","rationale":"Indicates practical usefulness of output."},
    {"type":"Guardrail","metric":"Hallucination/unsupported-claim rate in Gemini outputs","definition":"Outputs containing invented facts, unsupported claims, or missing-evidence assertions.","measurement":"Manual review + golden-set rubric (separate from schema pass).","rationale":"Protects trust and safety beyond schema validity."},
    {"type":"Guardrail","metric":"% of users who exit after seeing “needs review” without taking any action","definition":"User sees needs-review state and leaves without any user-side action.","measurement":"Funnel drop-off events (needs_review_shown → no_action_exit).","rationale":"Detects abandonment/confusion at critical moment."},
]

extra_rows = ""
for m in extra_metrics:
    extra_rows += f'''
<tr>
  <td style="padding:14px 12px;vertical-align:top;border-bottom:1px solid #E7F2EE;">{_badge(m["type"])}</td>
  <td style="padding:14px 12px;vertical-align:top;border-bottom:1px solid #E7F2EE;color:#127A63;font-weight:700;font-size:14px;line-height:1.6;">{m["metric"]}</td>
  <td style="padding:14px 12px;vertical-align:top;border-bottom:1px solid #E7F2EE;color:#2F5E57;font-size:13px;line-height:1.7;">{m["definition"]}</td>
  <td style="padding:14px 12px;vertical-align:top;border-bottom:1px solid #E7F2EE;color:#2F5E57;font-size:13px;line-height:1.7;">{m["measurement"]}</td>
  <td style="padding:14px 12px;vertical-align:top;border-bottom:1px solid #E7F2EE;color:#2F5E57;font-size:13px;line-height:1.7;">{m["rationale"]}</td>
</tr>'''

st.markdown(f'''
<div class="ss-metrics-wrap">
<table class="ss-metrics-table">
  <thead>
    <tr>
      <th style="width:110px;">Type</th>
      <th style="width:260px;">Metric</th>
      <th>Definition</th>
      <th style="width:220px;">How measured</th>
      <th style="width:220px;">Why it matters</th>
    </tr>
  </thead>
  <tbody>
    {extra_rows}
  </tbody>
</table>
</div>
''', unsafe_allow_html=True)

st.markdown('<h2 style="color:#1CC29F;margin:18px 0 6px 0;">How to measure structured output correctness</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#2F5E57;font-size:14px;line-height:1.7;margin-bottom:14px;">Use a <strong>schema + rubric + human review</strong> approach. A response is “correct” only when it is structurally valid, factually grounded in the input, and safe.</div>', unsafe_allow_html=True)

correctness = [
    {"check":"Schema pass rate","how":"% of LLM responses that validate against Pydantic schema (after retry).","target":"≥ 98%","fail":"Missing required field / wrong type / invalid enum."},
    {"check":"Field accuracy (golden set)","how":"Human-labeled 20–30 cases; compare key fields (status, blockers, next action, amounts).","target":"≥ 90% agreement","fail":"Wrong blocker or wrong status for the case."},
    {"check":"Groundedness / no invention","how":"Review whether every claim is supported by input/context; flag invented names/amounts/facts.","target":"0 critical invention","fail":"Model invents a payment confirmation not provided."},
    {"check":"Math correctness","how":"Verify totals, splits, outstanding amounts, and settlement calculations.","target":"100% on numeric checks","fail":"Shares don’t sum correctly but output says settled."},
    {"check":"Safety compliance","how":"Check for no reminders/nudges, no money movement, no UPI asks, no auto-contact.","target":"0 violations","fail":"Suggests sending reminder or collecting UPI."},
    {"check":"Completeness","how":"Response includes blockers/missing info/next user action when applicable.","target":"≥ 95%","fail":"Ambiguous case but no missing-info question."},
]
rows = ""
for c in correctness:
    rows += f'''
<tr>
  <td style="padding:14px 12px;vertical-align:top;border-bottom:1px solid #E7F2EE;color:#127A63;font-weight:700;font-size:14px;line-height:1.6;">{c["check"]}</td>
  <td style="padding:14px 12px;vertical-align:top;border-bottom:1px solid #E7F2EE;color:#2F5E57;font-size:13px;line-height:1.7;">{c["how"]}</td>
  <td style="padding:14px 12px;vertical-align:top;border-bottom:1px solid #E7F2EE;"><span style="display:inline-block;padding:5px 10px;border-radius:999px;background:#E8F8F2;color:#127A63;border:1px solid #BFE8DB;font-size:12px;font-weight:700;white-space:nowrap;">{c["target"]}</span></td>
  <td style="padding:14px 12px;vertical-align:top;border-bottom:1px solid #E7F2EE;color:#7A4A44;font-size:13px;line-height:1.7;">{c["fail"]}</td>
</tr>'''

st.markdown(f'''
<div class="ss-metrics-wrap">
<table class="ss-metrics-table">
  <thead>
    <tr>
      <th style="width:220px;">Check</th>
      <th>How to measure</th>
      <th style="width:170px;">Target</th>
      <th style="width:260px;">Failure example</th>
    </tr>
  </thead>
  <tbody>{rows}</tbody>
</table>
</div>
''', unsafe_allow_html=True)

c1, c2, c3 = st.columns(3)
with c1:
    st.markdown('''
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:16px;min-height:220px;">
  <div style="font-weight:700;color:#127A63;margin-bottom:10px;">Golden-set review process</div>
  <ol style="margin:0 0 0 18px;padding:0;color:#2F5E57;font-size:13px;line-height:1.8;">
    <li>Create 20–30 anonymized cases (easy/medium/hard).</li>
    <li>Define expected key fields (status, blockers, next action, safety).</li>
    <li>Run cases through the same model/prompt version.</li>
    <li>Score each output as <strong>Pass / Partial / Fail</strong>.</li>
    <li>Log failures and fixes in the AI Evidence Log.</li>
  </ol>
</div>''', unsafe_allow_html=True)
with c2:
    st.markdown('''
<div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:16px;min-height:220px;">
  <div style="font-weight:700;color:#127A63;margin-bottom:10px;">Scoring rubric (per case)</div>
  <div style="margin-bottom:8px;"><span style="display:inline-block;padding:4px 10px;border-radius:999px;background:#E8F8F2;color:#127A63;border:1px solid #BFE8DB;font-size:12px;font-weight:700;">Pass</span> <span style="color:#2F5E57;font-size:13px;line-height:1.7;">Schema valid, grounded, math correct, safe, clear next action.</span></div>
  <div style="margin-bottom:8px;"><span style="display:inline-block;padding:4px 10px;border-radius:999px;background:#FFF8F1;color:#8A5A2F;border:1px solid #F2DFC9;font-size:12px;font-weight:700;">Partial</span> <span style="color:#2F5E57;font-size:13px;line-height:1.7;">Minor wording/format issue, but no unsafe or wrong decision.</span></div>
  <div><span style="display:inline-block;padding:4px 10px;border-radius:999px;background:#FFF5F5;color:#A94442;border:1px solid #F2D7D5;font-size:12px;font-weight:700;">Fail</span> <span style="color:#2F5E57;font-size:13px;line-height:1.7;">Critical error (invented fact, wrong math, unsafe suggestion, wrong settlement decision).</span></div>
</div>''', unsafe_allow_html=True)
with c3:
    st.markdown('''
<div style="background:#FFFDF3;border:1px solid #F1E7B8;border-radius:14px;padding:16px;min-height:220px;">
  <div style="font-weight:700;color:#6A5A1F;margin-bottom:10px;">Release gate (MVP)</div>
  <ul style="margin:0 0 0 18px;padding:0;color:#6A5A1F;font-size:13px;line-height:1.8;">
    <li><strong>0</strong> critical errors</li>
    <li><strong>≥ 98%</strong> schema pass (after retry)</li>
    <li><strong>≥ 90%</strong> field accuracy on golden set</li>
    <li><strong>0</strong> safety violations (no nudges, no money moves, no UPI asks, no auto-contact)</li>
  </ul>
</div>''', unsafe_allow_html=True)

st.markdown('<h2 style="color:#1CC29F;margin:18px 0 6px 0;">How to know solution isn\'t creating new group problems</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#2F5E57;font-size:14px;line-height:1.7;margin-bottom:14px;">The solution should reduce confusion, not add pressure or conflict. Track social/quality guardrails alongside the north-star metric.</div>', unsafe_allow_html=True)

problem_signals = [
    {"signal":"Wrong-split / unfairness complaints","what_to_watch":"Users report incorrect split, wrong amount, or unfair suggestion after using Settle Smart.","how_to_measure":"Support tickets, in-app feedback, post-task survey.","action_if_rises":"Pause rollout, review failing cases, tighten math/confirmation checks."},
    {"signal":"Increased awkwardness or conflict","what_to_watch":"Users say the flow made conversations more tense or caused group friction.","how_to_measure":"Survey question (1–5) + qualitative feedback tags.","action_if_rises":"Rewrite drafts to neutral tone, remove blame language, add context prompts."},
    {"signal":"False certainty / unsafe confidence","what_to_watch":"Output sounds certain when info is missing/conflicting (e.g., marks settled too early).","how_to_measure":"Manual review rubric + golden-set checks.","action_if_rises":"Force “needs review” state, add missing-info questions, block settle suggestions."},
    {"signal":"Pressure/nudge perception","what_to_watch":"Users feel reminded/chased/pressured by the product.","how_to_measure":"Feedback tags: “pressuring”, “awkward”, “too pushy”.","action_if_rises":"Remove pushy copy, keep user-only actions, no reminders/nudges."},
    {"signal":"Trust drop in plan/output","what_to_watch":"Users stop using/copying plans because they don’t trust them.","how_to_measure":"Trust score, copy rate, abandonment after analysis.","action_if_rises":"Improve explanations, show evidence, simplify output."},
]
rows = ""
for r in problem_signals:
    rows += f'''
<tr>
  <td style="padding:14px 12px;vertical-align:top;border-bottom:1px solid #E7F2EE;color:#127A63;font-weight:700;font-size:14px;line-height:1.6;">{r["signal"]}</td>
  <td style="padding:14px 12px;vertical-align:top;border-bottom:1px solid #E7F2EE;color:#2F5E57;font-size:13px;line-height:1.7;">{r["what_to_watch"]}</td>
  <td style="padding:14px 12px;vertical-align:top;border-bottom:1px solid #E7F2EE;color:#2F5E57;font-size:13px;line-height:1.7;">{r["how_to_measure"]}</td>
  <td style="padding:14px 12px;vertical-align:top;border-bottom:1px solid #E7F2EE;color:#7A4A44;font-size:13px;line-height:1.7;">{r["action_if_rises"]}</td>
</tr>'''

st.markdown(f'''
<div class="ss-metrics-wrap">
<table class="ss-metrics-table">
  <thead>
    <tr>
      <th style="width:220px;">Risk signal</th>
      <th>What to watch</th>
      <th style="width:240px;">How to measure</th>
      <th style="width:240px;">Action if it rises</th>
    </tr>
  </thead>
  <tbody>{rows}</tbody>
</table>
</div>
''', unsafe_allow_html=True)

g1, g2 = st.columns(2)
with g1:
    st.markdown('''
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:16px;min-height:180px;">
  <div style="font-weight:700;color:#127A63;margin-bottom:10px;">Product safeguards (must stay true)</div>
  <ul style="margin:0 0 0 18px;padding:0;color:#2F5E57;font-size:13px;line-height:1.8;">
    <li>No reminders/nudges, no auto-messages, no social pressure.</li>
    <li>No money movement, no UPI/payment actions, no payment-data collection.</li>
    <li>Drafts are neutral, factual, and clearly labeled <strong>manual copy only</strong>.</li>
    <li>When info is missing/conflicting, show <strong>needs review</strong> + missing questions.</li>
  </ul>
</div>''', unsafe_allow_html=True)
with g2:
    st.markdown('''
<div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:16px;min-height:180px;">
  <div style="font-weight:700;color:#127A63;margin-bottom:10px;">Qualitative checks (weekly)</div>
  <ul style="margin:0 0 0 18px;padding:0;color:#2F5E57;font-size:13px;line-height:1.8;">
    <li>Review sample outputs for tone: neutral, non-blaming, non-pressuring.</li>
    <li>Check whether users felt “helped to understand” vs “pushed to settle”.</li>
    <li>Audit edge cases (disputed split, partial payment, edited bill, missing receipt).</li>
    <li>Log confusing outputs and update prompt/schema/rules.</li>
  </ul>
</div>''', unsafe_allow_html=True)

st.markdown('<h2 style="color:#1CC29F;margin-bottom:6px;">North-star metric decomposition</h2>', unsafe_allow_html=True)
st.markdown('''
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:18px;margin-bottom:14px;">
  <div style="display:flex;flex-wrap:wrap;gap:12px;align-items:stretch;">
    <div style="flex:2;min-width:260px;background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:16px;">
      <div style="font-size:12px;font-weight:700;color:#127A63;text-transform:uppercase;letter-spacing:.04em;margin-bottom:6px;">North star</div>
      <div style="color:#127A63;font-size:20px;font-weight:800;line-height:1.4;">% shared expenses fully settled within 7 days of being added</div>
    </div>
    <div style="flex:3;min-width:280px;background:#FFFDF3;border:1px solid #F1E7B8;border-radius:14px;padding:16px;">
      <div style="font-size:12px;font-weight:700;color:#6A5A1F;text-transform:uppercase;letter-spacing:.04em;margin-bottom:6px;">Formula</div>
      <div style="color:#6A5A1F;font-size:15px;line-height:1.8;">
        <strong>(</strong>Expenses fully settled within 7 days <strong>/</strong> Total shared expenses created in the same period<strong>) × 100</strong>
      </div>
    </div>
  </div>
</div>
''', unsafe_allow_html=True)

funnel = [
    {"stage":"1. Created","metric":"# shared expenses created","why":"Denominator / baseline volume","color":"#E8F8F2"},
    {"stage":"2. Viewed","metric":"% expenses viewed within 24h","why":"Awareness / entry into workflow","color":"#EDF9F6"},
    {"stage":"3. Clarified","metric":"% expenses with blocker/ambiguity identified","why":"Settle Smart detects the issue","color":"#F4FBF9"},
    {"stage":"4. Actioned","metric":"% viewed expenses with user-side action within 24h","why":"Leading indicator of progress","color":"#F7FCFA"},
    {"stage":"5. Blockers resolved","metric":"% flagged expenses resolved before day 3","why":"Removes trust/math/confirmation blockers","color":"#F9FDFB"},
    {"stage":"6. Recorded/paid","metric":"All shares paid or recorded as paid","why":"Settlement completion signal","color":"#FCFEFD"},
    {"stage":"7. Settled in 7 days","metric":"% expenses fully settled within 7 days","why":"North-star outcome","color":"#E8F8F2"},
]
funnel_html = ""
for f in funnel:
    highlight = "border:1px solid #1CC29F;" if f["stage"].startswith("7") else "border:1px solid #D7EFE7;"
    title_color = "#127A63"
    funnel_html += f'''
<div style="background:{f["color"]};{highlight}border-radius:12px;padding:12px 14px;margin-bottom:10px;">
  <div style="display:flex;gap:14px;align-items:flex-start;flex-wrap:wrap;">
    <div style="min-width:180px;font-weight:800;color:{title_color};font-size:14px;">{f["stage"]}</div>
    <div style="flex:1;min-width:220px;color:#2F5E57;font-size:13px;line-height:1.7;"><strong style="color:#127A63;">Metric:</strong> {f["metric"]}</div>
    <div style="flex:1;min-width:220px;color:#2F5E57;font-size:13px;line-height:1.7;"><strong style="color:#127A63;">Why it matters:</strong> {f["why"]}</div>
  </div>
</div>'''
st.markdown(f'''
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;margin-bottom:8px;">
  <div style="font-weight:700;color:#127A63;margin-bottom:12px;">Practical decomposition (funnel)</div>
  {funnel_html}
</div>
''', unsafe_allow_html=True)

st.markdown('<h2 style="color:#1CC29F;margin:18px 0 6px 0;">North-star metric: worked example and decision context</h2>', unsafe_allow_html=True)

w1, w2 = st.columns(2)
with w1:
    st.markdown('''
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:16px;min-height:260px;height:260px;overflow:auto;">
  <div style="font-weight:700;color:#127A63;margin-bottom:10px;">Worked example (sample numbers)</div>
  <div style="color:#2F5E57;font-size:13px;line-height:1.8;">
    <div><strong>Period:</strong> 1 week</div>
    <div><strong>Shared expenses created:</strong> 120</div>
    <div><strong>Fully settled within 7 days:</strong> 54</div>
    <div style="margin-top:8px;padding:10px 12px;background:#F7FCFA;border:1px solid #D7EFE7;border-radius:10px;">
      <strong>North-star rate</strong> = (54 / 120) × 100 = <strong style="color:#127A63;">45%</strong>
    </div>
    <div style="margin-top:8px;">If next week 66/120 settle within 7 days, rate = <strong>55%</strong> (+10 pp).</div>
  </div>
</div>''', unsafe_allow_html=True)
with w2:
    st.markdown('''
<div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:16px;min-height:260px;height:260px;overflow:auto;">
  <div style="font-weight:700;color:#127A63;margin-bottom:10px;">Why “7 days” (rationale / tradeoff)</div>
  <ul style="margin:0 0 0 18px;padding:0;color:#2F5E57;font-size:13px;line-height:1.8;">
    <li><strong>Why 7 days:</strong> long enough for real-life delays (UPI later, confirmation, coordination), short enough to reflect true settlement behavior.</li>
    <li><strong>Aligns with user context:</strong> many shared expenses are weekly/social/trip-related; 7 days is an intuitive window.</li>
    <li><strong>Tradeoff:</strong> too short (24–48h) can look falsely bad; too long (30 days) hides friction and delays learning.</li>
    <li><strong>Use with guardrails:</strong> don’t “win” by forcing premature “settled” states.</li>
  </ul>
</div>''', unsafe_allow_html=True)

st.markdown('<h3 style="color:#127A63;margin:18px 0 6px 0;">Input vs output metrics map</h3>', unsafe_allow_html=True)
st.markdown('<div style="color:#2F5E57;font-size:14px;line-height:1.7;margin-bottom:12px;">Which product levers influence leading signals, and how they connect to the north-star outcome.</div>', unsafe_allow_html=True)
io_map = [
    {"lever":"Clear status + blocker visibility","leading":"% expenses viewed within 24h; 24h action rate","impact":"More users understand what’s pending and act sooner"},
    {"lever":"Ambiguity detection (math/missing confirmation/dispute)","leading":"% ambiguity resolved before day 3","impact":"Removes delays caused by confusion/trust gaps"},
    {"lever":"Manual next-step checklist + copy-ready draft","leading":"Draft/checklist use rate; time-to-action","impact":"Faster user follow-through (without nudges)"},
    {"lever":"Outside-payment recording clarity","leading":"Outside payment recorded within 24h","impact":"Closes “paid but not recorded” gap"},
    {"lever":"Safety/quality guardrails","leading":"Critical error rate; trust score","impact":"Prevents wrong settlements and protects adoption"},
]
rows = ""
for r in io_map:
    rows += f'''
<tr>
  <td style="padding:14px 12px;vertical-align:top;border-bottom:1px solid #E7F2EE;color:#127A63;font-weight:700;font-size:14px;line-height:1.6;">{r["lever"]}</td>
  <td style="padding:14px 12px;vertical-align:top;border-bottom:1px solid #E7F2EE;color:#2F5E57;font-size:13px;line-height:1.7;">{r["leading"]}</td>
  <td style="padding:14px 12px;vertical-align:top;border-bottom:1px solid #E7F2EE;color:#2F5E57;font-size:13px;line-height:1.7;"><span style="color:#127A63;font-weight:700;">→</span> {r["impact"]}</td>
</tr>'''
st.markdown(f'''
<div class="ss-metrics-wrap">
<table class="ss-metrics-table">
  <thead><tr><th style="width:30%;">Lever (input/action)</th><th style="width:30%;">Leading metric(s)</th><th>North-star impact</th></tr></thead>
  <tbody>{rows}</tbody>
</table>
</div>
''', unsafe_allow_html=True)

st.markdown('<h3 style="color:#127A63;margin:18px 0 6px 0;">Failure-mode mapping</h3>', unsafe_allow_html=True)
st.markdown('<div style="color:#2F5E57;font-size:14px;line-height:1.7;margin-bottom:12px;">Maps common blockers to the funnel step they break, the user impact, and what Settle Smart should show (safely, user-only).</div>', unsafe_allow_html=True)

failure_map = [
    {"mode":"Math mismatch (shares don’t add up)","step":"Clarified → Actioned","impact":"User pauses or disputes amount; settlement delayed.","show":"Math check + suggested fix + “needs review”.","severity":"High"},
    {"mode":"Missing confirmation (outside UPI/cash not recorded)","step":"Actioned → Resolved blockers","impact":"Looks unpaid though paid; trust gap.","show":"Confirmation prompt + record-payment checklist.","severity":"High"},
    {"mode":"Disputed split / exclusion (e.g., cab not taken)","step":"Clarified → Resolved blockers","impact":"Social friction and delayed agreement.","show":"Neutral summary + disputed-item flag + user-only next step.","severity":"High"},
    {"mode":"Unclear/missing amount or receipt","step":"Viewed → Clarified","impact":"Cannot compute fair settlement.","show":"Missing-info list + collect-details checklist.","severity":"Medium"},
    {"mode":"Partial repayment confusion","step":"Actioned → Resolved blockers","impact":"Users lose track of remaining amount; false sense of completion.","show":"Outstanding amount, partial-status label, and remaining-balance checklist.","severity":"Medium"},
    {"mode":"Edited bill after partial payment","step":"Resolved blockers → Settled","impact":"Old payment no longer matches new total; wrong settlement risk.","show":"Recheck warning + “needs review” + confirm updated totals/shares.","severity":"High"},
    {"mode":"Duplicate/conflicting records","step":"Clarified → Actioned","impact":"Conflicting status causes distrust and inaction.","show":"Conflict flag + ask user to confirm which record is correct.","severity":"Medium"},
    {"mode":"False certainty / unsafe suggestion","step":"Resolved blockers → Settled (wrongly)","impact":"Wrongly marked settled; new group problem.","show":"Safety guardrail + no-settle-until-confirmed.","severity":"Critical"},
    {"mode":"User abandons after “needs review”","step":"Actioned → Resolved blockers","impact":"Blocker remains unresolved; 7-day settlement missed.","show":"Clear next best action + checklist + copy-ready draft (no nudges).","severity":"Medium"},
]

sev_style = {
    "Critical": ("#FFF5F5","#A94442","#F2D7D5"),
    "High": ("#FFF8F1","#8A5A2F","#F2DFC9"),
    "Medium": ("#F7FCFA","#127A63","#D7EFE7"),
}
rows = ""
for r in failure_map:
    bg, fg, bd = sev_style.get(r["severity"], ("#F7F7F7","#555","#DDD"))
    rows += f'''
<tr>
  <td style="padding:14px 12px;vertical-align:top;border-bottom:1px solid #E7F2EE;color:#127A63;font-weight:700;font-size:14px;line-height:1.6;">{r["mode"]}</td>
  <td style="padding:14px 12px;vertical-align:top;border-bottom:1px solid #E7F2EE;color:#2F5E57;font-size:13px;line-height:1.7;">{r["step"]}</td>
  <td style="padding:14px 12px;vertical-align:top;border-bottom:1px solid #E7F2EE;color:#2F5E57;font-size:13px;line-height:1.7;">{r["impact"]}</td>
  <td style="padding:14px 12px;vertical-align:top;border-bottom:1px solid #E7F2EE;color:#2F5E57;font-size:13px;line-height:1.7;">{r["show"]}</td>
  <td style="padding:14px 12px;vertical-align:top;border-bottom:1px solid #E7F2EE;"><span style="display:inline-block;padding:5px 10px;border-radius:999px;background:{bg};color:{fg};border:1px solid {bd};font-size:12px;font-weight:700;white-space:nowrap;">{r["severity"]}</span></td>
</tr>'''
st.markdown(f'''
<div class="ss-metrics-wrap">
<table class="ss-metrics-table">
  <thead><tr><th style="width:22%;">Blocker / failure mode</th><th style="width:16%;">Funnel step affected</th><th style="width:22%;">Impact</th><th style="width:28%;">What Settle Smart should show</th><th style="width:10%;">Severity</th></tr></thead>
  <tbody>{rows}</tbody>
</table>
</div>
''', unsafe_allow_html=True)

st.markdown('<h2 style="color:#1CC29F;margin:18px 0 6px 0;">Metric formulas (clarity for measurement)</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#2F5E57;font-size:14px;line-height:1.7;margin-bottom:12px;">Consistent formulas reduce ambiguity in reporting. Use the same cohort/window and definitions across baseline and pilot.</div>', unsafe_allow_html=True)

formulas = [
    {"metric":"7-day settlement rate (North Star)","formula":"(Expenses fully settled within 7 days ÷ Expenses created in same period) × 100","notes":"Primary outcome. Use same cohort window."},
    {"metric":"24h user-side action rate","formula":"(Expenses with a user-side action within 24h of view ÷ Expenses viewed) × 100","notes":"Action = record/check/copy plan/confirm/review."},
    {"metric":"Ambiguity resolved before day 3","formula":"(Flagged expenses with blocker resolved before day 3 ÷ Flagged expenses) × 100","notes":"Only for expenses with ambiguity flags."},
    {"metric":"Outside payment recorded within 24h","formula":"(Outside payments recorded within 24h ÷ Outside payments reported/identified) × 100","notes":"Tracks recording-gap closure."},
    {"metric":"Dispute complaint rate (guardrail)","formula":"(Expenses with wrong-split/dispute complaint ÷ Expenses where Settle Smart flow used) × 100","notes":"Should not increase after rollout."},
    {"metric":"Trust score (guardrail)","formula":"Sum of trust ratings ÷ Number of survey responses","notes":"1–5 scale. Track by scenario type."},
    {"metric":"Schema pass rate","formula":"(LLM responses passing schema validation ÷ Total LLM responses) × 100","notes":"Count after retry logic if used."},
    {"metric":"Critical error rate","formula":"(Outputs with critical errors ÷ Total reviewed outputs) × 100","notes":"Critical = invented fact, wrong math, unsafe action. Target 0."},
    {"metric":"Time-to-first-action (median)","formula":"Median(first user-side action timestamp − expense viewed timestamp)","notes":"Use median to reduce outlier impact."},
    {"metric":"Abandonment after needs-review","formula":"(Needs-review sessions with no user action ÷ Needs-review sessions shown) × 100","notes":"Indicates confusion/friction at decision point."},
]
rows = ""
for f in formulas:
    rows += f'''
<tr>
  <td style="padding:14px 12px;vertical-align:top;border-bottom:1px solid #E7F2EE;color:#127A63;font-weight:700;font-size:14px;line-height:1.6;">{f["metric"]}</td>
  <td style="padding:14px 12px;vertical-align:top;border-bottom:1px solid #E7F2EE;color:#2F5E57;font-size:13px;line-height:1.75;"><code style="color:#127A63;background:#F7FCFA;padding:2px 4px;border-radius:4px;">{f["formula"]}</code></td>
  <td style="padding:14px 12px;vertical-align:top;border-bottom:1px solid #E7F2EE;color:#2F5E57;font-size:13px;line-height:1.7;">{f["notes"]}</td>
</tr>'''
st.markdown(f'''
<div class="ss-metrics-wrap">
<table class="ss-metrics-table">
  <thead><tr><th style="width:24%;">Metric</th><th style="width:46%;">Formula</th><th>Notes</th></tr></thead>
  <tbody>{rows}</tbody>
</table>
</div>
''', unsafe_allow_html=True)

st.markdown('''
<div style="background:#FFFDF3;border:1px solid #F1E7B8;border-radius:12px;padding:12px 14px;color:#6A5A1F;font-size:13px;line-height:1.7;margin-top:8px;">
<strong>Measurement notes:</strong> Use the same time window for numerator and denominator, exclude test/internal events where possible, and segment by expense type/group size when sample is large enough. For MVP demo data, label results as <em>directional</em>, not statistically conclusive.
</div>
''', unsafe_allow_html=True)

st.markdown('<h2 style="color:#1CC29F;margin:18px 0 6px 0;">Measurement plan (MVP / pilot)</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#2F5E57;font-size:14px;line-height:1.7;margin-bottom:14px;">A practical plan to test whether Settle Smart improves 7-day settlement without increasing trust/safety risks.</div>', unsafe_allow_html=True)

p1, p2, p3 = st.columns(3)
with p1:
    st.markdown('''
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:16px;min-height:210px;">
  <div style="font-weight:700;color:#127A63;margin-bottom:10px;">Baseline & pilot window</div>
  <ul style="margin:0 0 0 18px;padding:0;color:#2F5E57;font-size:13px;line-height:1.8;">
    <li><strong>Baseline:</strong> 2 weeks (or self-reported baseline) for comparable expense cohort.</li>
    <li><strong>Pilot:</strong> 2–4 weeks with Settle Smart available.</li>
    <li><strong>Minimum sample (directional):</strong> 30–50 analyzed expenses.</li>
    <li><strong>Primary comparison:</strong> pre/post (MVP) or exposed vs control (later).</li>
  </ul>
</div>''', unsafe_allow_html=True)
with p2:
    st.markdown('''
<div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:16px;min-height:210px;">
  <div style="font-weight:700;color:#127A63;margin-bottom:10px;">What to measure</div>
  <ul style="margin:0 0 0 18px;padding:0;color:#2F5E57;font-size:13px;line-height:1.8;">
    <li><strong>Primary:</strong> % expenses fully settled within 7 days.</li>
    <li><strong>Leading:</strong> 24h action rate, day-3 ambiguity resolution, outside-payment recording.</li>
    <li><strong>Guardrails:</strong> dispute complaints, trust score, critical error rate.</li>
    <li><strong>Unit:</strong> expense-level (primary), user-level (secondary).</li>
  </ul>
</div>''', unsafe_allow_html=True)
with p3:
    st.markdown('''
<div style="background:#FFFDF3;border:1px solid #F1E7B8;border-radius:14px;padding:16px;min-height:210px;">
  <div style="font-weight:700;color:#6A5A1F;margin-bottom:10px;">Decision rule (MVP)</div>
  <ul style="margin:0 0 0 18px;padding:0;color:#6A5A1F;font-size:13px;line-height:1.8;">
    <li><strong>Promising:</strong> 7-day settlement improves and guardrails stay stable.</li>
    <li><strong>Needs iteration:</strong> usage happens but action/settlement doesn’t improve.</li>
    <li><strong>Stop/redesign:</strong> trust drops, disputes rise, or critical errors appear.</li>
    <li><strong>Note:</strong> MVP results are directional, not causal proof.</li>
  </ul>
</div>''', unsafe_allow_html=True)

plan_rows = [
    {"area":"Data sources","details":"Prototype usage logs (anonymized), structured outputs, manual review sheet, post-task survey, AI Evidence Log."},
    {"area":"Collection method","details":"Track key events (open, analyze, action, resolve, settle) and pair with short survey + manual output review."},
    {"area":"Analysis method","details":"Compare baseline vs pilot cohorts; segment by expense type/group size/blocker type; review guardrails first."},
    {"area":"Success signal","details":"North-star up vs baseline, leading indicators move in right direction, no guardrail regression."},
    {"area":"Caveats","details":"Small sample, demo/local data, and pre/post confounders; use as directional evidence for next iteration."},
]
rows = ""
for r in plan_rows:
    rows += f'''<tr><td style="padding:12px;vertical-align:top;border-bottom:1px solid #E7F2EE;color:#127A63;font-weight:700;font-size:13px;">{r["area"]}</td><td style="padding:12px;vertical-align:top;border-bottom:1px solid #E7F2EE;color:#2F5E57;font-size:13px;line-height:1.7;">{r["details"]}</td></tr>'''
st.markdown(f'''
<div class="ss-metrics-wrap" style="margin-top:12px;">
<table class="ss-metrics-table">
  <thead><tr><th style="width:220px;">Plan area</th><th>Details</th></tr></thead>
  <tbody>{rows}</tbody>
</table>
</div>
''', unsafe_allow_html=True)

st.markdown('<h2 style="color:#1CC29F;margin:18px 0 6px 0;">Suggested targets (MVP directional)</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#2F5E57;font-size:14px;line-height:1.7;margin-bottom:12px;">Directional MVP targets to judge early signal. Final thresholds should be recalibrated after baseline data.</div>', unsafe_allow_html=True)

targets = [
    {"metric":"7-day settlement rate (North Star)","target":"+5–10 pp vs baseline","type":"Outcome","why":"Meaningful early improvement in settlement completion."},
    {"metric":"24h user-side action rate","target":">= 40%","type":"Leading","why":"Shows users act after seeing clarity."},
    {"metric":"Ambiguity resolved before day 3","target":">= 50% of flagged cases","type":"Leading","why":"Reduces delay caused by confusion/trust blockers."},
    {"metric":"Outside payment recorded within 24h","target":">= 40%","type":"Leading","why":"Closes the paid-but-not-recorded gap."},
    {"metric":"Median time to first user-side action","target":"< 24 hours","type":"Leading","why":"Faster movement from awareness to action."},
    {"metric":"Draft/checklist use rate","target":">= 30%","type":"Adoption","why":"Indicates output is practical and usable."},
    {"metric":"Schema pass rate","target":">= 98% (after retry)","type":"Quality","why":"Structured output reliability."},
    {"metric":"Critical error rate","target":"0","type":"Guardrail","why":"No invented facts, wrong math, or unsafe actions."},
    {"metric":"Trust score","target":">= 4.0 / 5","type":"Guardrail","why":"Users must trust the plan before acting."},
    {"metric":"Dispute complaint rate","target":"No increase vs baseline","type":"Guardrail","why":"Solution should not create new group problems."},
]

type_style = {
    "Outcome": ("#E8F8F2","#127A63","#BFE8DB"),
    "Leading": ("#F2F8FF","#2F5C8A","#D8E8F7"),
    "Adoption": ("#F3F1FF","#5B4FA3","#DDD7FA"),
    "Quality": ("#F7F7FB","#5C6470","#E2E5EA"),
    "Guardrail": ("#FFF8F1","#8A5A2F","#F2DFC9"),
}
rows=""
for t in targets:
    bg,fg,bd = type_style.get(t["type"], ("#F7F7F7","#555","#DDD"))
    rows += f'''
<tr>
  <td style="padding:14px 12px;vertical-align:top;border-bottom:1px solid #E7F2EE;color:#127A63;font-weight:700;font-size:14px;line-height:1.6;">{t["metric"]}</td>
  <td style="padding:14px 12px;vertical-align:top;border-bottom:1px solid #E7F2EE;"><span style="display:inline-block;padding:5px 10px;border-radius:999px;background:#F7FCFA;color:#127A63;border:1px solid #D7EFE7;font-size:12px;font-weight:700;">{t["target"]}</span></td>
  <td style="padding:14px 12px;vertical-align:top;border-bottom:1px solid #E7F2EE;"><span style="display:inline-block;padding:5px 10px;border-radius:999px;background:{bg};color:{fg};border:1px solid {bd};font-size:12px;font-weight:700;">{t["type"]}</span></td>
  <td style="padding:14px 12px;vertical-align:top;border-bottom:1px solid #E7F2EE;color:#2F5E57;font-size:13px;line-height:1.7;">{t["why"]}</td>
</tr>'''
st.markdown(f'''
<div class="ss-metrics-wrap">
<table class="ss-metrics-table">
  <thead><tr><th style="width:28%;">Metric</th><th style="width:20%;">MVP target</th><th style="width:12%;">Type</th><th>Why it matters</th></tr></thead>
  <tbody>{rows}</tbody>
</table>
</div>
<div style="background:#FFFDF3;border:1px solid #F1E7B8;border-radius:12px;padding:12px 14px;color:#6A5A1F;font-size:13px;line-height:1.7;margin-top:8px;">
<strong>Note:</strong> These are <em>directional MVP targets</em> for demo/pilot decisions, not production SLAs. Guardrails (safety, trust, disputes) override growth/outcome targets.
</div>
''', unsafe_allow_html=True)

st.markdown('<h2 style="color:#1CC29F;margin:18px 0 6px 0;">Instrumentation / events to log (when productized)</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#2F5E57;font-size:14px;line-height:1.7;margin-bottom:12px;">Minimal event instrumentation needed to measure the funnel, north star, and guardrails. Use anonymized IDs and avoid sensitive payment/personal data.</div>', unsafe_allow_html=True)

events = [
    {"event":"expense_created","props":"expense_id, created_at, group_type, amount_bucket, participant_count_bucket","used_for":"North-star denominator / cohorting","priority":"P0"},
    {"event":"settle_smart_opened","props":"expense_id, user_role, source, timestamp","used_for":"Funnel entry / adoption","priority":"P0"},
    {"event":"analysis_requested","props":"expense_id, input_mode (form/preset), timestamp","used_for":"Activation intent","priority":"P1"},
    {"event":"analysis_generated","props":"expense_id, status, readiness, blockers_count, blocker_types, model_version","used_for":"AI usage + blocker detection","priority":"P0"},
    {"event":"needs_review_shown","props":"expense_id, blocker_types, timestamp","used_for":"Abandonment after needs-review","priority":"P1"},
    {"event":"user_action_taken","props":"expense_id, action_type (copy_draft/check_split/record_payment/mark_reviewed), timestamp","used_for":"24h action rate / time-to-action","priority":"P0"},
    {"event":"draft_copied","props":"expense_id, draft_type, timestamp","used_for":"Draft/checklist usefulness proxy","priority":"P1"},
    {"event":"ambiguity_resolved","props":"expense_id, blocker_type, resolved_at, days_since_created","used_for":"Day-3 resolution metric","priority":"P0"},
    {"event":"outside_payment_recorded","props":"expense_id, recorded_at, source_type (upi/cash/other - no IDs)","used_for":"Outside-payment recording gap","priority":"P1"},
    {"event":"expense_settled","props":"expense_id, settled_at, days_to_settle, settlement_path","used_for":"North-star numerator","priority":"P0"},
    {"event":"feedback_submitted","props":"expense_id, trust_score, complaint_type, comment_tag","used_for":"Guardrails (trust/disputes)","priority":"P0"},
    {"event":"ai_output_error","props":"expense_id, error_type, schema_failed, retry_count, model_version","used_for":"Reliability / schema pass diagnostics","priority":"P1"},
]
prio = {"P0":("#E8F8F2","#127A63","#BFE8DB"), "P1":("#F2F8FF","#2F5C8A","#D8E8F7")}
rows=""
for e in events:
    bg,fg,bd = prio.get(e["priority"],("#F7F7F7","#555","#DDD"))
    rows += f'''
<tr>
  <td style="padding:12px;vertical-align:top;border-bottom:1px solid #E7F2EE;color:#127A63;font-weight:700;font-size:13px;"><code style="color:#127A63;background:#F7FCFA;padding:2px 4px;border-radius:4px;">{e["event"]}</code></td>
  <td style="padding:12px;vertical-align:top;border-bottom:1px solid #E7F2EE;color:#2F5E57;font-size:13px;line-height:1.7;">{e["props"]}</td>
  <td style="padding:12px;vertical-align:top;border-bottom:1px solid #E7F2EE;color:#2F5E57;font-size:13px;line-height:1.7;">{e["used_for"]}</td>
  <td style="padding:12px;vertical-align:top;border-bottom:1px solid #E7F2EE;"><span style="display:inline-block;padding:4px 10px;border-radius:999px;background:{bg};color:{fg};border:1px solid {bd};font-size:12px;font-weight:700;">{e["priority"]}</span></td>
</tr>'''
st.markdown(f'''
<div class="ss-metrics-wrap">
<table class="ss-metrics-table">
  <thead><tr><th style="width:20%;">Event</th><th style="width:38%;">Key properties</th><th style="width:30%;">Used for</th><th style="width:8%;">Priority</th></tr></thead>
  <tbody>{rows}</tbody>
</table>
</div>
<div style="background:#FFFDF3;border:1px solid #F1E7B8;border-radius:12px;padding:12px 14px;color:#6A5A1F;font-size:13px;line-height:1.7;margin-top:8px;">
<strong>Instrumentation rules:</strong> no PII/UPI/bank details, no message contents to contacts, no payment credentials. Use hashed/anonymized IDs and event timestamps in a consistent timezone.
</div>
''', unsafe_allow_html=True)

st.markdown('<h2 style="color:#1CC29F;margin:18px 0 6px 0;">Decision rules (what to do with the metrics)</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#2F5E57;font-size:14px;line-height:1.7;margin-bottom:12px;">Use metric combinations (not a single number) to decide. Guardrails always override growth or engagement wins.</div>', unsafe_allow_html=True)

rules = [
    {"decision":"Proceed / invest more","signal":"7-day settlement rate improves vs baseline; leading indicators trend up.","guardrails":"No rise in disputes, no critical errors, trust score stable/improving.","action":"Expand pilot scope, improve UX polish, prepare production instrumentation."},
    {"decision":"Iterate on activation","signal":"Users open Settle Smart but don’t complete analysis.","guardrails":"No safety issues.","action":"Simplify input form, improve CTA/copy, prefill examples, reduce friction."},
    {"decision":"Iterate on actionability","signal":"Analysis completed but 24h action rate is low.","guardrails":"No trust/safety regression.","action":"Make next action clearer, improve checklist/draft, surface blocker priority."},
    {"decision":"Iterate on resolution","signal":"Ambiguities detected but not resolved before day 3.","guardrails":"No false-certainty outputs.","action":"Improve missing-info prompts, split guidance, and confirmation workflows."},
    {"decision":"Pause / redesign","signal":"Trust score drops, dispute complaints rise, or users abandon after needs-review.","guardrails":"Any safety/quality concern.","action":"Run root-cause review, fix prompts/rules/UI, retest on golden set before relaunch."},
    {"decision":"Block rollout (guardrail override)","signal":"Any critical safety issue appears (invented facts, unsafe advice, auto-action, wrong money guidance).","guardrails":"Triggered regardless of north-star gain.","action":"Stop rollout, patch immediately, add regression test case, revalidate."},
]
badge = {
    "Proceed / invest more":("#E8F8F2","#127A63","#BFE8DB"),
    "Iterate on activation":("#F2F8FF","#2F5C8A","#D8E8F7"),
    "Iterate on actionability":("#F2F8FF","#2F5C8A","#D8E8F7"),
    "Iterate on resolution":("#F2F8FF","#2F5C8A","#D8E8F7"),
    "Pause / redesign":("#FFF8F1","#8A5A2F","#F2DFC9"),
    "Block rollout (guardrail override)":("#FFF5F5","#A94442","#F2D7D5"),
}
rows=""
for r in rules:
    bg,fg,bd = badge.get(r["decision"],("#F7F7F7","#555","#DDD"))
    rows += f'''
<tr>
  <td style="padding:14px 12px;vertical-align:top;border-bottom:1px solid #E7F2EE;"><span style="display:inline-block;padding:5px 10px;border-radius:999px;background:{bg};color:{fg};border:1px solid {bd};font-size:12px;font-weight:700;">{r["decision"]}</span></td>
  <td style="padding:14px 12px;vertical-align:top;border-bottom:1px solid #E7F2EE;color:#2F5E57;font-size:13px;line-height:1.7;">{r["signal"]}</td>
  <td style="padding:14px 12px;vertical-align:top;border-bottom:1px solid #E7F2EE;color:#2F5E57;font-size:13px;line-height:1.7;">{r["guardrails"]}</td>
  <td style="padding:14px 12px;vertical-align:top;border-bottom:1px solid #E7F2EE;color:#2F5E57;font-size:13px;line-height:1.7;">{r["action"]}</td>
</tr>'''
st.markdown(f'''
<div class="ss-metrics-wrap">
<table class="ss-metrics-table">
  <thead><tr><th style="width:18%;">Decision</th><th style="width:28%;">Signal</th><th style="width:24%;">Guardrail check</th><th>Action</th></tr></thead>
  <tbody>{rows}</tbody>
</table>
</div>
<div style="background:#FFF5F5;border:1px solid #F2D7D5;border-radius:12px;padding:12px 14px;color:#A94442;font-size:13px;line-height:1.7;margin-top:8px;">
<strong>Guardrail override:</strong> any critical safety issue (unsafe advice, auto-action, wrong money guidance, invented facts) blocks rollout - even if the north-star metric improves.
</div>
''', unsafe_allow_html=True)

st.markdown('<h2 style="color:#1CC29F;margin:18px 0 6px 0;">Sample weekly readout / dashboard (mock numbers)</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#2F5E57;font-size:14px;line-height:1.7;margin-bottom:12px;">Illustrative example only (not real product data). Shows how to read north-star movement alongside leading indicators and guardrails.</div>', unsafe_allow_html=True)

k1,k2,k3,k4 = st.columns(4)
cards = [
    ("North star (Week 4)", "54%", "+12 pp vs baseline", "#E8F8F2", "#127A63"),
    ("24h action rate", "43%", "+22 pp vs baseline", "#F2F8FF", "#2F5C8A"),
    ("Trust score", "4.3 / 5", "Up from 3.6", "#FFFDF3", "#6A5A1F"),
    ("Critical errors", "0", "Guardrail stable", "#F7FCFA", "#127A63"),
]
for col,(label,val,delta,bg,fg) in zip([k1,k2,k3,k4], cards):
    with col:
        st.markdown(f'''<div style="background:{bg};border:1px solid #D7EFE7;border-radius:14px;padding:14px;min-height:110px;">
<div style="font-size:12px;color:#5f6b7a;font-weight:700;margin-bottom:6px;">{label}</div>
<div style="font-size:28px;font-weight:800;color:{fg};line-height:1.1;">{val}</div>
<div style="font-size:12px;color:{fg};margin-top:8px;font-weight:600;">{delta}</div>
</div>''', unsafe_allow_html=True)

weekly = [
    {"week":"Week 1 (baseline)","created":120,"settled_7d":"42%","view_24h":"58%","action_24h":"21%","ambiguity_day3":"18%","outside_record_24h":"24%","disputes":"3","trust":"3.6","critical":"0"},
    {"week":"Week 2 (pilot)","created":128,"settled_7d":"47%","view_24h":"64%","action_24h":"33%","ambiguity_day3":"36%","outside_record_24h":"39%","disputes":"2","trust":"4.0","critical":"0"},
    {"week":"Week 3 (pilot)","created":135,"settled_7d":"51%","view_24h":"67%","action_24h":"39%","ambiguity_day3":"44%","outside_record_24h":"45%","disputes":"2","trust":"4.2","critical":"0"},
    {"week":"Week 4 (pilot)","created":132,"settled_7d":"54%","view_24h":"69%","action_24h":"43%","ambiguity_day3":"49%","outside_record_24h":"48%","disputes":"1","trust":"4.3","critical":"0"},
]
rows=""
for r in weekly:
    rows += f'''<tr>
<td style="padding:12px;border-bottom:1px solid #E7F2EE;color:#127A63;font-weight:700;font-size:13px;">{r["week"]}</td>
<td style="padding:12px;border-bottom:1px solid #E7F2EE;color:#2F5E57;font-size:13px;">{r["created"]}</td>
<td style="padding:12px;border-bottom:1px solid #E7F2EE;color:#127A63;font-weight:700;font-size:13px;">{r["settled_7d"]}</td>
<td style="padding:12px;border-bottom:1px solid #E7F2EE;color:#2F5E57;font-size:13px;">{r["view_24h"]}</td>
<td style="padding:12px;border-bottom:1px solid #E7F2EE;color:#2F5E57;font-size:13px;">{r["action_24h"]}</td>
<td style="padding:12px;border-bottom:1px solid #E7F2EE;color:#2F5E57;font-size:13px;">{r["ambiguity_day3"]}</td>
<td style="padding:12px;border-bottom:1px solid #E7F2EE;color:#2F5E57;font-size:13px;">{r["outside_record_24h"]}</td>
<td style="padding:12px;border-bottom:1px solid #E7F2EE;color:#2F5E57;font-size:13px;">{r["disputes"]}</td>
<td style="padding:12px;border-bottom:1px solid #E7F2EE;color:#2F5E57;font-size:13px;">{r["trust"]}</td>
<td style="padding:12px;border-bottom:1px solid #E7F2EE;color:#127A63;font-weight:700;font-size:13px;">{r["critical"]}</td>
</tr>'''
st.markdown(f'''
<div class="ss-metrics-wrap" style="margin-top:12px;">
<table class="ss-metrics-table">
  <thead><tr>
    <th>Week</th><th>Expenses created</th><th>Settled ≤7d</th><th>Viewed ≤24h</th><th>User action ≤24h</th><th>Ambiguity resolved by day 3</th><th>Outside payment recorded ≤24h</th><th>Dispute complaints</th><th>Trust avg</th><th>Critical errors</th>
  </tr></thead>
  <tbody>{rows}</tbody>
</table>
</div>
''', unsafe_allow_html=True)

r1,r2 = st.columns(2)
with r1:
    st.markdown('''<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:16px;min-height:150px;">
<div style="font-weight:700;color:#127A63;margin-bottom:10px;">How to read this mock</div>
<ul style="margin:0 0 0 18px;padding:0;color:#2F5E57;font-size:13px;line-height:1.8;">
<li>North star improves (42% → 54%) while guardrails stay stable.</li>
<li>Leading indicators improve before/with north-star movement (action + ambiguity resolution).</li>
<li>Trust rises, dispute complaints fall, and critical errors remain 0.</li>
</ul></div>''', unsafe_allow_html=True)
with r2:
    st.markdown('''<div style="background:#FFFDF3;border:1px solid #F1E7B8;border-radius:14px;padding:16px;min-height:150px;">
<div style="font-weight:700;color:#6A5A1F;margin-bottom:10px;">What to investigate next</div>
<ul style="margin:0 0 0 18px;padding:0;color:#6A5A1F;font-size:13px;line-height:1.8;">
<li>If action rises but settlement doesn’t, inspect post-action friction/blocker types.</li>
<li>If trust drops, review output tone, false certainty, and math/confirmation errors.</li>
<li>Segment by trip/flat/dinner and group size before making rollout decisions.</li>
</ul></div>''', unsafe_allow_html=True)

st.markdown('<h2 style="color:#1CC29F;margin:18px 0 6px 0;">Experiment design (pre/post or A/B setup)</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#2F5E57;font-size:14px;line-height:1.7;margin-bottom:12px;">Choose the simplest design that gives a credible signal. Start with pre/post for MVP, then use A/B for production decisions.</div>', unsafe_allow_html=True)

e1,e2 = st.columns(2)
with e1:
    st.markdown('''<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:16px;min-height:280px;">
<div style="display:flex;align-items:center;gap:8px;margin-bottom:10px;"><span style="display:inline-block;padding:5px 10px;border-radius:999px;background:#E8F8F2;color:#127A63;border:1px solid #BFE8DB;font-size:12px;font-weight:700;">Option A</span><div style="font-weight:700;color:#127A63;">Pre/Post (MVP-friendly)</div></div>
<ul style="margin:0 0 0 18px;padding:0;color:#2F5E57;font-size:13px;line-height:1.8;">
<li><strong>Pre period:</strong> 2 weeks baseline (no Settle Smart).</li>
<li><strong>Post period:</strong> 2–4 weeks with Settle Smart available.</li>
<li><strong>Primary metric:</strong> % expenses fully settled within 7 days.</li>
<li><strong>Compare:</strong> same metric definitions and similar expense mix.</li>
<li><strong>Pros:</strong> fast, simple, good for hackathon/MVP.</li>
<li><strong>Cons:</strong> seasonality/mix changes can bias results.</li>
</ul></div>''', unsafe_allow_html=True)
with e2:
    st.markdown('''<div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:16px;min-height:280px;">
<div style="display:flex;align-items:center;gap:8px;margin-bottom:10px;"><span style="display:inline-block;padding:5px 10px;border-radius:999px;background:#F2F8FF;color:#2F5C8A;border:1px solid #D8E8F7;font-size:12px;font-weight:700;">Option B</span><div style="font-weight:700;color:#127A63;">A/B test (productized)</div></div>
<ul style="margin:0 0 0 18px;padding:0;color:#2F5E57;font-size:13px;line-height:1.8;">
<li><strong>Control:</strong> existing Splitwise flow.</li>
<li><strong>Treatment:</strong> existing flow + Settle Smart entry point.</li>
<li><strong>Randomization:</strong> user-level (preferred) to avoid contamination.</li>
<li><strong>Primary metric:</strong> 7-day settlement rate.</li>
<li><strong>Guardrails:</strong> disputes, trust score, critical errors.</li>
<li><strong>Success rule:</strong> positive lift on north star with no guardrail regression.</li>
</ul></div>''', unsafe_allow_html=True)

exp_design = [
    {"design":"Pre/Post","when":"MVP demo / early pilot","sample":"30–50+ analyzed expenses (directional)","risk":"Confounding (time/mix)","mitigation":"Compare similar expense types + track guardrails"},
    {"design":"A/B Test","when":"Production rollout","sample":"Power-based (depends on baseline & MDE)","risk":"Exposure contamination","mitigation":"User-level assignment + consistent logging"},
]
rows=""
for r in exp_design:
    rows += f'''<tr>
<td style="padding:12px;border-bottom:1px solid #E7F2EE;color:#127A63;font-weight:700;font-size:13px;">{r["design"]}</td>
<td style="padding:12px;border-bottom:1px solid #E7F2EE;color:#2F5E57;font-size:13px;line-height:1.7;">{r["when"]}</td>
<td style="padding:12px;border-bottom:1px solid #E7F2EE;color:#2F5E57;font-size:13px;line-height:1.7;">{r["sample"]}</td>
<td style="padding:12px;border-bottom:1px solid #E7F2EE;color:#2F5E57;font-size:13px;line-height:1.7;">{r["risk"]}</td>
<td style="padding:12px;border-bottom:1px solid #E7F2EE;color:#2F5E57;font-size:13px;line-height:1.7;">{r["mitigation"]}</td>
</tr>'''
st.markdown(f'''
<div class="ss-metrics-wrap" style="margin-top:12px;">
<table class="ss-metrics-table">
  <thead><tr><th>Design</th><th>When to use</th><th>Sample (directional)</th><th>Main risk</th><th>Mitigation</th></tr></thead>
  <tbody>{rows}</tbody>
</table>
</div>
<div style="background:#FFFDF3;border:1px solid #F1E7B8;border-radius:12px;padding:12px 14px;color:#6A5A1F;font-size:13px;line-height:1.7;margin-top:8px;">
<strong>Decision checklist:</strong> define primary metric before launch, lock event definitions, monitor guardrails daily/weekly, and do not claim causal impact from a small pre/post MVP test.
</div>
''', unsafe_allow_html=True)

st.markdown('<h2 style="color:#1CC29F;margin:18px 0 6px 0;">Segmentation (to avoid hiding important patterns)</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#2F5E57;font-size:14px;line-height:1.7;margin-bottom:12px;">Segment results before deciding. A flat average can hide where Settle Smart works well vs where friction remains.</div>', unsafe_allow_html=True)

seg = [
    {"segment":"Expense type","examples":"Trip, flat/roommates, dinner/outing, office/team","why":"Different urgency, split complexity, and social dynamics.","watch":"7-day settlement rate by type"},
    {"segment":"Group size","examples":"Small (2–4), medium (5–8), large (9+)","why":"Larger groups increase ambiguity and confirmation overhead.","watch":"Action rate + blocker count"},
    {"segment":"Amount bucket","examples":"Low / medium / high (relative)","why":"Higher amounts may need more trust/confirmation.","watch":"Trust score + dispute rate"},
    {"segment":"Payment mode","examples":"In-app recorded, outside-app UPI/cash, mixed","why":"Outside payments create recording gaps.","watch":"Outside-payment recorded within 24h"},
    {"segment":"Blocker type","examples":"Math mismatch, missing confirmation, disputed split, unclear amount","why":"Shows which problem Settle Smart solves best.","watch":"Resolution-before-day-3 rate"},
    {"segment":"User role","examples":"Payer/coordinator, participant who owes","why":"Needs and actions differ by role.","watch":"Action type distribution"},
    {"segment":"Expense age / urgency","examples":"0–2 days, 3–5 days, 6–7 days, overdue","why":"Interventions may work differently near the 7-day window.","watch":"Settled-within-7d conversion"},
    {"segment":"New vs repeat user","examples":"First-time Settle Smart user vs repeat user","why":"Adoption friction vs retained usefulness.","watch":"Completion rate + time-to-action"},
]
rows=""
for r in seg:
    rows += f'''<tr>
<td style="padding:12px;border-bottom:1px solid #E7F2EE;color:#127A63;font-weight:700;font-size:13px;">{r["segment"]}</td>
<td style="padding:12px;border-bottom:1px solid #E7F2EE;color:#2F5E57;font-size:13px;line-height:1.7;">{r["examples"]}</td>
<td style="padding:12px;border-bottom:1px solid #E7F2EE;color:#2F5E57;font-size:13px;line-height:1.7;">{r["why"]}</td>
<td style="padding:12px;border-bottom:1px solid #E7F2EE;color:#2F5E57;font-size:13px;line-height:1.7;"><span style="color:#127A63;font-weight:700;">Watch:</span> {r["watch"]}</td>
</tr>'''
st.markdown(f'''
<div class="ss-metrics-wrap">
<table class="ss-metrics-table">
  <thead><tr><th style="width:16%;">Segment</th><th style="width:24%;">Examples</th><th style="width:34%;">Why segment</th><th>What to watch</th></tr></thead>
  <tbody>{rows}</tbody>
</table>
</div>
<div style="background:#FFFDF3;border:1px solid #F1E7B8;border-radius:12px;padding:12px 14px;color:#6A5A1F;font-size:13px;line-height:1.7;margin-top:8px;">
<strong>Rule:</strong> don’t declare success from overall average alone. Check at least expense type, group size, and blocker type before rollout decisions.
</div>
''', unsafe_allow_html=True)

st.markdown('<h2 style="color:#1CC29F;margin:18px 0 6px 0;">Reporting cadence / owners (weekly)</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#2F5E57;font-size:14px;line-height:1.7;margin-bottom:12px;">Lightweight operating rhythm to catch safety issues early and make weekly product decisions based on the same metric definitions.</div>', unsafe_allow_html=True)

cadence = [
    {"cadence":"Daily (light)","owner":"PM / Builder","review":"Critical errors, broken flows, obvious drop-offs, Gemini/API failures.","output":"Bug list + quick fixes.","escalation":"Escalate same day if any critical safety issue appears."},
    {"cadence":"Weekly","owner":"PM + Eng + Design","review":"North star, funnel, leading indicators, guardrails, top blocker types.","output":"Weekly readout + 1–3 next experiments.","escalation":"If north-star drops or guardrail regresses, open root-cause review."},
    {"cadence":"Bi-weekly","owner":"PM + Support/QA","review":"Dispute complaints, trust feedback, golden-set review, prompt/schema drift.","output":"Prompt/UX/rule updates + quality action log.","escalation":"If wrong-settlement or unsafe output found, block release."},
    {"cadence":"Monthly","owner":"PM + Stakeholders","review":"Trend, segment performance, rollout readiness, resource needs.","output":"Proceed / iterate / pause decision.","escalation":"If guardrails fail repeatedly, pause rollout and redesign."},
]
rows=""
for r in cadence:
    rows += f'''<tr>
<td style="padding:12px;border-bottom:1px solid #E7F2EE;color:#127A63;font-weight:700;font-size:13px;">{r["cadence"]}</td>
<td style="padding:12px;border-bottom:1px solid #E7F2EE;color:#2F5E57;font-size:13px;line-height:1.7;">{r["owner"]}</td>
<td style="padding:12px;border-bottom:1px solid #E7F2EE;color:#2F5E57;font-size:13px;line-height:1.7;">{r["review"]}</td>
<td style="padding:12px;border-bottom:1px solid #E7F2EE;color:#2F5E57;font-size:13px;line-height:1.7;">{r["output"]}</td>
<td style="padding:12px;border-bottom:1px solid #E7F2EE;color:#7A4A44;font-size:13px;line-height:1.7;">{r["escalation"]}</td>
</tr>'''
st.markdown(f'''
<div class="ss-metrics-wrap">
<table class="ss-metrics-table">
  <thead><tr><th style="width:12%;">Cadence</th><th style="width:14%;">Owner</th><th style="width:28%;">What to review</th><th style="width:20%;">Output</th><th>Escalation rule</th></tr></thead>
  <tbody>{rows}</tbody>
</table>
</div>
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:12px;padding:12px 14px;color:#2F5E57;font-size:13px;line-height:1.7;margin-top:8px;">
<strong>Weekly readout minimum:</strong> north-star, 3 leading indicators, 3 guardrails, top 2 blocker types, 1 decision (proceed/iterate/pause), and next 3 actions.
</div>
''', unsafe_allow_html=True)

st.markdown('<h2 style="color:#1CC29F;margin:18px 0 6px 0;">What not to optimize (vanity metrics / unsafe shortcuts)</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#2F5E57;font-size:14px;line-height:1.7;margin-bottom:12px;">Avoid metrics and shortcuts that look good on a dashboard but hurt trust, safety, or real settlement outcomes.</div>', unsafe_allow_html=True)

avoid = [
    {"item":"AI plans generated / Generate clicks","why_tempting":"Easy to grow and report.","why_bad":"Can rise even when users are still confused or take no action.","use_instead":"24h user-side action rate + 7-day settlement rate."},
    {"item":"Time spent in feature","why_tempting":"Looks like engagement.","why_bad":"More time may mean confusion, not clarity.","use_instead":"Time-to-first-action (lower is better) + resolution rate."},
    {"item":"“Settled” clicks without confirmation","why_tempting":"Improves outcome metric quickly.","why_bad":"Creates false settlement and new group disputes.","use_instead":"Verified settlement rate + dispute complaint guardrail."},
    {"item":"Reminders/nudges/pressure tactics","why_tempting":"May increase short-term responses.","why_bad":"Violates product constraints and can increase awkwardness/conflict.","use_instead":"Clear blockers, checklist, and user-only next actions."},
    {"item":"Auto-sending messages or taking payment actions","why_tempting":"Feels like faster conversion.","why_bad":"Unsafe, breaks trust, and violates scope/consent.","use_instead":"Copy-ready draft (manual send) + confirmation checklist."},
    {"item":"Hiding uncertainty / fake certainty","why_tempting":"Makes output look confident.","why_bad":"Leads to wrong decisions when data is missing/conflicting.","use_instead":"“Needs review” state + missing-info prompts + evidence."},
]
rows=""
for r in avoid:
    rows += f'''<tr>
<td style="padding:12px;border-bottom:1px solid #E7F2EE;color:#A94442;font-weight:700;font-size:13px;line-height:1.6;">{r["item"]}</td>
<td style="padding:12px;border-bottom:1px solid #E7F2EE;color:#2F5E57;font-size:13px;line-height:1.7;">{r["why_tempting"]}</td>
<td style="padding:12px;border-bottom:1px solid #E7F2EE;color:#2F5E57;font-size:13px;line-height:1.7;">{r["why_bad"]}</td>
<td style="padding:12px;border-bottom:1px solid #E7F2EE;color:#127A63;font-size:13px;line-height:1.7;"><strong>Use instead:</strong> {r["use_instead"]}</td>
</tr>'''
st.markdown(f'''
<div class="ss-metrics-wrap">
<table class="ss-metrics-table">
  <thead><tr><th style="width:22%;">Don’t optimize for</th><th style="width:18%;">Why it’s tempting</th><th style="width:30%;">Why it’s bad</th><th>Use instead</th></tr></thead>
  <tbody>{rows}</tbody>
</table>
</div>
<div style="background:#FFF5F5;border:1px solid #F2D7D5;border-radius:12px;padding:12px 14px;color:#A94442;font-size:13px;line-height:1.7;margin-top:8px;">
<strong>Rule:</strong> never trade trust/safety for metric growth. No nudges, no auto-contact, no money movement, and no “settled” without confirmation.
</div>
''', unsafe_allow_html=True)
