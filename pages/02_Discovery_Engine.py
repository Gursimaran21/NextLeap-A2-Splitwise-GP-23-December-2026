import base64
import json
import time
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

from src.discovery import analyze_item, dedupe_feedback, default_discovery_model, df_to_items, load_feedback_csv, scan_pii, synthesize, validate_url_or_note
from src.llm import has_api_key

DEMO_DISCOVERY_RESULT = {
    "run_at_utc": "demo",
    "model": "demo",
    "source": "demo",
    "rows_analyzed": 5,
    "analyses": [
        {"item_id":"1","themes":["outside-app settlement not recorded"],"journey_stage":"confirm","role":"payer","group_type":"trip","settles_fast_signal":"slow","pain_point":"Paid outside app but not recorded; balance looks open.","quote":"two people still haven't settled after 3 weeks","suggested_opportunity":"Personal checklist to confirm payment record","confidence_0_1":0.86},
        {"item_id":"2","themes":["trust/confusion about split"],"journey_stage":"check_balance","role":"payer","group_type":"flatmates","settles_fast_signal":"slow","pain_point":"Settlement status is unclear because people mark settled in chat but not in app.","quote":"mark things as settled in chat and forget to actually pay","suggested_opportunity":"Clarify what 'settled' means and show missing record","confidence_0_1":0.83},
        {"item_id":"4","themes":["split math confusion"],"journey_stage":"add_expense","role":"payer","group_type":"trip","settles_fast_signal":"slow","pain_point":"Wrong split blocked payment until fixed.","quote":"split looked wrong because someone was added twice","suggested_opportunity":"Pre-settlement split verification","confidence_0_1":0.88},
        {"item_id":"7","themes":["social awkwardness","reminder hesitation"],"journey_stage":"settle","role":"ower","group_type":"friends","settles_fast_signal":"slow","pain_point":"User delays settling due to awkwardness and forgetfulness.","quote":"I'll GPay later and then it stays open forever","suggested_opportunity":"User-side next-step plan (no nudges)","confidence_0_1":0.8},
        {"item_id":"9","themes":["pending settlement visibility"],"journey_stage":"check_balance","role":"ower","group_type":"trip","settles_fast_signal":"unclear","pain_point":"Pending settlements make balance hard to trust.","quote":"I can't tell if it's pending or actually done","suggested_opportunity":"Pending-vs-recorded status clarity","confidence_0_1":0.79},
    ],
    "synthesis": {
        "themes": [
            {"theme_id":"T1","theme_name":"Trust/confusion about split","description":"Users delay paying when splits or inclusion look wrong.","journey_stage":"check_balance","sentiment":"negative","settlement_impact_hypothesis":"Low trust delays settlement beyond 7 days.","confidence_0_1":0.82},
            {"theme_id":"T2","theme_name":"Social awkwardness","description":"Payers avoid asking; owers defer.","journey_stage":"other","sentiment":"negative","settlement_impact_hypothesis":"Awkwardness creates delay even when amount is known.","confidence_0_1":0.78},
            {"theme_id":"T3","theme_name":"Outside-app settlement not recorded","description":"UPI/cash paid but not marked in app, making balances look unsettled.","journey_stage":"confirm","sentiment":"mixed","settlement_impact_hypothesis":"Inflates open balances and obscures true settlement.","confidence_0_1":0.84},
            {"theme_id":"T4","theme_name":"Low urgency for small/unclear amounts","description":"Small or unclear amounts are deprioritized after trips/events.","journey_stage":"settle","sentiment":"neutral","settlement_impact_hypothesis":"Small ambiguous amounts remain open past 7 days.","confidence_0_1":0.7},
        ],
        "opportunity_areas": [
            {"name":"Pre-settlement clarity & trust check","affected_metric_step":"Participants see/understand and trust balance","evidence_count":9,"why_it_matters":"If users doubt the number, they wait to ask or verify before paying.","confidence_0_1":0.8,"sample_quotes":["I didn't trust the number...","split looked wrong because someone was added twice"]},
            {"name":"Post-payment recording friction","affected_metric_step":"Settlement recorded/confirmed","evidence_count":6,"why_it_matters":"Settlements happen outside but remain open in-app.","confidence_0_1":0.79,"sample_quotes":["paid by UPI directly they don't always record it","forgot to mark settled for 10 days"]},
            {"name":"User-side settlement planning (no nudges)","affected_metric_step":"Ower decides to settle now","evidence_count":7,"why_it_matters":"Users need a personal, non-socially-awkward way to decide and act on their own share.","confidence_0_1":0.72,"sample_quotes":["don't want to look cheap reminding friends","I'll GPay later and then it stays open forever"]},
        ],
        "segments":["Trip groups (high amount, post-event dropoff)","Flatmates (recurring, mixed norms)","Colleagues (small amounts)","Couples/family (netting/visibility issues)"],
        "unknowns_and_biases":["Public posts over-represent complaints; quietly settled expenses leave little trace.","Sample is small/synthetic; no in-app behavioral data.","No direct timing data for expenses settled within 7 days.","Self-reported group types may be ambiguous."],
        "recommended_focus":"Pre-settlement clarity & trust check for trip/flatmate expenses: help the current user verify what they owe and take a personal next action without nudging others."
    }
}

_icon = Path(__file__).resolve().parents[1] / "assets" / "Discovery Engine Insights Badge.png"
if _icon.exists():
    _b64 = base64.b64encode(_icon.read_bytes()).decode()
    st.markdown(
        f"""
<div style="display:flex;align-items:center;gap:14px;margin:0 0 0.25rem 0;">
  <img src="data:image/png;base64,{_b64}" alt="AI Discovery Engine icon" style="width:56px;height:56px;object-fit:contain;" />
  <h1 style="color:#1CC29F;margin:0;">AI Discovery Engine</h1>
</div>
""",
        unsafe_allow_html=True,
    )
else:
    st.markdown('<h1 style="color:#1CC29F;margin-bottom:0;">AI Discovery Engine</h1>', unsafe_allow_html=True)
st.caption("Analyze public user feedback at scale to find why shared expenses settle (or don't) within 7 days.")

st.markdown(
    """
<div style="background:linear-gradient(180deg,#F6FFFB 0%,#FFFFFF 100%);border:1px solid #CFEDE2;border-left:6px solid #1CC29F;border-radius:14px;padding:14px 16px;margin:6px 0 10px 0;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
  <div style="display:flex;align-items:flex-start;gap:12px;">
    <div style="width:34px;height:34px;border-radius:10px;background:#EAF9F3;border:1px solid #CFEDE2;display:flex;align-items:center;justify-content:center;color:#127A63;font-weight:800;font-size:16px;flex:0 0 34px;">!</div>
    <div>
      <div style="color:#127A63;font-size:13px;font-weight:800;margin-bottom:4px;letter-spacing:0.2px;">Limits & data safety</div>
      <div style="color:#2F5E57;font-size:13px;line-height:1.7;">
        Uses only <strong>public/user-provided data you supply (CSV)</strong>. <strong>No logged-in scraping, no app scraping, no PII.</strong><br>
        Public posts over-represent complaints; quietly settled expenses leave little trace - validate with the <strong>AI Evidence Log</strong> and primary research.
      </div>
    </div>
  </div>
</div>
""",
    unsafe_allow_html=True,
)

st.markdown("""
<div style="margin:10px 0 8px 0;">
  <div style="display:flex;align-items:center;gap:10px;margin-bottom:10px;">
    <div style="background:#EAF9F3;color:#127A63;border:1px solid #CFEDE2;border-radius:999px;padding:5px 10px;font-size:11px;font-weight:800;letter-spacing:0.3px;">WORKFLOW OVERVIEW</div>
    <h2 style="margin:0;color:#1CC29F;font-size:1.35rem;">How it works</h2>
  </div>
</div>
""", unsafe_allow_html=True)
st.markdown("""
<style>
.hiw-wrap{background:#FCFFFD;border:1px solid #DCEFEB;border-radius:16px;padding:16px 16px 10px 16px;}
.hiw-goal{background:linear-gradient(180deg,#F2FBF8 0%,#FFFFFF 100%);border:1px solid #D7EFE7;border-radius:12px;padding:12px 14px;margin-bottom:14px;color:#2F5E57;font-size:13px;line-height:1.7;}
.hiw-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin-bottom:12px;}
.hiw-card{background:#FFFFFF;border:1px solid #E3EFEC;border-radius:12px;padding:12px 14px;}
.hiw-step{display:inline-block;background:#EAF9F3;color:#127A63;border:1px solid #CFEDE2;border-radius:999px;padding:2px 8px;font-size:11px;font-weight:700;margin-bottom:8px;}
.hiw-title{color:#1F5C56;font-size:14px;font-weight:800;margin-bottom:6px;line-height:1.3;}
.hiw-card ul{margin:0 0 0 18px;padding:0;color:#2F5E57;font-size:12.5px;line-height:1.7;}
.hiw-card li{margin-bottom:4px;}
.hiw-mini{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:12px 0;}
.hiw-mini .hiw-card{background:#F9FDFC;}
.hiw-code{background:#F7FAF9;border:1px solid #E3EFEC;border-radius:10px;padding:10px 12px;font-size:12px;line-height:1.6;color:#2F5E57;overflow:auto;white-space:pre-wrap;margin:8px 0 0 0;}
.hiw-bad{color:#A94442;font-weight:700;}
.hiw-good{color:#127A63;font-weight:700;}
@media (max-width: 900px){.hiw-grid,.hiw-mini{grid-template-columns:1fr;}}
</style>
<div class="hiw-wrap">
  <div class="hiw-goal"><strong style="color:#127A63;">Goal:</strong> Turn public/user-provided feedback into evidence-backed opportunities to improve <strong>7-day settlement</strong> (without nudges, incentives, or payment-flow changes).</div>
  <div class="hiw-grid">
    <div class="hiw-card"><div class="hiw-step">Step 1</div><div class="hiw-title">Input (public data only)</div><ul><li>Upload CSV: <code>source, text, date, group_type, url_or_note</code> (<code>id</code> optional).</li><li>Use public/user-provided feedback only (Play Store/App Store, Reddit, YouTube, blogs/social).</li><li>No logged-in scraping, no app scraping, no PII (UPI IDs, bank details, phone numbers, names).</li></ul></div>
    <div class="hiw-card"><div class="hiw-step">Step 2</div><div class="hiw-title">Data quality & safety checks</div><ul><li>Screen for possible PII, duplicates, missing URL/note, and very short/low-signal rows.</li><li>Dedupe repeated rows and exclude flagged PII rows before analysis.</li><li>Keep a source URL/note for traceability.</li></ul></div>
    <div class="hiw-card"><div class="hiw-step">Step 3</div><div class="hiw-title">Per-item AI labeling (structured JSON)</div><ul><li>Gemini extracts: themes, journey stage, role, group type, settlement signal, pain point, quote, suggested opportunity.</li><li>Structured JSON makes outputs reviewable, countable, and comparable.</li></ul></div>
    <div class="hiw-card"><div class="hiw-step">Step 4</div><div class="hiw-title">Synthesis (themes + opportunities)</div><ul><li>Groups item-level labels into themes and opportunity areas.</li><li>Each opportunity includes evidence count, confidence, affected metric step, and sample quotes.</li><li>Ranking is transparent: <strong>7-day impact proxy = evidence_count x confidence</strong> (High/Medium/Low).</li></ul></div>
    <div class="hiw-card"><div class="hiw-step">Step 5</div><div class="hiw-title">Human validation (required)</div><ul><li>Review golden set (human-labeled sample) in <strong>AI Evidence Log</strong>.</li><li>Measure agreement %, inspect failures/mismatches, and record rejected/corrected AI outputs.</li><li>Use results to trust/fix prompts/rules or collect better data.</li></ul></div>
    <div class="hiw-card"><div class="hiw-step">Step 6</div><div class="hiw-title">Decision output</div><ul><li>Pick the next product focus for the 7-day settlement metric.</li><li>Validate with primary research before making product claims.</li><li>Use MVP/experiments to measure change in 7-day settlement rate.</li></ul></div>
  </div>
  <div class="hiw-mini">
    <div class="hiw-card"><div class="hiw-title">What AI extracts (per row)</div><ul><li><code>themes</code>, <code>journey_stage</code>, <code>role</code>, <code>group_type</code></li><li><code>settles_fast_signal</code> (fast/slow/unclear)</li><li><code>pain_point</code>, <code>quote</code>, <code>suggested_opportunity</code>, <code>confidence_0_1</code></li></ul></div>
    <div class="hiw-card"><div class="hiw-title">How to read ranking</div><ul><li><strong>Evidence count:</strong> how many items support it.</li><li><strong>Confidence:</strong> model confidence (needs review).</li><li><strong>7-day impact proxy:</strong> evidence x confidence (relative priority).</li><li>Prioritization aid, not proof of causality.</li></ul></div>
    <div class="hiw-card"><div class="hiw-title">Runs, downloads & traceability</div><ul><li>Cap rows per run; add delay between calls (free-tier quota).</li><li>Download JSON/CSV; timestamped runs saved for review.</li><li>Reload saved runs from UI for comparison/demo.</li></ul></div>
  </div>
  <div class="hiw-grid">
    <div class="hiw-card"><div class="hiw-title">Example input -> output</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;"><strong>Input row:</strong> <code>source=reddit</code>, <code>group_type=trip</code>, <code>url_or_note=https://www.reddit.com/r/splitwise/</code><br><span style="color:#5F7C76;">"After a trip, I paid for the cab but the split looked wrong, so nobody settled for a week."</span></div><div class="hiw-code">{
  "themes": ["split math confusion", "trust/confusion about split"],
  "journey_stage": "check_balance",
  "role": "payer",
  "group_type": "trip",
  "settles_fast_signal": "slow",
  "pain_point": "Wrong split reduced trust and delayed settlement.",
  "quote": "the split looked wrong, so nobody settled for a week",
  "suggested_opportunity": "Show a pre-settlement split check before payment",
  "confidence_0_1": 0.84
}</div></div>
    <div class="hiw-card"><div class="hiw-title">Good vs bad input</div><ul><li><span class="hiw-good">Good:</span> anonymized public feedback + public URL/note (Reddit/App Store/blog link or clear source note).</li><li><span class="hiw-bad">Bad:</span> PII (names, phone numbers, UPI IDs, emails, bank details), screenshots with personal info, vague notes, logged-in/app-scraped private data.</li></ul><div class="hiw-title" style="margin-top:10px;">Privacy checklist (before upload)</div><ul><li>Remove names/usernames/handles (or use <code>[person]</code>).</li><li>Remove UPI IDs, phone numbers, emails, bank/account/card details.</li><li>Keep only feedback meaning + public URL/source note.</li></ul></div>
  </div>
  <div class="hiw-grid">
    <div class="hiw-card"><div class="hiw-title">Failure handling</div><ul><li>If Gemini quota/rate limit hits (429), app retries/backoffs and may stop batch early.</li><li>If synthesis fails, partial per-item results are saved (<code>last_discovery_run_partial.json</code>) and shown in UI.</li><li>Retry with fewer rows, increase delay, wait ~1 minute, or use <strong>Load demo result</strong>.</li></ul></div>
    <div class="hiw-card"><div class="hiw-title">Decision rubric (when to act)</div><ul><li><strong>Act now:</strong> high evidence + high confidence + clear 7-day settlement link.</li><li><strong>Investigate:</strong> high evidence but low confidence, or mixed/unclear signal.</li><li><strong>Collect more data:</strong> low evidence, missing source notes, or PII/bias issues.</li><li>Confirm with AI Evidence Log before final product decisions.</li></ul></div>
  </div>
  <div class="hiw-grid">
    <div class="hiw-card"><div class="hiw-title">How this maps to the metric</div><ul><li><strong>Metric:</strong> % of shared expenses fully settled within 7 days.</li><li><strong>Denominator:</strong> shared expenses created. <strong>Numerator:</strong> settled within 7 days.</li><li>Themes reducing numerator: split confusion, trust issues, missing confirmation, outside-app payment not recorded, awkwardness/forgetfulness.</li><li>Use output to pick MVP focus; measure change with experiments.</li></ul></div>
    <div class="hiw-card"><div class="hiw-title">Owner + cadence / Definition of done</div><ul><li><strong>Owner:</strong> PM (with Eng/Design support). <strong>Cadence:</strong> weekly review; rerun on new feedback batch, prompt/schema change, or before a product decision.</li><li><strong>Definition of done:</strong> CSV cleaned (no PII, deduped, URLs/notes) + run saved (JSON/CSV/timestamped) + Evidence Log reviewed (agreement/failures/rejected-corrected).</li><li><strong>Sample size caution:</strong> don’t overfit to 10-20 noisy posts; treat as directional and validate with larger samples + primary research.</li></ul></div>
  </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px;margin:8px 0 6px 0;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
  <div style="display:flex;align-items:flex-start;justify-content:space-between;gap:14px;flex-wrap:wrap;">
    <div style="display:flex;align-items:flex-start;gap:12px;">
      <div style="width:36px;height:36px;border-radius:10px;background:#EAF9F3;border:1px solid #CFEDE2;display:flex;align-items:center;justify-content:center;color:#127A63;font-size:16px;flex:0 0 36px;">&#10003;</div>
      <div>
        <div style="color:#127A63;font-size:13px;font-weight:800;margin-bottom:4px;">Next step: validate in AI Evidence Log</div>
        <div style="color:#2F5E57;font-size:13px;line-height:1.7;">After running discovery, review outputs in <strong>AI Evidence Log</strong> (golden set, agreement %, failures, rejected/corrected AI outputs) before using insights for product decisions.</div>
      </div>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)
st.markdown("""
<a href="/AI_Evidence_Log" target="_self" style="text-decoration:none;">
  <div style="display:inline-flex;align-items:center;gap:10px;background:#1CC29F;color:#FFFFFF;border:1px solid #17B08F;border-radius:10px;padding:10px 14px;font-size:13px;font-weight:700;box-shadow:0 1px 2px rgba(16,24,40,0.08);margin:2px 0 8px 0;">
    <span style="display:inline-flex;align-items:center;justify-content:center;width:20px;height:20px;border-radius:6px;background:rgba(255,255,255,0.18);font-size:12px;">&#128203;</span>
    <span>Open AI Evidence Log</span>
    <span style="font-size:12px;opacity:0.95;">&#8594;</span>
  </div>
</a>
""", unsafe_allow_html=True)
st.caption("If the button doesn't open, use the top navigation: AI Evidence Log.")

DATA_PATH = Path("data/sample_feedback.csv")
TEMPLATE_PATH = Path("data/discovery_feedback_template.csv")
SAMPLE_TEMPLATE = pd.DataFrame([
    {"id":"1","source":"reddit","date":"2026-04-01","group_type":"trip","text":"Example public feedback text (anonymized).","url_or_note":"https://www.reddit.com/r/splitwise/"},
])
template_bytes = TEMPLATE_PATH.read_bytes() if TEMPLATE_PATH.exists() else SAMPLE_TEMPLATE.to_csv(index=False).encode("utf-8")
template_b64 = base64.b64encode(template_bytes).decode()
st.markdown(f"""
<div style="display:flex;gap:10px;flex-wrap:wrap;margin:2px 0 10px 0;">
  <a download="discovery_feedback_template.csv" href="data:text/csv;base64,{template_b64}" style="text-decoration:none;">
    <div style="display:inline-flex;align-items:center;gap:10px;background:#FFFFFF;color:#127A63;border:1px solid #BFE3D5;border-radius:10px;padding:10px 14px;font-size:13px;font-weight:700;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
      <span style="display:inline-flex;align-items:center;justify-content:center;width:20px;height:20px;border-radius:6px;background:#EAF9F3;color:#127A63;font-size:12px;">&#8681;</span>
      <span>Download CSV template</span>
      <span style="color:#5F7C76;font-size:11px;font-weight:600;">(.csv)</span>
    </div>
  </a>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<style>
[data-testid="stFileUploader"] { margin-top: 10px; }
/* Plotly modebar (chart controls) */
.js-plotly-plot .plotly .modebar { top: 6px !important; right: 8px !important; }
.js-plotly-plot .plotly .modebar-group {
  background: #FFFFFF !important;
  border: 1px solid #D7EFE7 !important;
  border-radius: 10px !important;
  padding: 4px 6px !important;
  margin-left: 6px !important;
  box-shadow: 0 1px 2px rgba(16,24,40,0.04);
}
.js-plotly-plot .plotly .modebar-btn { color: #127A63 !important; opacity: 1 !important; }
.js-plotly-plot .plotly .modebar-btn svg path { fill: #127A63 !important; stroke: #127A63 !important; }
.js-plotly-plot .plotly .modebar-btn svg { width: 16px !important; height: 16px !important; }
.js-plotly-plot .plotly .modebar-btn:hover { background: #EAF9F3 !important; border-radius: 6px; }
.js-plotly-plot .plotly .modebar-btn:hover svg path { fill: #0F6B58 !important; stroke: #0F6B58 !important; }
/* Text/number inputs */
div[data-testid="stTextInput"] input, div[data-testid="stNumberInput"] input {
  background: #F7FCFA !important;
  color: #1F5C56 !important;
  border: 1px solid #BFE3D5 !important;
  border-radius: 10px !important;
  font-weight: 600 !important;
  min-height: 44px !important;
}
div[data-testid="stTextInput"] input:focus, div[data-testid="stNumberInput"] input:focus {
  border-color: #1CC29F !important;
  box-shadow: 0 0 0 2px rgba(28,194,159,0.12) !important;
}
div[data-testid="stNumberInput"] button {
  background: #EAF9F3 !important;
  color: #127A63 !important;
  border: 1px solid #BFE3D5 !important;
}
div[data-testid="stNumberInput"] button:hover,
div[data-testid="stNumberInput"] [data-testid="stNumberInputStepDown"]:hover,
div[data-testid="stNumberInput"] [data-testid="stNumberInputStepUp"]:hover {
  background-color: #1CC29F !important;
  color: #FFFFFF !important;
  border-color: #1CC29F !important;
}
div[data-testid="stNumberInput"] button:hover svg,
div[data-testid="stNumberInput"] [data-testid="stNumberInputStepDown"]:hover svg,
div[data-testid="stNumberInput"] [data-testid="stNumberInputStepUp"]:hover svg {
  color: #FFFFFF !important;
  fill: #FFFFFF !important;
}
/* Slider (minimal line style) */
div[data-testid="stSlider"] {
  margin-top: 8px !important;
  padding-top: 2px !important;
  padding-bottom: 0px !important;
}
div[data-testid="stSlider"] div[data-orientation="horizontal"] {
  min-height: 24px !important;
  height: 24px !important;
}
div[data-testid="stSlider"] div[data-orientation="horizontal"] > div:first-child {
  background: #1CC29F !important;
  height: 2px !important;
  min-height: 2px !important;
  max-height: 2px !important;
  border-radius: 999px !important;
  box-shadow: none !important;
  position: absolute !important;
  left: 0 !important;
  right: 0 !important;
  top: 50% !important;
  transform: translateY(-50%) !important;
}
div[data-testid="stSlider"] div[data-orientation="horizontal"] > div:nth-child(2)::after {
  content: "";
  position: absolute;
  width: 10px;
  height: 10px;
  background: #1CC29F;
  border: 2px solid #FFFFFF;
  border-radius: 50%;
  box-shadow: 0 0 0 1px #1CC29F;
  left: 50%;
  top: 50%;
  transform: translate(-50%, -50%);
  pointer-events: none;
}
div[data-testid="stSlider"] div[data-testid="stThumbValue"],
div[data-testid="stSlider"] div[data-testid="stThumbValue"] * {
  color: #1CC29F !important;
  font-weight: 600 !important;
}
div[data-testid="stSlider"] div[data-testid="stThumbValue"] {
  margin-bottom: 4px !important;
}
div[data-testid="stSlider"] div[data-testid="stSliderTickBar"] p {
  color: #5F7C76 !important;
}
/* Primary action buttons */
div.stButton > button[kind="primary"],
div.stButton > button[data-testid="stBaseButton-primary"] {
  background-color: #1CC29F !important;
  border-color: #1CC29F !important;
  color: #FFFFFF !important;
  transition: none !important;
  animation: none !important;
}
div.stButton > button[kind="primary"]:hover,
div.stButton > button[data-testid="stBaseButton-primary"]:hover {
  background-color: #18B391 !important;
  border-color: #18B391 !important;
  color: #FFFFFF !important;
}
div.stButton > button {
  transition: none !important;
  animation: none !important;
}
/* Selectbox (match Group type dropdown UI) */
div[data-baseweb="select"] > div {
  background: #FFFFFF !important;
  border: 1px solid #1CC29F !important;
  border-radius: 8px !important;
  min-height: 44px !important;
  box-shadow: none !important;
}
div[data-baseweb="select"] *,
div[data-baseweb="select"] span,
div[data-baseweb="select"] input,
div[data-baseweb="select"] [class*="singleValue"],
div[data-baseweb="select"] [class*="placeholder"] {
  color: #1CC29F !important;
  -webkit-text-fill-color: #1CC29F !important;
  font-weight: 600 !important;
}
div[data-baseweb="select"] svg,
div[data-baseweb="select"] svg path {
  fill: #1CC29F !important;
  color: #1CC29F !important;
  stroke: #1CC29F !important;
}
div[data-baseweb="popover"] > div,
div[data-baseweb="menu"],
ul[role="listbox"] {
  border: 1px solid #1CC29F !important;
  border-radius: 8px !important;
}
div[data-baseweb="popover"] li[role="option"],
div[data-baseweb="popover"] li[role="option"] *,
div[data-baseweb="popover"] li[role="option"] span,
div[data-baseweb="popover"] [role="option"],
div[data-baseweb="popover"] [role="option"] *,
ul[role="listbox"] li,
ul[role="listbox"] li *,
ul[role="listbox"] li span,
ul[role="listbox"] [role="option"],
ul[role="listbox"] [role="option"] *,
[role="listbox"] [role="option"],
[role="listbox"] [role="option"] *,
li[role="option"],
li[role="option"] * {
  color: #1CC29F !important;
  -webkit-text-fill-color: #1CC29F !important;
}
div[data-baseweb="popover"] [role="option"],
ul[role="listbox"] [role="option"],
[role="listbox"] [role="option"],
li[role="option"] {
  background-color: transparent !important;
  background: transparent !important;
}
div[data-baseweb="popover"] [role="option"]:hover,
div[data-baseweb="popover"] [role="option"][data-highlighted="true"],
div[data-baseweb="popover"] [role="option"][data-focus-visible="true"],
ul[role="listbox"] [role="option"]:hover,
ul[role="listbox"] [role="option"][data-highlighted="true"],
[role="listbox"] [role="option"]:hover,
[role="listbox"] [role="option"][data-highlighted="true"],
div[data-baseweb="menu"] li:hover {
  background-color: #E8F8F2 !important;
}
div[data-baseweb="popover"] [role="option"][aria-selected="true"],
ul[role="listbox"] [role="option"][aria-selected="true"],
[role="listbox"] [role="option"][aria-selected="true"],
div[data-baseweb="menu"] li[aria-selected="true"] {
  background-color: transparent !important;
}
div[data-baseweb="popover"] [role="option"]:hover *,
div[data-baseweb="popover"] [role="option"][aria-selected="true"] *,
div[data-baseweb="popover"] [role="option"][data-highlighted="true"] *,
div[data-baseweb="popover"] [role="option"][data-focus-visible="true"] *,
ul[role="listbox"] [role="option"]:hover *,
ul[role="listbox"] [role="option"][aria-selected="true"] *,
ul[role="listbox"] [role="option"][data-highlighted="true"] *,
[role="listbox"] [role="option"]:hover *,
[role="listbox"] [role="option"][aria-selected="true"] *,
[role="listbox"] [role="option"][data-highlighted="true"] *,
div[data-baseweb="menu"] li:hover *,
div[data-baseweb="menu"] li[aria-selected="true"] * {
  color: #1CC29F !important;
  -webkit-text-fill-color: #1CC29F !important;
}
li[role="option"][aria-selected="true"],
div[data-baseweb="popover"] li[aria-selected="true"] {
  background-color: #DFF5ED !important;
}
li[role="option"][aria-selected="true"] *,
div[data-baseweb="popover"] li[aria-selected="true"] * {
  color: #1CC29F !important;
  -webkit-text-fill-color: #1CC29F !important;
}
.js-plotly-plot .plotly .modebar-btn.active svg path { fill: #1CC29F !important; stroke: #1CC29F !important; }
[data-testid="stFileUploaderDropzone"] {
  background: linear-gradient(180deg, #F7FCFA 0%, #FFFFFF 100%);
  border: 1.5px dashed #8FD7C0;
  border-radius: 14px;
  padding: 18px 16px;
}
[data-testid="stFileUploaderDropzone"] * { color: #2F5E57; }
[data-testid="stFileUploaderDropzone"] small { color: #5F7C76 !important; font-size: 12px !important; }
[data-testid="stFileUploaderDropzone"] button {
  background: #1CC29F !important;
  color: #FFFFFF !important;
  border: 1px solid #17B08F !important;
  border-radius: 9px !important;
  font-weight: 700 !important;
  padding: 0.45rem 0.9rem !important;
}
[data-testid="stFileUploaderDropzone"] button:hover {
  background: #18B391 !important;
  color: #FFFFFF !important;
}
[data-testid="stFileUploaderDropzoneInstructions"] span { font-size: 13px !important; }
/* Checkboxes */
div[data-testid="stCheckbox"] label p,
div[data-testid="stCheckbox"] label span,
div[data-testid="stCheckbox"] [data-testid="stMarkdownContainer"] p {
  color: #1CC29F !important;
}
div[data-testid="stCheckbox"] span[role="checkbox"][aria-checked="true"] {
  background-color: #1CC29F !important;
  border-color: #1CC29F !important;
}
div[data-testid="stCheckbox"] span[role="checkbox"] {
  border-color: #1CC29F !important;
}
div[data-testid="stCheckbox"] svg {
  fill: #FFFFFF !important;
}
</style>
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 10px 16px;margin:8px 0 10px 0;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
  <div style="display:flex;align-items:flex-start;gap:12px;">
    <div style="width:36px;height:36px;border-radius:10px;background:#EAF9F3;border:1px solid #CFEDE2;display:flex;align-items:center;justify-content:center;color:#127A63;font-size:16px;flex:0 0 36px;">&#8679;</div>
    <div>
      <div style="color:#127A63;font-size:13px;font-weight:800;margin-bottom:4px;">Upload feedback CSV</div>
      <div style="color:#2F5E57;font-size:13px;line-height:1.7;">Drag and drop your file or browse. Required: <code>source</code>, <code>text</code>. Optional: <code>date</code>, <code>group_type</code>, <code>url_or_note</code>, <code>id</code>.</div>
      <div style="margin-top:8px;display:flex;gap:8px;flex-wrap:wrap;">
        <span style="background:#F3FBF8;color:#4F6F69;border:1px solid #DCEFEB;border-radius:999px;padding:3px 8px;font-size:11px;font-weight:600;">CSV only</span>
        <span style="background:#F3FBF8;color:#4F6F69;border:1px solid #DCEFEB;border-radius:999px;padding:3px 8px;font-size:11px;font-weight:600;">Public/user-provided data</span>
        <span style="background:#F3FBF8;color:#4F6F69;border:1px solid #DCEFEB;border-radius:999px;padding:3px 8px;font-size:11px;font-weight:600;">No PII</span>
      </div>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)
uploaded = st.file_uploader("Upload feedback CSV", type=["csv"], label_visibility="collapsed")
try:
    if uploaded:
        df = load_feedback_csv(uploaded)
        source_label = "uploaded CSV"
    else:
        df = load_feedback_csv(DATA_PATH)
        source_label = "data/sample_feedback.csv (synthetic sample)"
except Exception as e:
    st.error(f"Could not load CSV: {e}")
    st.stop()

# Handle empty/messy rows safely
if "id" not in df.columns:
    df["id"] = [str(i + 1) for i in range(len(df))]
for col in ["date", "group_type", "url_or_note", "source", "text"]:
    if col not in df.columns:
        df[col] = ""
    df[col] = df[col].astype(str).fillna("").str.strip()
df = df[df["text"] != ""].copy()
df["source"] = df["source"].replace("", "other")
df["group_type"] = df["group_type"].replace("", "unknown")
if df.empty:
    st.error("No valid rows found. Ensure CSV has non-empty 'text' and 'source' columns.")
    st.stop()

# Data quality checks / safety
st.markdown("""
<div style="margin:14px 0 8px 0;">
  <div style="display:flex;align-items:center;gap:10px;margin-bottom:6px;">
    <div style="background:#EAF9F3;color:#127A63;border:1px solid #CFEDE2;border-radius:999px;padding:5px 10px;font-size:11px;font-weight:800;letter-spacing:0.3px;">DATA SAFETY</div>
    <h3 style="margin:0;color:#1CC29F;font-size:1.1rem;">Data quality checks</h3>
  </div>
  <div style="color:#5F7C76;font-size:13px;line-height:1.7;">Recommended before running AI. Review PII, duplicates, source traceability, and low-signal rows.</div>
</div>
""", unsafe_allow_html=True)
pii_df = scan_pii(df)
dup_count = int(df.duplicated(subset=["source", "text"]).sum())
missing_url = int((df["url_or_note"] == "").sum())
short_text = int((df["text"].str.len() < 20).sum())
url_issues = []
for _, row in df.iterrows():
    issues = validate_url_or_note(row.get("url_or_note", ""))
    bad = [i for i in issues if i not in ("note_not_url",)]
    if bad:
        url_issues.append({"id": str(row.get("id","")), "source": str(row.get("source","")), "url_or_note": str(row.get("url_or_note",""))[:120], "issue": ", ".join(bad)})
url_issue_df = pd.DataFrame(url_issues)

def _qcard(label, value, tone="ok"):
    colors = {
        "ok": ("#F7FCFA", "#D7EFE7", "#127A63"),
        "warn": ("#FFF9F2", "#F2DFC9", "#B26A00"),
        "bad": ("#FFF6F6", "#F2D7D7", "#C0392B"),
    }
    bg, bd, fg = colors.get(tone, colors["ok"])
    return f'''<div style="background:{bg};border:1px solid {bd};border-radius:12px;padding:12px 14px;min-height:84px;">
<div style="color:#5F7C76;font-size:12px;font-weight:700;margin-bottom:6px;">{label}</div>
<div style="color:{fg};font-size:28px;font-weight:800;line-height:1;">{value}</div>
</div>'''
q1,q2,q3,q4,q5 = st.columns(5)
q1.markdown(_qcard("Possible PII rows", len(pii_df), "bad" if len(pii_df)>0 else "ok"), unsafe_allow_html=True)
q2.markdown(_qcard("Duplicate rows", dup_count, "warn" if dup_count>0 else "ok"), unsafe_allow_html=True)
q3.markdown(_qcard("Missing URL/note", missing_url, "warn" if missing_url>0 else "ok"), unsafe_allow_html=True)
q4.markdown(_qcard("URL/note issues", len(url_issue_df), "warn" if len(url_issue_df)>0 else "ok"), unsafe_allow_html=True)
q5.markdown(_qcard("Very short text (<20 chars)", short_text, "warn" if short_text>0 else "ok"), unsafe_allow_html=True)

def _styled_table(df, title=None):
    if df is None or df.empty:
        return
    if title:
        st.markdown(f"<div style='color:#127A63;font-size:13px;font-weight:800;margin:6px 0 8px 0;'>{title}</div>", unsafe_allow_html=True)
    cols = list(df.columns)
    thead = "".join([f"<th style='padding:10px 12px;text-align:left;border:1px solid #CFEDE2;background:#E8F8F2;color:#1CC29F;font-size:12px;font-weight:800;'>{c}</th>" for c in cols])
    rows = []
    for _, r in df.iterrows():
        tds = []
        for c in cols:
            val = str(r.get(c, ""))
            val = val.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
            weight = "700" if c == "id" else "500"
            tds.append(f"<td style='padding:10px 12px;border:1px solid #D7EFE7;background:#E8F8F2;color:#1CC29F;font-size:12px;font-weight:{weight};vertical-align:top;line-height:1.6;'>{val}</td>")
        rows.append("<tr>" + "".join(tds) + "</tr>")
    st.markdown(f"""
<div style="overflow:auto;border:1px solid #D7EFE7;border-radius:12px;margin:6px 0 10px 0;">
  <table style="width:100%;border-collapse:collapse;min-width:720px;">
    <thead><tr>{thead}</tr></thead>
    <tbody>{''.join(rows)}</tbody>
  </table>
</div>
""", unsafe_allow_html=True)

st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)
if not pii_df.empty:
    st.error("Possible PII detected. Remove/anonymize these rows before analysis (do not collect UPI IDs, bank details, phone numbers, names, emails, social handles, Aadhaar/PAN/card/account numbers).")
    _styled_table(pii_df, title="Flagged PII rows (review/redact)")
    st.caption("Redaction guidance: replace names/handles with [person], phone/UPI/email with [redacted], and keep only the feedback meaning.")
if dup_count > 0:
    st.warning("Duplicates found (same source+text). You can dedupe before analysis.")
if not url_issue_df.empty:
    st.warning("Some URL/note values look missing/invalid. Use a public https:// URL when possible, or a clear source note.")
    _styled_table(url_issue_df, title="URL/note issues")
if missing_url > 0 and url_issue_df.empty:
    st.warning("Some rows are missing URL/note. Add public source URL or a clear note for evidence traceability.")
if short_text > 0:
    st.info("Some rows are very short; they may produce low-confidence labels.")
st.caption("PII/URL checks are best-effort screening, not a guarantee. Review manually before running AI.")

checks_df = pd.DataFrame([
    {"id": 1, "check": "Possible PII rows", "value": len(pii_df), "status": "Review/redact" if len(pii_df)>0 else "OK"},
    {"id": 2, "check": "Duplicate rows", "value": dup_count, "status": "Can dedupe" if dup_count>0 else "OK"},
    {"id": 3, "check": "Missing URL/note", "value": missing_url, "status": "Add URL/note" if missing_url>0 else "OK"},
    {"id": 4, "check": "URL/note issues", "value": len(url_issue_df), "status": "Fix URL/note" if len(url_issue_df)>0 else "OK"},
    {"id": 5, "check": "Very short text (<20 chars)", "value": short_text, "status": "Review quality" if short_text>0 else "OK"},
])

checks_csv_b64 = base64.b64encode(checks_df.to_csv(index=False).encode("utf-8")).decode()
st.markdown(f"""
<div style="display:flex;gap:10px;flex-wrap:wrap;margin:6px 0 10px 0;">
  <a download="data_quality_checks.csv" href="data:text/csv;base64,{checks_csv_b64}" style="text-decoration:none;">
    <div style="display:inline-flex;align-items:center;gap:10px;background:#FFFFFF;color:#127A63;border:1px solid #BFE3D5;border-radius:10px;padding:10px 14px;font-size:13px;font-weight:700;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
      <span style="display:inline-flex;align-items:center;justify-content:center;width:20px;height:20px;border-radius:6px;background:#EAF9F3;color:#127A63;font-size:12px;">&#8681;</span>
      <span>Download Data quality checks CSV</span>
      <span style="color:#5F7C76;font-size:11px;font-weight:600;">(.csv)</span>
    </div>
  </a>
</div>
""", unsafe_allow_html=True)

opt1, opt2 = st.columns(2)
with opt1:
    dedupe = st.checkbox("Dedupe identical source+text rows", value=True)
with opt2:
    exclude_pii = st.checkbox("Exclude rows flagged as possible PII", value=True)

df_work = dedupe_feedback(df) if dedupe else df.copy()
if exclude_pii:
    pii_ids = set(scan_pii(df_work)["id"].astype(str)) if not scan_pii(df_work).empty else set()
    if pii_ids:
        df_work = df_work[~df_work["id"].astype(str).isin(pii_ids)].copy()

if df_work.empty:
    st.error("No rows left after quality filters. Re-enable rows or fix the CSV.")
    st.stop()

st.success(f"Loaded {len(df)} rows ({len(df_work)} ready for analysis) from {source_label}.")
m1, m2, m3 = st.columns(3)
def _sumcard(label, value, icon="&#9679;"):
    return f"""<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);min-height:92px;">
<div style="display:flex;align-items:center;gap:8px;margin-bottom:8px;">
  <span style="width:24px;height:24px;border-radius:8px;background:#EAF9F3;border:1px solid #CFEDE2;color:#127A63;display:inline-flex;align-items:center;justify-content:center;font-size:12px;">{icon}</span>
  <span style="color:#5F7C76;font-size:12px;font-weight:700;">{label}</span>
</div>
<div style="color:#127A63;font-size:30px;font-weight:800;line-height:1;">{value}</div>
</div>"""
m1.markdown(_sumcard("Rows ready", len(df_work), "&#9634;"), unsafe_allow_html=True)
m2.markdown(_sumcard("Sources", df_work["source"].nunique(), "&#9673;"), unsafe_allow_html=True)
m3.markdown(_sumcard("Group types", df_work["group_type"].replace("", "unknown").nunique(), "&#9707;"), unsafe_allow_html=True)

chart_config = {
    "displaylogo": False,
    "displayModeBar": True,
    "responsive": True,
    "scrollZoom": True,
    "doubleClick": "reset+autosize",
    "modeBarButtonsToRemove": ["lasso2d", "select2d"],
    "toImageButtonOptions": {"format": "png", "filename": "splitwise_discovery_chart", "height": 500, "width": 900, "scale": 2},
}
col_a, col_b = st.columns(2)
with col_a:
    st.markdown("""<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
<div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">Source breakdown</div>
<div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">Where the feedback came from (public/user-provided sources).</div>
</div>""", unsafe_allow_html=True)
    st.markdown("<div style='height:32px'></div>", unsafe_allow_html=True)
    src_df = df_work["source"].value_counts().reset_index()
    src_df.columns = ["source", "count"]
    fig = px.bar(src_df, x="source", y="count", text="count", color_discrete_sequence=["#1CC29F"])
    ymax = max(1, int(src_df["count"].max())) if not src_df.empty else 1
    fig.update_layout(margin=dict(l=10,r=10,t=30,b=10), height=320, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", dragmode="zoom")
    fig.update_traces(marker_line_color="#17B08F", marker_line_width=1, textposition="outside", cliponaxis=False)
    fig.update_xaxes(title_text="", tickfont=dict(color="#5F7C76"))
    fig.update_yaxes(title_text="Count", tickfont=dict(color="#5F7C76"), gridcolor="#E8F3EF", range=[0, ymax * 1.25])
    chart_config["toImageButtonOptions"]["filename"] = "source_breakdown"
    st.plotly_chart(fig, use_container_width=True, config=chart_config)
with col_b:
    st.markdown("""<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
<div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">Group type breakdown</div>
<div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">Which group contexts appear in the feedback sample.</div>
</div>""", unsafe_allow_html=True)
    st.markdown("<div style='height:32px'></div>", unsafe_allow_html=True)
    gt = df_work["group_type"].replace("", "unknown").value_counts().reset_index()
    gt.columns = ["group_type", "count"]
    fig2 = px.bar(gt, x="group_type", y="count", text="count", color_discrete_sequence=["#7AD9C3"])
    ymax2 = max(1, int(gt["count"].max())) if not gt.empty else 1
    fig2.update_layout(margin=dict(l=10,r=10,t=30,b=10), height=320, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", dragmode="zoom")
    fig2.update_traces(marker_line_color="#4FC7A8", marker_line_width=1, textposition="outside", cliponaxis=False)
    fig2.update_xaxes(title_text="", tickfont=dict(color="#5F7C76"))
    fig2.update_yaxes(title_text="Count", tickfont=dict(color="#5F7C76"), gridcolor="#E8F3EF", range=[0, ymax2 * 1.25])
    chart_config["toImageButtonOptions"]["filename"] = "group_type_breakdown"
    st.plotly_chart(fig2, use_container_width=True, config=chart_config)

_styled_table(df_work, title="Sample feedback (ready for analysis)")
sample_csv_b64 = base64.b64encode(df_work.to_csv(index=False).encode("utf-8")).decode()
st.markdown(f"""
<div style="display:flex;gap:10px;flex-wrap:wrap;margin:6px 0 10px 0;">
  <a download="sample_feedback_ready.csv" href="data:text/csv;base64,{sample_csv_b64}" style="text-decoration:none;">
    <div style="display:inline-flex;align-items:center;gap:10px;background:#FFFFFF;color:#127A63;border:1px solid #BFE3D5;border-radius:10px;padding:10px 14px;font-size:13px;font-weight:700;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
      <span style="display:inline-flex;align-items:center;justify-content:center;width:20px;height:20px;border-radius:6px;background:#EAF9F3;color:#127A63;font-size:12px;">&#8681;</span>
      <span>Download Sample feedback CSV</span>
      <span style="color:#5F7C76;font-size:11px;font-weight:600;">(.csv)</span>
    </div>
  </a>
</div>
""", unsafe_allow_html=True)

st.divider()
st.markdown("""
<div style="margin:6px 0 8px 0;">
  <div style="display:flex;align-items:center;gap:10px;margin-bottom:6px;">
    <div style="background:#EAF9F3;color:#127A63;border:1px solid #CFEDE2;border-radius:999px;padding:5px 10px;font-size:11px;font-weight:800;letter-spacing:0.3px;">ANALYSIS</div>
    <h3 style="margin:0;color:#1CC29F;font-size:1.1rem;">Run analysis</h3>
  </div>
  <div style="color:#5F7C76;font-size:13px;line-height:1.7;">Choose how many rows to analyze (cost/quota control), then run AI labeling and synthesis.</div>
</div>
""", unsafe_allow_html=True)
st.markdown("""<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:12px 16px 2px 16px;margin:4px 0 0 0;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
<div style="color:#127A63;font-size:13px;font-weight:800;margin-bottom:2px;">Rows to analyze (cost control / batch cap)</div>
<div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:0;">Start small on free-tier Gemini (e.g. 5-10 rows) to avoid rate limits.</div>
</div>""", unsafe_allow_html=True)
st.markdown("<div style='height:18px'></div>", unsafe_allow_html=True)
max_rows_cap = max(1, min(50, len(df_work)))
if "rows_to_analyze_val" not in st.session_state:
    st.session_state["rows_to_analyze_val"] = min(17, max_rows_cap)
st.session_state["rows_to_analyze_val"] = max(1, min(max_rows_cap, int(st.session_state["rows_to_analyze_val"])))
if max_rows_cap == 1:
    max_rows = 1
    st.caption("Rows to analyze: 1 (only 1 row available)")
else:
    def _dec_rows():
        st.session_state["rows_to_analyze_val"] = max(1, int(st.session_state.get("rows_to_analyze_val", 1)) - 1)
    def _inc_rows():
        cap = max(1, min(50, len(df_work)))
        st.session_state["rows_to_analyze_val"] = min(cap, int(st.session_state.get("rows_to_analyze_val", 1)) + 1)

    c_minus, c_val, c_plus, c_note, _ = st.columns([0.55, 0.9, 0.55, 2.2, 4.8])
    c_minus.button("-", key="rows_dec", use_container_width=True, type="primary", on_click=_dec_rows)
    c_plus.button("+", key="rows_inc", use_container_width=True, type="primary", on_click=_inc_rows)
    with c_val:
        st.markdown(
            f"<div style='text-align:center;padding:8px 10px;border:1px solid #BFE3D5;border-radius:10px;background:#FFFFFF;color:#1CC29F;font-weight:800;font-size:16px;min-height:40px;display:flex;align-items:center;justify-content:center;'>{st.session_state['rows_to_analyze_val']}</div>",
            unsafe_allow_html=True,
        )
    with c_note:
        st.markdown(
            f"<div style='padding:10px 0;color:#5F7C76;font-size:12px;'>of {max_rows_cap} rows (max 50)</div>",
            unsafe_allow_html=True,
        )
    max_rows = st.session_state["rows_to_analyze_val"]
st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)
st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:12px 16px 2px 16px;margin:8px 0 0 0;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
  <div style="display:grid;grid-template-columns:2fr 1fr;gap:16px;">
    <div>
      <div style="color:#127A63;font-size:13px;font-weight:800;margin-bottom:2px;">Gemini model</div>
      <div style="color:#5F7C76;font-size:12px;line-height:1.6;">Use the configured model (or override for testing).</div>
    </div>
    <div>
      <div style="color:#127A63;font-size:13px;font-weight:800;margin-bottom:2px;">Delay between item calls (sec)</div>
      <div style="color:#5F7C76;font-size:12px;line-height:1.6;">Throttle requests to reduce free-tier rate limits.</div>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)
st.markdown("""
<style>
/* Gemini model + Delay inputs */
div[data-testid="stTextInputRootElement"],
div[data-testid="stNumberInputContainer"],
div[data-testid="stNumberInput"] div[data-testid="stTextInputRootElement"],
div[data-testid="stTextInput"] div[data-baseweb="input"],
div[data-testid="stNumberInput"] div[data-baseweb="input"],
div[data-testid="stTextInput"] div[data-baseweb="base-input"],
div[data-testid="stNumberInput"] div[data-baseweb="base-input"] {
  border: 1px solid #1CC29F !important;
  border-radius: 10px !important;
  box-shadow: none !important;
}
div[data-testid="stTextInputRootElement"]:focus-within,
div[data-testid="stNumberInputContainer"]:focus-within,
div[data-testid="stTextInput"] div[data-baseweb="input"]:focus-within,
div[data-testid="stNumberInput"] div[data-baseweb="input"]:focus-within {
  border-color: #1CC29F !important;
  box-shadow: 0 0 0 1px #1CC29F !important;
}
input[data-testid="stTextInputField"][aria-label="Gemini model"],
input[data-testid="stNumberInputField"][aria-label="Delay between item calls (sec)"],
div[data-testid="stTextInput"] input,
div[data-testid="stNumberInput"] input {
  color: #1CC29F !important;
  -webkit-text-fill-color: #1CC29F !important;
  caret-color: #1CC29F !important;
}
div[data-testid="stNumberInput"] button svg {
  fill: #1CC29F !important;
  color: #1CC29F !important;
}
/* Analyze progress/status */
div[data-testid="stProgressBarTrack"] {
  background-color: #D7EFE7 !important;
}
div[data-testid="stProgressBarTrack"] > div {
  background-color: #1CC29F !important;
}
div[data-testid="stProgress"] > div > div > div > div {
  background-color: #1CC29F !important;
}
div[data-testid="stProgress"] p {
  color: #1CC29F !important;
}
</style>
""", unsafe_allow_html=True)
c_model, c_delay = st.columns([2,1])
with c_model:
    model_name = st.text_input("Gemini model", value=default_discovery_model(), label_visibility="collapsed", key="gemini_model_input")
with c_delay:
    delay_seconds = st.number_input("Delay between item calls (sec)", min_value=0.0, max_value=60.0, value=8.0, step=0.5, help="Helps avoid free-tier RPM limits. For Gemini free tier, 8-15 sec is safer.", label_visibility="collapsed", key="delay_seconds_input")
b1, b2, b3 = st.columns([1.2, 1.2, 2.6])
with b1:
    run = st.button("Analyze sample/batch", type="primary", use_container_width=True)
with b2:
    clear_run = st.button("Clear Analyze sample/batch", type="primary", use_container_width=True)

if clear_run:
    st.session_state.pop("discovery_result", None)
    st.rerun()

if run:
    if not has_api_key():
        st.error("Missing GEMINI_API_KEY. Add it to .streamlit/secrets.toml or use the sample run below.")
    else:
        items = df_to_items(df_work.head(max_rows))
        analyses = []
        raw_items = []
        prog = st.progress(0)
        status = st.empty()
        stop_batch = False
        for i, item in enumerate(items, start=1):
            status.markdown(f"<div style='color:#1CC29F;font-weight:700;font-size:14px;'>Analyzing {i}/{len(items)}: {item.id}</div>", unsafe_allow_html=True)
            attempts = 0
            while True:
                attempts += 1
                try:
                    analysis, raw = analyze_item(item, model_name=model_name)
                    analyses.append(analysis)
                    raw_items.append({"id": item.id, "raw": raw, "parsed": analysis.model_dump()})
                    break
                except Exception as e:
                    msg = str(e).lower()
                    is_rate = "429" in msg or "resourceexhausted" in msg or "quota" in msg or "rate limit" in msg
                    if is_rate and attempts < 3:
                        wait_s = 35 if attempts == 1 else 60
                        status.markdown(f"<div style='color:#1CC29F;font-weight:700;font-size:14px;'>Rate/quota limit hit for item {item.id}. Waiting {wait_s}s then retrying ({attempts}/2)...</div>", unsafe_allow_html=True)
                        time.sleep(wait_s)
                        continue
                    raw_items.append({"id": item.id, "error": str(e)})
                    if is_rate:
                        st.warning(f"Rate/quota limit hit. Stopped batch early after retries. Wait ~1 minute, reduce rows (5-10), increase delay (8-15s), or use a model with available quota. Details: {e}")
                        stop_batch = True
                    else:
                        st.warning(f"Item {item.id} failed: {e}")
                    break
            if stop_batch:
                break
            prog.progress(i / len(items))
            if delay_seconds > 0 and i < len(items):
                time.sleep(delay_seconds)
        if not analyses:
            last_err = next((r.get("error") for r in reversed(raw_items) if r.get("error")), "")
            st.error("No items were analyzed successfully (likely Gemini quota/rate limit or model access issue). Try: wait 1-2 minutes, set delay to 10-15s, reduce rows to 3-5, or use a Gemini model with available quota/API access." + (f" Last error: {last_err}" if last_err else ""))
        else:
            status.markdown("<div style='color:#1CC29F;font-weight:700;font-size:14px;'>Synthesizing themes and opportunities...</div>", unsafe_allow_html=True)
            if delay_seconds > 0 and len(analyses) > 1:
                time.sleep(min(delay_seconds, 10))
            try:
                synthesis, synthesis_raw = synthesize(analyses, model_name=model_name)
                result = {
                    "run_at_utc": datetime.now(timezone.utc).isoformat(),
                    "model": model_name,
                    "source": source_label,
                    "rows_loaded": len(df),
                    "rows_ready": len(df_work),
                    "rows_analyzed": len(analyses),
                    "analyses": [a.model_dump() for a in analyses],
                    "synthesis": synthesis.model_dump(),
                    "synthesis_raw": synthesis_raw,
                    "item_raw": raw_items,
                }
                st.session_state["discovery_result"] = result
                Path("data/last_discovery_run.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
                ts = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
                Path(f"data/discovery_run_{ts}.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
                st.success("Analysis complete. Saved to session, data/last_discovery_run.json, and a timestamped run JSON.")
            except Exception as e:
                err = str(e)
                partial = {
                    "run_at_utc": datetime.now(timezone.utc).isoformat(),
                    "model": model_name,
                    "source": source_label,
                    "rows_loaded": len(df),
                    "rows_ready": len(df_work),
                    "rows_analyzed": len(analyses),
                    "analyses": [a.model_dump() for a in analyses],
                    "synthesis": {"themes": [], "opportunity_areas": [], "segments": [], "unknowns_and_biases": ["Synthesis failed; partial item analyses only."], "recommended_focus": ""},
                    "synthesis_error": err,
                    "item_raw": raw_items,
                }
                st.session_state["discovery_result"] = partial
                Path("data/last_discovery_run_partial.json").write_text(json.dumps(partial, ensure_ascii=False, indent=2), encoding="utf-8")
                if "429" in err.lower() or "quota" in err.lower() or "rate limit" in err.lower() or "resourceexhausted" in err.lower():
                    st.error("Gemini quota/rate limit hit during synthesis. Partial per-item analyses were saved. Wait ~1 minute and retry with fewer rows (or use demo mode).")
                else:
                    st.error(f"Synthesis failed: {err}")

# Saved run management
st.markdown("""
<div style="margin:14px 0 8px 0;">
  <div style="display:flex;align-items:center;gap:10px;margin-bottom:6px;">
    <div style="background:#EAF9F3;color:#127A63;border:1px solid #CFEDE2;border-radius:999px;padding:5px 10px;font-size:11px;font-weight:800;letter-spacing:0.3px;">RUN HISTORY</div>
    <h3 style="margin:0;color:#1CC29F;font-size:1.1rem;">Saved runs</h3>
  </div>
  <div style="color:#5F7C76;font-size:13px;line-height:1.7;">Load or download previous discovery runs (timestamped JSON files).</div>
</div>
""", unsafe_allow_html=True)
run_files = sorted(Path("data").glob("discovery_run*.json"), key=lambda p: p.stat().st_mtime, reverse=True)
last = Path("data/last_discovery_run.json")
if last.exists() and last not in run_files:
    run_files = [last] + run_files
if not run_files:
    st.markdown("""<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:12px;padding:12px 14px;color:#5F7C76;font-size:13px;">No saved runs yet.</div>""", unsafe_allow_html=True)
    if st.button("Load demo result", type="primary", key="load_demo_result_no_runs"):
        st.session_state["discovery_result"] = {
                        "run_at_utc": "demo",
                        "model": "demo",
                        "source": "demo",
                        "rows_analyzed": 5,
                        "analyses": [
                            {"item_id":"1","themes":["outside-app settlement not recorded"],"journey_stage":"confirm","role":"payer","group_type":"trip","settles_fast_signal":"slow","pain_point":"Paid outside app but not recorded; balance looks open.","quote":"two people still haven't settled after 3 weeks","suggested_opportunity":"Personal checklist to confirm payment record","confidence_0_1":0.86},
                            {"item_id":"2","themes":["trust/confusion about split"],"journey_stage":"check_balance","role":"payer","group_type":"flatmates","settles_fast_signal":"slow","pain_point":"Settlement status is unclear because people mark settled in chat but not in app.","quote":"mark things as settled in chat and forget to actually pay","suggested_opportunity":"Clarify what 'settled' means and show missing record","confidence_0_1":0.83},
                            {"item_id":"4","themes":["split math confusion"],"journey_stage":"add_expense","role":"payer","group_type":"trip","settles_fast_signal":"slow","pain_point":"Wrong split blocked payment until fixed.","quote":"split looked wrong because someone was added twice","suggested_opportunity":"Pre-settlement split verification","confidence_0_1":0.88},
                            {"item_id":"7","themes":["social awkwardness","reminder hesitation"],"journey_stage":"settle","role":"ower","group_type":"friends","settles_fast_signal":"slow","pain_point":"User delays settling due to awkwardness and forgetfulness.","quote":"I'll GPay later and then it stays open forever","suggested_opportunity":"User-side next-step plan (no nudges)","confidence_0_1":0.8},
                            {"item_id":"9","themes":["pending settlement visibility"],"journey_stage":"check_balance","role":"ower","group_type":"trip","settles_fast_signal":"unclear","pain_point":"Pending settlements make balance hard to trust.","quote":"I can't tell if it's pending or actually done","suggested_opportunity":"Pending-vs-recorded status clarity","confidence_0_1":0.79},
                        ],
                        "synthesis": {
                            "themes": [
                                {"theme_id":"T1","theme_name":"Trust/confusion about split","description":"Users delay paying when splits or inclusion look wrong.","journey_stage":"check_balance","sentiment":"negative","settlement_impact_hypothesis":"Low trust delays settlement beyond 7 days.","confidence_0_1":0.82},
                                {"theme_id":"T2","theme_name":"Social awkwardness","description":"Payers avoid asking; owers defer.","journey_stage":"other","sentiment":"negative","settlement_impact_hypothesis":"Awkwardness creates delay even when amount is known.","confidence_0_1":0.78},
                                {"theme_id":"T3","theme_name":"Outside-app settlement not recorded","description":"UPI/cash paid but not marked in app, making balances look unsettled.","journey_stage":"confirm","sentiment":"mixed","settlement_impact_hypothesis":"Inflates open balances and obscures true settlement.","confidence_0_1":0.84},
                                {"theme_id":"T4","theme_name":"Low urgency for small/unclear amounts","description":"Small or unclear amounts are deprioritized after trips/events.","journey_stage":"settle","sentiment":"neutral","settlement_impact_hypothesis":"Small ambiguous amounts remain open past 7 days.","confidence_0_1":0.7},
                            ],
                            "opportunity_areas": [
                                {"name":"Pre-settlement clarity & trust check","affected_metric_step":"Participants see/understand and trust balance","evidence_count":9,"why_it_matters":"If users doubt the number, they wait to ask or verify before paying.","confidence_0_1":0.8,"sample_quotes":["I didn't trust the number...","split looked wrong because someone was added twice"]},
                                {"name":"Post-payment recording friction","affected_metric_step":"Settlement recorded/confirmed","evidence_count":6,"why_it_matters":"Settlements happen outside but remain open in-app.","confidence_0_1":0.79,"sample_quotes":["paid by UPI directly they don't always record it","forgot to mark settled for 10 days"]},
                                {"name":"User-side settlement planning (no nudges)","affected_metric_step":"Ower decides to settle now","evidence_count":7,"why_it_matters":"Users need a personal, non-socially-awkward way to decide and act on their own share.","confidence_0_1":0.72,"sample_quotes":["don't want to look cheap reminding friends","I'll GPay later and then it stays open forever"]},
                            ],
                            "segments":["Trip groups (high amount, post-event dropoff)","Flatmates (recurring, mixed norms)","Colleagues (small amounts)","Couples/family (netting/visibility issues)"],
                            "unknowns_and_biases":["Public posts over-represent complaints; quietly settled expenses leave little trace.","Sample is small/synthetic; no in-app behavioral data.","No direct timing data for expenses settled within 7 days.","Self-reported group types may be ambiguous."],
                            "recommended_focus":"Pre-settlement clarity & trust check for trip/flatmate expenses: help the current user verify what they owe and take a personal next action without nudging others."
                        }
                    }
        st.rerun()
else:
    if st.button("Load demo result", type="primary", key="load_demo_result_saved_runs"):
        st.session_state["discovery_result"] = {
                        "run_at_utc": "demo",
                        "model": "demo",
                        "source": "demo",
                        "rows_analyzed": 5,
                        "analyses": [
                            {"item_id":"1","themes":["outside-app settlement not recorded"],"journey_stage":"confirm","role":"payer","group_type":"trip","settles_fast_signal":"slow","pain_point":"Paid outside app but not recorded; balance looks open.","quote":"two people still haven't settled after 3 weeks","suggested_opportunity":"Personal checklist to confirm payment record","confidence_0_1":0.86},
                            {"item_id":"2","themes":["trust/confusion about split"],"journey_stage":"check_balance","role":"payer","group_type":"flatmates","settles_fast_signal":"slow","pain_point":"Settlement status is unclear because people mark settled in chat but not in app.","quote":"mark things as settled in chat and forget to actually pay","suggested_opportunity":"Clarify what 'settled' means and show missing record","confidence_0_1":0.83},
                            {"item_id":"4","themes":["split math confusion"],"journey_stage":"add_expense","role":"payer","group_type":"trip","settles_fast_signal":"slow","pain_point":"Wrong split blocked payment until fixed.","quote":"split looked wrong because someone was added twice","suggested_opportunity":"Pre-settlement split verification","confidence_0_1":0.88},
                            {"item_id":"7","themes":["social awkwardness","reminder hesitation"],"journey_stage":"settle","role":"ower","group_type":"friends","settles_fast_signal":"slow","pain_point":"User delays settling due to awkwardness and forgetfulness.","quote":"I'll GPay later and then it stays open forever","suggested_opportunity":"User-side next-step plan (no nudges)","confidence_0_1":0.8},
                            {"item_id":"9","themes":["pending settlement visibility"],"journey_stage":"check_balance","role":"ower","group_type":"trip","settles_fast_signal":"unclear","pain_point":"Pending settlements make balance hard to trust.","quote":"I can't tell if it's pending or actually done","suggested_opportunity":"Pending-vs-recorded status clarity","confidence_0_1":0.79},
                        ],
                        "synthesis": {
                            "themes": [
                                {"theme_id":"T1","theme_name":"Trust/confusion about split","description":"Users delay paying when splits or inclusion look wrong.","journey_stage":"check_balance","sentiment":"negative","settlement_impact_hypothesis":"Low trust delays settlement beyond 7 days.","confidence_0_1":0.82},
                                {"theme_id":"T2","theme_name":"Social awkwardness","description":"Payers avoid asking; owers defer.","journey_stage":"other","sentiment":"negative","settlement_impact_hypothesis":"Awkwardness creates delay even when amount is known.","confidence_0_1":0.78},
                                {"theme_id":"T3","theme_name":"Outside-app settlement not recorded","description":"UPI/cash paid but not marked in app, making balances look unsettled.","journey_stage":"confirm","sentiment":"mixed","settlement_impact_hypothesis":"Inflates open balances and obscures true settlement.","confidence_0_1":0.84},
                                {"theme_id":"T4","theme_name":"Low urgency for small/unclear amounts","description":"Small or unclear amounts are deprioritized after trips/events.","journey_stage":"settle","sentiment":"neutral","settlement_impact_hypothesis":"Small ambiguous amounts remain open past 7 days.","confidence_0_1":0.7},
                            ],
                            "opportunity_areas": [
                                {"name":"Pre-settlement clarity & trust check","affected_metric_step":"Participants see/understand and trust balance","evidence_count":9,"why_it_matters":"If users doubt the number, they wait to ask or verify before paying.","confidence_0_1":0.8,"sample_quotes":["I didn't trust the number...","split looked wrong because someone was added twice"]},
                                {"name":"Post-payment recording friction","affected_metric_step":"Settlement recorded/confirmed","evidence_count":6,"why_it_matters":"Settlements happen outside but remain open in-app.","confidence_0_1":0.79,"sample_quotes":["paid by UPI directly they don't always record it","forgot to mark settled for 10 days"]},
                                {"name":"User-side settlement planning (no nudges)","affected_metric_step":"Ower decides to settle now","evidence_count":7,"why_it_matters":"Users need a personal, non-socially-awkward way to decide and act on their own share.","confidence_0_1":0.72,"sample_quotes":["don't want to look cheap reminding friends","I'll GPay later and then it stays open forever"]},
                            ],
                            "segments":["Trip groups (high amount, post-event dropoff)","Flatmates (recurring, mixed norms)","Colleagues (small amounts)","Couples/family (netting/visibility issues)"],
                            "unknowns_and_biases":["Public posts over-represent complaints; quietly settled expenses leave little trace.","Sample is small/synthetic; no in-app behavioral data.","No direct timing data for expenses settled within 7 days.","Self-reported group types may be ambiguous."],
                            "recommended_focus":"Pre-settlement clarity & trust check for trip/flatmate expenses: help the current user verify what they owe and take a personal next action without nudging others."
                        }
                    }
        st.rerun()
    st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)
    st.markdown("""<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:12px 16px 2px 16px;margin:4px 0 0 0;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
<div style="color:#127A63;font-size:13px;font-weight:800;margin-bottom:2px;">Select a saved run</div>
<div style="color:#5F7C76;font-size:12px;line-height:1.6;">Choose a previous run JSON to download or load into the view.</div>
</div>""", unsafe_allow_html=True)
    st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)
    labels = [f.name for f in run_files[:20]]
    st.markdown("""<style>
    .st-key-saved_run_select [data-baseweb="select"] > div,
    .st-key-saved_run_select [role="group"],
    .st-key-saved_run_select .react-aria-ComboBox > div {
        border:1px solid #1CC29F !important;
        background:#FFFFFF !important;
        box-shadow:none !important;
        border-radius:10px !important;
    }
    .st-key-saved_run_select [data-baseweb="select"] *,
    .st-key-saved_run_select [data-baseweb="select"] span,
    .st-key-saved_run_select [data-baseweb="select"] input,
    .st-key-saved_run_select [data-baseweb="select"] [class*="singleValue"],
    .st-key-saved_run_select [data-baseweb="select"] [class*="placeholder"],
    .st-key-saved_run_select input,
    .st-key-saved_run_select div {
        color:#1CC29F !important;
        -webkit-text-fill-color:#1CC29F !important;
    }
    .st-key-saved_run_select svg {
        fill:#1CC29F !important;
        color:#1CC29F !important;
    }
    .st-key-saved_run_select [role="group"]:focus-within {
        border-color:#1CC29F !important;
        box-shadow:0 0 0 1px #1CC29F !important;
    }
    div[data-baseweb="popover"] > div,
    div[data-baseweb="menu"],
    [role="listbox"],
    div[data-baseweb="popover"] [role="listbox"],
    div[data-baseweb="popover"] ul {
        border:1px solid #1CC29F !important;
        border-radius:10px !important;
    }
    div[data-baseweb="popover"] svg {
        fill:#1CC29F !important;
        color:#1CC29F !important;
    }
    </style>""", unsafe_allow_html=True)
    st.markdown("""<style>
    /* saved run listbox options (broad fallback) */
    [role="listbox"],
    div[data-baseweb="popover"] ul,
    div[data-baseweb="menu"],
    div[data-baseweb="menu"] ul {
      background-color: #FFFFFF !important;
    }
    [role="listbox"] [role="option"],
    [role="listbox"] li,
    [role="listbox"] li > *,
    div[data-baseweb="popover"] [role="option"],
    div[data-baseweb="popover"] li,
    div[data-baseweb="popover"] li > * {
      color:#1CC29F !important;
      -webkit-text-fill-color:#1CC29F !important;
      background-color: transparent !important;
      background: transparent !important;
      background-image: none !important;
    }
    [role="listbox"] [role="option"]:not(:hover):not([data-highlighted="true"]),
    [role="listbox"] li:not(:hover):not([data-highlighted="true"]),
    div[data-baseweb="popover"] [role="option"]:not(:hover):not([data-highlighted="true"]),
    div[data-baseweb="popover"] li:not(:hover):not([data-highlighted="true"]),
    [role="listbox"] [role="option"]:not(:hover):not([data-highlighted="true"]) *,
    [role="listbox"] li:not(:hover):not([data-highlighted="true"]) *,
    div[data-baseweb="popover"] [role="option"]:not(:hover):not([data-highlighted="true"]) *,
    div[data-baseweb="popover"] li:not(:hover):not([data-highlighted="true"]) * {
      background-color: transparent !important;
      background: transparent !important;
    }
    [role="listbox"] [role="option"]:hover,
    [role="listbox"] [role="option"]:hover *,
    [role="listbox"] li:hover,
    [role="listbox"] li:hover *,
    div[data-baseweb="popover"] [role="option"]:hover,
    div[data-baseweb="popover"] [role="option"]:hover *,
    div[data-baseweb="popover"] li:hover,
    div[data-baseweb="popover"] li:hover *,
    [role="listbox"] [role="option"][data-highlighted="true"],
    [role="listbox"] [role="option"][data-highlighted="true"] *,
    [role="listbox"] li[data-highlighted="true"],
    [role="listbox"] li[data-highlighted="true"] *,
    div[data-baseweb="popover"] [role="option"][data-highlighted="true"],
    div[data-baseweb="popover"] [role="option"][data-highlighted="true"] *,
    div[data-baseweb="popover"] li[data-highlighted="true"],
    div[data-baseweb="popover"] li[data-highlighted="true"] * {
      background-color: #E8F8F2 !important;
      background: #E8F8F2 !important;
      background-image: none !important;
      color:#1CC29F !important;
      -webkit-text-fill-color:#1CC29F !important;
    }
    </style>""", unsafe_allow_html=True)
    sel = st.selectbox("Select a saved run", labels, index=0, label_visibility="collapsed", key="saved_run_select")
    sel_path = Path("data") / sel
    if sel_path.exists():
        run_bytes = sel_path.read_bytes()
        d1, d2 = st.columns([1.2, 1.2])
        with d1:
            run_b64 = base64.b64encode(run_bytes).decode()
            st.markdown(f"""
<a download="{sel}" href="data:application/json;base64,{run_b64}" style="text-decoration:none;">
  <div style="display:inline-flex;align-items:center;gap:10px;background:#FFFFFF;color:#127A63;border:1px solid #BFE3D5;border-radius:10px;padding:10px 14px;font-size:13px;font-weight:700;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin:2px 0 10px 0;">
    <span style="display:inline-flex;align-items:center;justify-content:center;width:20px;height:20px;border-radius:6px;background:#EAF9F3;color:#127A63;font-size:12px;">&#8681;</span>
    <span>Download selected run JSON</span>
    <span style="color:#5F7C76;font-size:11px;font-weight:600;">(.json)</span>
  </div>
</a>""", unsafe_allow_html=True)
        with d2:
            if st.button("Load selected run into view", type="primary", use_container_width=True):
                try:
                    st.session_state["discovery_result"] = json.loads(run_bytes.decode("utf-8"))
                    st.success(f"Loaded {sel}")
                except Exception as e:
                    st.error(f"Could not load run: {e}")

# Demo/sample result for no-key mode
if "discovery_result" not in st.session_state:
    st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-left:5px solid #1CC29F;border-radius:14px;padding:14px 16px;margin:8px 0 10px 0;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
  <div style="display:flex;align-items:center;gap:8px;margin-bottom:6px;">
    <div style="background:#EAF9F3;color:#127A63;border:1px solid #CFEDE2;border-radius:999px;padding:4px 9px;font-size:10px;font-weight:800;letter-spacing:0.3px;">DEMO MODE</div>
    <div style="color:#127A63;font-size:14px;font-weight:800;">No live run yet</div>
  </div>
  <div style="color:#2F5E57;font-size:13px;line-height:1.7;">You can load a demo result (includes per-item analyses + synthesis) from the <b>Saved runs</b> section above.</div>
</div>
""", unsafe_allow_html=True)

result = st.session_state.get("discovery_result")
if result:
    st.markdown("<div style='height:6px'></div>", unsafe_allow_html=True)
    st.markdown("""
<div style="margin:14px 0 10px 0;">
  <div style="display:flex;align-items:center;gap:10px;margin-bottom:6px;">
    <div style="background:#EAF9F3;color:#127A63;border:1px solid #CFEDE2;border-radius:999px;padding:5px 10px;font-size:11px;font-weight:800;letter-spacing:0.3px;">RESULTS</div>
    <h3 style="margin:0;color:#1CC29F;font-size:1.1rem;">Synthesis</h3>
  </div>
  <div style="color:#5F7C76;font-size:13px;line-height:1.7;">AI-generated summary of themes, opportunity areas, and evidence from the analyzed feedback rows.</div>
</div>
""", unsafe_allow_html=True)
    if result.get("synthesis_error"):
        st.warning("Showing partial results (per-item analyses). Synthesis failed due to an API/quota error; retry later or use demo mode.")
    _m_rows = result.get("rows_analyzed", 0)
    _m_model = str(result.get("model", "n/a"))
    _m_source = str(result.get("source", "n/a"))
    _m_run = str(result.get("run_at_utc", "n/a"))[:19]
    st.markdown(f"""
<div style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin:6px 0 10px 0;">
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
    <div style="color:#127A63;font-size:11px;font-weight:800;letter-spacing:0.4px;text-transform:uppercase;margin-bottom:6px;">Rows analyzed</div>
    <div style="color:#1CC29F;font-size:28px;font-weight:800;line-height:1.1;">{_m_rows}</div>
  </div>
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
    <div style="color:#127A63;font-size:11px;font-weight:800;letter-spacing:0.4px;text-transform:uppercase;margin-bottom:6px;">Model</div>
    <div style="color:#1CC29F;font-size:18px;font-weight:800;line-height:1.25;word-break:break-word;">{_m_model}</div>
  </div>
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
    <div style="color:#127A63;font-size:11px;font-weight:800;letter-spacing:0.4px;text-transform:uppercase;margin-bottom:6px;">Source</div>
    <div style="color:#1CC29F;font-size:15px;font-weight:700;line-height:1.35;word-break:break-word;">{_m_source}</div>
  </div>
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
    <div style="color:#127A63;font-size:11px;font-weight:800;letter-spacing:0.4px;text-transform:uppercase;margin-bottom:6px;">Run (UTC)</div>
    <div style="color:#1CC29F;font-size:18px;font-weight:800;line-height:1.25;word-break:break-word;">{_m_run}</div>
  </div>
</div>
""", unsafe_allow_html=True)
    syn = result["synthesis"]
    def _esc(x):
        return str(x).replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
    _focus = _esc(syn.get('recommended_focus',''))
    st.markdown(f"""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-left:5px solid #1CC29F;border-radius:14px;padding:16px 18px;margin:8px 0 12px 0;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
  <div style="display:flex;align-items:center;gap:8px;margin-bottom:8px;">
    <div style="background:#EAF9F3;color:#127A63;border:1px solid #CFEDE2;border-radius:999px;padding:4px 9px;font-size:10px;font-weight:800;letter-spacing:0.3px;">RECOMMENDED FOCUS</div>
  </div>
  <div style="color:#2F5E57;font-size:14px;line-height:1.75;">{_focus}</div>
</div>
""", unsafe_allow_html=True)

    _biases = syn.get("unknowns_and_biases", []) or []
    _bias_items = "".join([f"<li style='margin-bottom:8px;color:#2F5E57;line-height:1.7;'>{_esc(b)}</li>" for b in _biases])
    st.markdown(f"""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:16px 18px;margin:0 0 12px 0;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
  <div style="display:flex;align-items:center;gap:8px;margin-bottom:10px;">
    <div style="background:#FFF8E8;color:#8A6508;border:1px solid #F3E2A8;border-radius:999px;padding:4px 9px;font-size:10px;font-weight:800;letter-spacing:0.3px;">REQUIRED</div>
    <div style="color:#127A63;font-size:14px;font-weight:800;">Unknowns / biases</div>
  </div>
  <ul style="margin:0;padding-left:18px;">{_bias_items}</ul>
</div>
""", unsafe_allow_html=True)

    tdf = pd.DataFrame(syn.get("themes", []))
    if not tdf.empty:
        st.markdown("""
<div style="margin:14px 0 8px 0;">
  <div style="display:flex;align-items:center;gap:10px;margin-bottom:6px;">
    <div style="background:#EAF9F3;color:#127A63;border:1px solid #CFEDE2;border-radius:999px;padding:5px 10px;font-size:11px;font-weight:800;letter-spacing:0.3px;">THEMES</div>
    <h3 style="margin:0;color:#1CC29F;font-size:1.05rem;">Themes</h3>
  </div>
  <div style="color:#5F7C76;font-size:13px;line-height:1.7;">Key patterns from feedback, with journey stage, sentiment, and settlement impact hypothesis.</div>
</div>
""", unsafe_allow_html=True)
        _styled_table(tdf, title=None)
        themes_csv_b64 = base64.b64encode(tdf.to_csv(index=False).encode("utf-8")).decode()
        st.markdown(f"""
<div style="display:flex;gap:10px;flex-wrap:wrap;margin:6px 0 10px 0;">
  <a download="discovery_themes.csv" href="data:text/csv;base64,{themes_csv_b64}" style="text-decoration:none;">
    <div style="display:inline-flex;align-items:center;gap:10px;background:#FFFFFF;color:#127A63;border:1px solid #BFE3D5;border-radius:10px;padding:10px 14px;font-size:13px;font-weight:700;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
      <span style="display:inline-flex;align-items:center;justify-content:center;width:20px;height:20px;border-radius:6px;background:#EAF9F3;color:#127A63;font-size:12px;">&#8681;</span>
      <span>Download themes CSV</span>
      <span style="color:#5F7C76;font-size:11px;font-weight:600;">(.csv)</span>
    </div>
  </a>
</div>
""", unsafe_allow_html=True)

    odf = pd.DataFrame(syn.get("opportunity_areas", []))
    if not odf.empty:
        odf = odf.copy()
        # Transparent proxy ranking (not causal impact): evidence x confidence.
        odf["evidence_count"] = pd.to_numeric(odf.get("evidence_count", 0), errors="coerce").fillna(0)
        odf["confidence_0_1"] = pd.to_numeric(odf.get("confidence_0_1", 0), errors="coerce").fillna(0)
        odf["impact_proxy_score"] = (odf["evidence_count"] * odf["confidence_0_1"]).round(2)
        max_score = float(odf["impact_proxy_score"].max()) if len(odf) else 0.0
        def _priority(score):
            if max_score <= 0: return "Low"
            ratio = score / max_score
            if ratio >= 0.67: return "High"
            if ratio >= 0.34: return "Medium"
            return "Low"
        odf["7_day_priority"] = odf["impact_proxy_score"].apply(_priority)
        odf = odf.sort_values(["impact_proxy_score", "evidence_count", "confidence_0_1"], ascending=False)
        st.markdown("""
<div style="margin:14px 0 8px 0;">
  <div style="display:flex;align-items:center;gap:10px;margin-bottom:6px;">
    <div style="background:#EAF9F3;color:#127A63;border:1px solid #CFEDE2;border-radius:999px;padding:5px 10px;font-size:11px;font-weight:800;letter-spacing:0.3px;">OPPORTUNITIES</div>
    <h3 style="margin:0;color:#1CC29F;font-size:1.05rem;">Opportunity areas (ranked)</h3>
  </div>
  <div style="color:#5F7C76;font-size:13px;line-height:1.7;">7-day impact proxy (transparent): <b>impact_proxy_score = evidence_count x confidence_0_1</b>. Priority band is relative (High/Medium/Low). Validate with real 7-day settlement data / Evidence Log before claiming impact.</div>
</div>
""", unsafe_allow_html=True)
        show_cols = [c for c in ["name","affected_metric_step","evidence_count","confidence_0_1","impact_proxy_score","7_day_priority","why_it_matters","sample_quotes"] if c in odf.columns]
        opp_view = odf[show_cols].copy()
        _styled_table(opp_view, title=None)
        opp_csv_b64 = base64.b64encode(opp_view.to_csv(index=False).encode("utf-8")).decode()
        st.markdown(f"""
<div style="display:flex;gap:10px;flex-wrap:wrap;margin:6px 0 10px 0;">
  <a download="discovery_opportunity_areas.csv" href="data:text/csv;base64,{opp_csv_b64}" style="text-decoration:none;">
    <div style="display:inline-flex;align-items:center;gap:10px;background:#FFFFFF;color:#127A63;border:1px solid #BFE3D5;border-radius:10px;padding:10px 14px;font-size:13px;font-weight:700;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
      <span style="display:inline-flex;align-items:center;justify-content:center;width:20px;height:20px;border-radius:6px;background:#EAF9F3;color:#127A63;font-size:12px;">&#8681;</span>
      <span>Download Opportunity areas CSV</span>
      <span style="color:#5F7C76;font-size:11px;font-weight:600;">(.csv)</span>
    </div>
  </a>
</div>
""", unsafe_allow_html=True)
        st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">Opportunity ranking</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">7-day impact proxy = evidence_count x confidence_0_1 (relative priority band).</div>
</div>
""", unsafe_allow_html=True)
        st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
        fig = px.bar(
            odf,
            x="name",
            y="impact_proxy_score",
            color="7_day_priority",
            text="impact_proxy_score",
            hover_data=["evidence_count", "confidence_0_1", "affected_metric_step"],
            color_discrete_map={"High": "#1CC29F", "Medium": "#7AD9C3", "Low": "#D7EFE7"},
            category_orders={"7_day_priority": ["High", "Medium", "Low"]},
        )
        ymax_opp = max(1.0, float(pd.to_numeric(odf["impact_proxy_score"], errors="coerce").fillna(0).max())) if not odf.empty else 1.0
        fig.update_layout(
            margin=dict(l=10, r=10, t=20, b=10),
            height=340,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            dragmode="zoom",
            legend_title_text="Priority",
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0, font=dict(color="#5F7C76")),
        )
        fig.update_traces(marker_line_color="#17B08F", marker_line_width=1, textposition="outside", cliponaxis=False)
        fig.update_xaxes(title_text="", tickfont=dict(color="#5F7C76"))
        fig.update_yaxes(title_text="Impact proxy score", tickfont=dict(color="#5F7C76"), gridcolor="#E8F3EF", range=[0, ymax_opp * 1.25])
        _chart_cfg = dict(chart_config) if "chart_config" in globals() or "chart_config" in locals() else {"displaylogo": False, "responsive": True}
        _chart_cfg.setdefault("toImageButtonOptions", {})
        _chart_cfg["toImageButtonOptions"]["filename"] = "opportunity_ranking_impact_proxy"
        st.plotly_chart(fig, use_container_width=True, config=_chart_cfg)

        st.markdown("""
<div style="margin:14px 0 8px 0;">
  <div style="display:flex;align-items:center;gap:10px;margin-bottom:6px;">
    <div style="background:#EAF9F3;color:#127A63;border:1px solid #CFEDE2;border-radius:999px;padding:5px 10px;font-size:11px;font-weight:800;letter-spacing:0.3px;">EVIDENCE</div>
    <h3 style="margin:0;color:#1CC29F;font-size:1.05rem;">Evidence quotes</h3>
  </div>
  <div style="color:#5F7C76;font-size:13px;line-height:1.7;">Sample quotes supporting each ranked opportunity area.</div>
</div>
""", unsafe_allow_html=True)
        def _escq(x):
            return str(x).replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
        for _, row in odf.iterrows():
            quotes = row.get("sample_quotes", []) or []
            if isinstance(quotes, str):
                quotes = [quotes]
            if quotes:
                name = _escq(row.get('name',''))
                items = "".join([f"<div style='padding:10px 12px;border-left:3px solid #1CC29F;background:#F7FCFA;border-radius:8px;margin-top:8px;color:#2F5E57;font-size:13px;line-height:1.7;'>\"{_escq(q)}\"</div>" for q in quotes if str(q).strip()])
                st.markdown(f"""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px;margin:0 0 10px 0;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
  <div style="color:#127A63;font-size:14px;font-weight:800;">{name}</div>
  {items}
</div>
""", unsafe_allow_html=True)

    adf = pd.DataFrame(result.get("analyses", []))
    if not adf.empty:
        st.markdown("""
<div style="margin:14px 0 8px 0;">
  <div style="display:flex;align-items:center;gap:10px;margin-bottom:6px;">
    <div style="background:#EAF9F3;color:#127A63;border:1px solid #CFEDE2;border-radius:999px;padding:5px 10px;font-size:11px;font-weight:800;letter-spacing:0.3px;">ITEM ANALYSIS</div>
    <h3 style="margin:0;color:#1CC29F;font-size:1.05rem;">Per-item analysis</h3>
  </div>
  <div style="color:#5F7C76;font-size:13px;line-height:1.7;">Row-level AI analysis outputs used to build the synthesis.</div>
</div>
""", unsafe_allow_html=True)
        _styled_table(adf, title=None)
        item_csv_b64 = base64.b64encode(adf.to_csv(index=False).encode("utf-8")).decode()
        discovery_json_b64 = base64.b64encode(json.dumps(result, ensure_ascii=False, indent=2).encode("utf-8")).decode()
        st.markdown(f"""
<div style="display:flex;gap:10px;flex-wrap:wrap;margin:6px 0 10px 0;">
  <a download="discovery_item_analyses.csv" href="data:text/csv;base64,{item_csv_b64}" style="text-decoration:none;">
    <div style="display:inline-flex;align-items:center;gap:10px;background:#FFFFFF;color:#127A63;border:1px solid #BFE3D5;border-radius:10px;padding:10px 14px;font-size:13px;font-weight:700;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
      <span style="display:inline-flex;align-items:center;justify-content:center;width:20px;height:20px;border-radius:6px;background:#EAF9F3;color:#127A63;font-size:12px;">&#8681;</span>
      <span>Download item analyses CSV</span>
      <span style="color:#5F7C76;font-size:11px;font-weight:600;">(.csv)</span>
    </div>
  </a>
  <a download="discovery_result.json" href="data:application/json;base64,{discovery_json_b64}" style="text-decoration:none;">
    <div style="display:inline-flex;align-items:center;gap:10px;background:#FFFFFF;color:#127A63;border:1px solid #BFE3D5;border-radius:10px;padding:10px 14px;font-size:13px;font-weight:700;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
      <span style="display:inline-flex;align-items:center;justify-content:center;width:20px;height:20px;border-radius:6px;background:#EAF9F3;color:#127A63;font-size:12px;">&#8681;</span>
      <span>Download discovery JSON</span>
      <span style="color:#5F7C76;font-size:11px;font-weight:600;">(.json)</span>
    </div>
  </a>
</div>
""", unsafe_allow_html=True)
    else:
        discovery_json_b64 = base64.b64encode(json.dumps(result, ensure_ascii=False, indent=2).encode("utf-8")).decode()
        st.markdown(f"""
<div style="display:flex;gap:10px;flex-wrap:wrap;margin:6px 0 10px 0;">
  <a download="discovery_result.json" href="data:application/json;base64,{discovery_json_b64}" style="text-decoration:none;">
    <div style="display:inline-flex;align-items:center;gap:10px;background:#FFFFFF;color:#127A63;border:1px solid #BFE3D5;border-radius:10px;padding:10px 14px;font-size:13px;font-weight:700;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
      <span style="display:inline-flex;align-items:center;justify-content:center;width:20px;height:20px;border-radius:6px;background:#EAF9F3;color:#127A63;font-size:12px;">&#8681;</span>
      <span>Download discovery JSON</span>
      <span style="color:#5F7C76;font-size:11px;font-weight:600;">(.json)</span>
    </div>
  </a>
</div>
""", unsafe_allow_html=True)
