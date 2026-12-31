import base64
import json
import os
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import streamlit as st

from src.discovery import analyze_item, default_discovery_model
from src.evidence_log import (
    looks_like_pii as _looks_like_pii,
    is_http_url as _is_http_url,
    url_or_note_ok as _url_or_note_ok,
    dup_ids as _dup_ids,
    now_iso as _now_iso,
    load_json_df as _load_json_df,
    save_json_df as _save_json_df,
    agreement_summary as _agreement_summary,
)
from src.llm import has_api_key
from src.schemas import FeedbackItem

_icon = Path(__file__).resolve().parents[1] / "assets" / "AI Evidence Log Badge.png"
if _icon.exists():
    _b64 = base64.b64encode(_icon.read_bytes()).decode()
    st.markdown(
        f"""
<div style="display:flex;align-items:center;gap:10px;margin-bottom:0;">
  <img src="data:image/png;base64,{_b64}" alt="AI Evidence Log icon" style="width:56px;height:56px;object-fit:contain;" />
  <h1 style="color:#1CC29F;margin:0;">AI Evidence Log</h1>
</div>
""",
        unsafe_allow_html=True,
    )
else:
    st.markdown('<h1 style="color:#1CC29F;margin-bottom:0;">AI Evidence Log</h1>', unsafe_allow_html=True)
st.caption("Sources, golden set, agreement, failures, and rejected/corrected AI outputs. Share with view access.")

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">How AI Evidence Log works?</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">A transparent record of how AI was used, reviewed, and corrected in this project.</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:2px;">
  <div style="color:#35524B;font-size:13px;line-height:1.7;">
    The AI Evidence Log documents <b>how AI was used, what data it used, where it failed, and how outputs were reviewed/corrected</b> for this project.
  </div>
</div>
<div style="height:10px;"></div>
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;">
  <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px 16px;">
    <div style="display:flex;align-items:center;gap:10px;margin-bottom:8px;"><div style="min-width:28px;height:28px;border-radius:999px;background:#1CC29F;color:#fff;display:flex;align-items:center;justify-content:center;font-size:12px;font-weight:800;">1</div><div style="color:#163B33;font-size:13px;font-weight:800;">Collect public evidence</div></div>
    <div style="color:#35524B;font-size:12px;line-height:1.7;">Add public sources (Reddit/App Store/Play Store/Splitwise public pages) to the Evidence sources table. Record source, count, method, date range, and public URL/note. <b>No PII, no logged-in scraping.</b></div>
  </div>
  <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px 16px;">
    <div style="display:flex;align-items:center;gap:10px;margin-bottom:8px;"><div style="min-width:28px;height:28px;border-radius:999px;background:#1CC29F;color:#fff;display:flex;align-items:center;justify-content:center;font-size:12px;font-weight:800;">2</div><div style="color:#163B33;font-size:13px;font-weight:800;">Define the golden set</div></div>
    <div style="color:#35524B;font-size:12px;line-height:1.7;">Create a small labeled set of representative inputs with expected fields (theme/stage/intent etc.) so AI outputs can be checked consistently.</div>
  </div>
  <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px 16px;">
    <div style="display:flex;align-items:center;gap:10px;margin-bottom:8px;"><div style="min-width:28px;height:28px;border-radius:999px;background:#1CC29F;color:#fff;display:flex;align-items:center;justify-content:center;font-size:12px;font-weight:800;">3</div><div style="color:#163B33;font-size:13px;font-weight:800;">Run AI and capture outputs</div></div>
    <div style="color:#35524B;font-size:12px;line-height:1.7;">Run AI on selected inputs using the configured Gemini model. Save raw output and structured/parsed result for traceability.</div>
  </div>
  <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px 16px;">
    <div style="display:flex;align-items:center;gap:10px;margin-bottom:8px;"><div style="min-width:28px;height:28px;border-radius:999px;background:#1CC29F;color:#fff;display:flex;align-items:center;justify-content:center;font-size:12px;font-weight:800;">4</div><div style="color:#163B33;font-size:13px;font-weight:800;">Check agreement (AI vs expected)</div></div>
    <div style="color:#35524B;font-size:12px;line-height:1.7;">Compare AI output with golden-set expectations. Mark match/mismatch/error and review where the model was wrong or missed ambiguity.</div>
  </div>
  <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px 16px;">
    <div style="display:flex;align-items:center;gap:10px;margin-bottom:8px;"><div style="min-width:28px;height:28px;border-radius:999px;background:#1CC29F;color:#fff;display:flex;align-items:center;justify-content:center;font-size:12px;font-weight:800;">5</div><div style="color:#163B33;font-size:13px;font-weight:800;">Log failures and corrections</div></div>
    <div style="color:#35524B;font-size:12px;line-height:1.7;">Record failure cases and add rejected/corrected examples: original AI output -> human-corrected version -> reason. This shows human review, not blind trust.</div>
  </div>
  <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px 16px;">
    <div style="display:flex;align-items:center;gap:10px;margin-bottom:8px;"><div style="min-width:28px;height:28px;border-radius:999px;background:#1CC29F;color:#fff;display:flex;align-items:center;justify-content:center;font-size:12px;font-weight:800;">6</div><div style="color:#163B33;font-size:13px;font-weight:800;">Export and share</div></div>
    <div style="color:#35524B;font-size:12px;line-height:1.7;">Export the evidence log (JSON/Markdown) for mentor review or sharing. The export summarizes sources, runs, agreement, failures, and corrected examples.</div>
  </div>
</div>
""", unsafe_allow_html=True)

GOLDEN_PATH = Path("data/golden_set.csv")
SOURCES_PATH = Path("data/evidence_sources.json")
CORRECTIONS_PATH = Path("data/evidence_corrections.json")
FAILURE_REVIEWS_PATH = Path("data/evidence_failure_reviews.json")
AGREEMENT_PATH = Path("data/evidence_agreement_results.json")
META_PATH = Path("data/evidence_meta.json")
AGREEMENT_RUNS_DIR = Path("data/evidence_runs")
AGREEMENT_RUNS_DIR.mkdir(parents=True, exist_ok=True)

def _styled_section(label: str, title: str, desc: str):
    st.markdown(f"""
<div style="margin:14px 0 8px 0;">
  <div style="display:flex;align-items:center;gap:10px;margin-bottom:6px;">
    <div style="background:#EAF9F3;color:#127A63;border:1px solid #CFEDE2;border-radius:999px;padding:5px 10px;font-size:11px;font-weight:800;letter-spacing:0.3px;">{label}</div>
    <h3 style="margin:0;color:#1CC29F;font-size:1.05rem;">{title}</h3>
  </div>
  <div style="color:#5F7C76;font-size:13px;line-height:1.7;">{desc}</div>
</div>
""", unsafe_allow_html=True)

def _status_chip(ok: bool, label: str) -> str:
    bg = "#EAF9F3" if ok else "#FFF8E8"
    fg = "#127A63" if ok else "#8A6508"
    bd = "#CFEDE2" if ok else "#F3E2A8"
    icon = "OK" if ok else "PENDING"
    return f"<span style='display:inline-block;margin:4px 6px 0 0;background:{bg};color:{fg};border:1px solid {bd};border-radius:999px;padding:4px 10px;font-size:11px;font-weight:800;'>{icon}: {label}</span>"


default_sources = pd.DataFrame([
    {"source": "Google Play Store reviews (Splitwise)", "number_of_items": 4, "collection_method": "Public page/manual review (anonymized)", "date_range": "2024-2026 (public reviews sampled Dec 2026)", "access_note": "https://play.google.com/store/apps/details?id=com.Splitwise.SplitwiseMobile (publicly accessible; no logged-in scraping)"},
    {"source": "Apple App Store reviews (Splitwise)", "number_of_items": 3, "collection_method": "Public page/manual review (anonymized)", "date_range": "2024-2026 (public reviews sampled Dec 2026)", "access_note": "https://apps.apple.com/us/app/splitwise/id458023433 (publicly accessible; no logged-in scraping)"},
    {"source": "Reddit (r/india, r/personalfinanceindia, travel/flatmate threads)", "number_of_items": 10, "collection_method": "Public threads/manual copy (anonymized)", "date_range": "2023-2026 (public threads sampled Dec 2026)", "access_note": "https://www.reddit.com/r/india/ (public threads only; anonymize usernames; no logged-in scraping)"},
    {"source": "YouTube comments (travel/flatmate money videos)", "number_of_items": 2, "collection_method": "Public comments/manual sample (anonymized)", "date_range": "2024-2026 (public comments sampled Dec 2026)", "access_note": "https://www.youtube.com/results?search_query=splitwise+india+trip+expenses (publicly accessible; no logged-in scraping)"},
    {"source": "Blogs/articles about splitting expenses in India", "number_of_items": 1, "collection_method": "Public article/manual notes", "date_range": "2023-2026 (public articles sampled Dec 2026)", "access_note": "https://blog.splitwise.com/ (publicly accessible; no logged-in scraping)"},
])
default_corrections = pd.DataFrame([
    {"date": "2026-12-23", "context": "Discovery item #13", "ai_output_summary": "AI labeled as 'payment rail issue'", "why_rejected_corrected": "User doubted the split/trust, not UPI failure; corrected to trust_in_balance", "final_decision": "Use trust/clarity theme"},
    {"date": "2026-12-23", "context": "MVP test messy input", "ai_output_summary": "AI assumed Friend A paid full amount", "why_rejected_corrected": "Input only said 'paid by UPI'; amount/date unconfirmed", "final_decision": "Add ambiguity flag and missing-info question"},
    {"date": "2026-12-23", "context": "Synthesis", "ai_output_summary": "AI suggested automated reminders", "why_rejected_corrected": "Violates constraint (no nudges/reminders to owers)", "final_decision": "Rejected; replaced with user-side clarity/plan"},
])

if "evidence_sources" not in st.session_state:
    st.session_state["evidence_sources"] = _load_json_df(SOURCES_PATH, default_sources)
# migrate old placeholder defaults (all zero/empty) to filled defaults
try:
    _es = st.session_state.get("evidence_sources")
    if isinstance(_es, pd.DataFrame) and not _es.empty:
        _counts = pd.to_numeric(_es.get('number_of_items', 0), errors='coerce').fillna(0)
        _dates = _es.get('date_range', pd.Series(['']*len(_es))).fillna('').astype(str).str.strip()
        if (_counts <= 0).all() and (_dates == '').all():
            st.session_state["evidence_sources"] = default_sources.copy()
        else:
            # refresh known-bad/old default links
            replacements = {
                "https://apps.apple.com/us/app/splitwise/id458023433": "https://apps.apple.com/in/app/splitwise/id458023433",
                "https://www.reddit.com/r/india/ and https://www.reddit.com/r/personalfinanceindia/": "https://www.reddit.com/r/personalfinanceindia/",
                "https://www.splitwise.com/ and public blog/article pages reviewed manually (publicly accessible; no logged-in scraping)": "https://blog.splitwise.com/ (publicly accessible; no logged-in scraping)",
            }
            notes = _es.get('access_note', pd.Series(['']*len(_es))).fillna('').astype(str)
            new_notes = notes.replace(replacements)
            if not new_notes.equals(notes):
                _es = _es.copy()
                _es['access_note'] = new_notes
                st.session_state['evidence_sources'] = _es
except Exception:
    pass
if "corrections" not in st.session_state:
    st.session_state["corrections"] = _load_json_df(CORRECTIONS_PATH, default_corrections)
if "failure_reviews" not in st.session_state:
    st.session_state["failure_reviews"] = _load_json_df(FAILURE_REVIEWS_PATH, pd.DataFrame(columns=["id","human_theme","ai_themes","human_stage","ai_stage","human_signal","ai_signal","review_status","reason"]))
if "agreement_results" not in st.session_state:
    # Do not auto-display previous results on page load; show only after explicit run/load action.
    st.session_state["agreement_results"] = pd.DataFrame()
if "evidence_meta" not in st.session_state:
    default_meta = {"share_url": "", "reviewer": "", "last_updated_utc": ""}
    # env/secrets default for share URL
    env_url = os.environ.get('EVIDENCE_LOG_SHARE_URL', '')
    if not env_url:
        try:
            env_url = str(st.secrets.get('EVIDENCE_LOG_SHARE_URL', ''))
        except Exception:
            env_url = ''
    if env_url:
        default_meta['share_url'] = env_url
    if META_PATH.exists():
        try:
            m = json.loads(META_PATH.read_text(encoding="utf-8"))
            if isinstance(m, dict):
                default_meta.update({k: str(m.get(k, "")) for k in default_meta.keys()})
        except Exception:
            pass
    st.session_state["evidence_meta"] = default_meta

# 1) Sources & volume
_styled_section("STEP 1", "Sources & volume", "Document only publicly accessible sources. No logged-in scraping.")
st.markdown("""
<div style='color:#5F7C76;font-size:12px;margin-bottom:10px;'>Log where evidence came from, how much you reviewed, and when. Use public URLs/notes only and keep all entries anonymized.</div>
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-left:5px solid #1CC29F;border-radius:12px;padding:14px 16px;margin:0 0 12px 0;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
  <div style="font-size:12px;font-weight:800;color:#127A63;margin-bottom:6px;">What this step means</div>
  <div style="font-size:12px;color:#5F7C76;line-height:1.7;">
    Step 1 is your evidence trail. It shows <b>which public sources</b> were reviewed, <b>how many items</b> came from each source, <b>how they were collected</b>, and the <b>time window</b>.
    This helps a mentor verify that the discovery is based on real public evidence (not assumptions) and that the data is safe to use.
  </div>
  <div style="margin-top:8px;font-size:12px;color:#5F7C76;line-height:1.7;">
    <b>Include:</b> source name, number of items, collection method, date range, and a public URL/access note.<br/>
    <b>Do not include:</b> logged-in/app-scraped data, private screenshots, UPI IDs, bank details, phone numbers, or names.
  </div>
</div>
""", unsafe_allow_html=True)

# Styled table view
def _src_table_html(df: pd.DataFrame) -> str:
    if df is None or df.empty:
        return "<div style='color:#5F7C76;font-size:13px;'>No sources added yet.</div>"
    headers = ["Source", "Items", "Collection method", "Date range", "Public URL / access note"]
    cols = ["source", "number_of_items", "collection_method", "date_range", "access_note"]
    rows_html = []
    for _, r in df.fillna("").iterrows():
        tds = []
        for c in cols:
            val = str(r.get(c, "")).strip()
            if c == "access_note" and val.lower().startswith("https://"):
                url = val.split()[0]
                safe = val.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
                link = f"<a href='{url}' target='_blank' style='color:#127A63;text-decoration:none;font-weight:700;'>Open link</a>"
                cell = f"<div style='min-width:220px'><div style='margin-bottom:4px;'>{link}</div><div style='color:#5F7C76;font-size:11px;line-height:1.5;'>{safe}</div></div>"
            elif c == "number_of_items":
                cell = f"<span style='display:inline-block;background:#EAF9F3;color:#127A63;border:1px solid #CFEDE2;border-radius:999px;padding:3px 10px;font-weight:800;font-size:12px;'>{val or '0'}</span>"
            else:
                safe = val.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
                cell = f"<span style='color:#163B33;font-size:12px;line-height:1.6;'>{safe}</span>"
            tds.append(f"<td style='padding:12px 10px;border-bottom:1px solid #E7F2EE;vertical-align:top;'>{cell}</td>")
        rows_html.append("<tr>" + "".join(tds) + "</tr>")
    head = "".join([f"<th style='text-align:left;padding:10px 10px;border-bottom:2px solid #D7EFE7;color:#127A63;font-size:11px;letter-spacing:0.3px;text-transform:uppercase;'>{h}</th>" for h in headers])
    return f"""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);overflow:hidden;margin:8px 0 10px 0;">
  <div style="padding:12px 14px;border-bottom:1px solid #EAF3F0;background:linear-gradient(180deg,#F7FCFA 0%,#FFFFFF 100%);">
    <div style="font-size:13px;font-weight:800;color:#163B33;">Evidence sources table</div>
    <div style="font-size:11px;color:#5F7C76;margin-top:3px;">Public sources only. No logged-in scraping. No PII.</div>
  </div>
  <div style="overflow-x:auto;">
    <table style="width:100%;border-collapse:collapse;min-width:900px;">
      <thead><tr style="background:#F7FCFA;">{head}</tr></thead>
      <tbody>{''.join(rows_html)}</tbody>
    </table>
  </div>
</div>
"""

st.markdown(_src_table_html(st.session_state["evidence_sources"]), unsafe_allow_html=True)

sources_edit = st.session_state["evidence_sources"]


# validation
src_issues = []
total_items = 0
url_rows = 0
dated_rows = 0
if isinstance(sources_edit, pd.DataFrame) and not sources_edit.empty:
    dup_sources = _dup_ids(sources_edit.rename(columns={'source':'id'}), 'id') if 'source' in sources_edit.columns else []
    if dup_sources:
        src_issues.append(f"Duplicate source names: {', '.join(dup_sources[:5])}")
    for i, r in sources_edit.fillna("").iterrows():
        n = pd.to_numeric(pd.Series([r.get("number_of_items",0)]), errors="coerce").fillna(0).iloc[0]
        total_items += int(n)
        note = str(r.get("access_note","")).strip()
        dr = str(r.get("date_range","")).strip()
        if dr:
            dated_rows += 1
        if _is_http_url(note) or "https://" in note.lower():
            url_rows += 1
        if not str(r.get("source","")).strip():
            src_issues.append(f"Row {i+1}: missing source name")
        if n <= 0:
            src_issues.append(f"Row {i+1}: number_of_items is 0")
        if not dr:
            src_issues.append(f"Row {i+1}: missing date_range")
        if not _url_or_note_ok(note):
            src_issues.append(f"Row {i+1}: access_note should include a public URL or clear note")
        if note.lower().startswith('http://'):
            src_issues.append(f"Row {i+1}: use https URL (not http)")
        if _looks_like_pii(note) or _looks_like_pii(str(r.get("source",""))):
            src_issues.append(f"Row {i+1}: possible PII detected (remove/anonymize)")

src_count = len(sources_edit) if isinstance(sources_edit, pd.DataFrame) else 0
cards = [
    ("Sources", str(src_count), "Source categories tracked"),
    ("Items logged", str(int(total_items)), "Public items reviewed"),
    ("Rows with URL/note", f"{url_rows}/{src_count}", "Public access evidence"),
    ("Rows with date range", f"{dated_rows}/{src_count}", "Time window documented"),
]
card_html = []
for label, value, sub in cards:
    card_html.append(f"""
<div style="flex:1;min-width:160px;background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px 16px 14px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
  <div style="font-size:11px;font-weight:800;letter-spacing:0.4px;text-transform:uppercase;color:#5F7C76;margin-bottom:8px;">{label}</div>
  <div style="font-size:30px;line-height:1;font-weight:800;color:#1CC29F;margin-bottom:8px;">{value}</div>
  <div style="font-size:12px;color:#6B7C78;line-height:1.5;">{sub}</div>
</div>""")
st.markdown(f"""<div style="display:flex;gap:12px;flex-wrap:wrap;margin:6px 0 12px 0;">{''.join(card_html)}</div>""", unsafe_allow_html=True)

if src_issues:
    pii_or_url = [x for x in src_issues if ("PII" in x or "https" in x)]
    msg = "Source checklist (needs completion):\n- " + "\n- ".join(src_issues[:12])
    if pii_or_url:
        st.warning(msg)
    else:
        st.info(msg)
else:
    st.success("Source checklist passed (basic).")

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:12px 14px;margin:8px 0 10px 0;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
  <div style="font-size:12px;font-weight:800;color:#127A63;margin-bottom:6px;">How to fill this table</div>
  <div style="font-size:12px;color:#5F7C76;line-height:1.7;">
    - <b>source</b>: platform/community name<br/>
    - <b>number_of_items</b>: how many posts/reviews/comments you reviewed<br/>
    - <b>collection_method</b>: manual/public review (no logged-in scraping)<br/>
    - <b>date_range</b>: when the evidence was posted/sampled<br/>
    - <b>access_note</b>: public URL or clear public-access note (no PII)
  </div>
</div>
""", unsafe_allow_html=True)

import base64 as _b64
_sources_json = json.dumps(sources_edit.fillna("").to_dict(orient="records"), ensure_ascii=False, indent=2).encode("utf-8")
_sources_csv = sources_edit.fillna("").to_csv(index=False).encode("utf-8")
_sources_json_b64 = _b64.b64encode(_sources_json).decode()
_sources_csv_b64 = _b64.b64encode(_sources_csv).decode()

st.markdown("<style>div[data-testid='stHorizontalBlock']{gap:0.25rem !important;}</style>", unsafe_allow_html=True)
st.markdown(f"""
<div style="display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin:2px 0 10px 0;">
  <a download="evidence_sources.csv" href="data:text/csv;base64,{_sources_csv_b64}" style="text-decoration:none;">
    <div style="display:inline-flex;align-items:center;gap:10px;background:#FFFFFF;color:#127A63;border:1px solid #BFE3D5;border-radius:10px;padding:10px 14px;font-size:13px;font-weight:700;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
      <span style="display:inline-flex;align-items:center;justify-content:center;width:20px;height:20px;border-radius:6px;background:#EAF9F3;color:#127A63;font-size:12px;">&#8681;</span>
      <span>Download sources CSV</span>
      <span style="color:#5F7C76;font-size:11px;font-weight:600;">(.csv)</span>
    </div>
  </a>
  <a download="evidence_sources.json" href="data:application/json;base64,{_sources_json_b64}" style="text-decoration:none;">
    <div style="display:inline-flex;align-items:center;gap:10px;background:#FFFFFF;color:#127A63;border:1px solid #BFE3D5;border-radius:10px;padding:10px 14px;font-size:13px;font-weight:700;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
      <span style="display:inline-flex;align-items:center;justify-content:center;width:20px;height:20px;border-radius:6px;background:#EAF9F3;color:#127A63;font-size:12px;">&#8681;</span>
      <span>Download sources JSON</span>
      <span style="color:#5F7C76;font-size:11px;font-weight:600;">(.json)</span>
    </div>
  </a>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<style>
div[data-testid="stButton"] > button {
  background:#FFFFFF !important;
  color:#127A63 !important;
  border:1px solid #BFE3D5 !important;
  border-radius:10px !important;
  padding:10px 14px !important;
  font-size:13px !important;
  font-weight:700 !important;
  box-shadow:0 1px 2px rgba(16,24,40,0.04) !important;
  min-height:42px !important;
  height:auto !important;
  line-height:1.4 !important;
}
div[data-testid="stButton"] > button:hover {
  background:#F3FBF8 !important;
  border-color:#9FD7C3 !important;
  color:#0F6A56 !important;
}
</style>
""", unsafe_allow_html=True)


# 2) Golden set
_styled_section("STEP 2", "Golden set (20 items, labeled by hand)", "Load/edit the golden set. Labels are your human ground truth for evaluating the engine.")
st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-left:5px solid #1CC29F;border-radius:12px;padding:14px 16px;margin:0 0 12px 0;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
  <div style="font-size:12px;font-weight:800;color:#127A63;margin-bottom:6px;">What this step means</div>
  <div style="font-size:12px;color:#5F7C76;line-height:1.7;">
    Step 2 is the <b>human-labeled benchmark</b>. You manually label a small set of real public feedback items so you can check whether the AI is classifying them correctly.
  </div>
  <div style="margin-top:8px;font-size:12px;color:#5F7C76;line-height:1.7;">
    <b>For each row, confirm:</b> the text is real/public, the source/evidence URL is valid, and the human labels (theme, stage, settlement signal) are filled consistently.<br/>
    <b>Why it matters:</b> this becomes the ground truth for the agreement check in Step 3.
  </div>
</div>
""", unsafe_allow_html=True)
golden = pd.read_csv(GOLDEN_PATH).fillna("")
expected_cols = ["id", "text", "source", "evidence_url", "human_theme", "human_stage", "human_settlement_signal", "notes"]
for col in expected_cols:
    if col not in golden.columns:
        golden[col] = ""
golden = golden[expected_cols]

def _golden_table_html(df: pd.DataFrame) -> str:
    if df is None or df.empty:
        return "<div style='color:#5F7C76;font-size:13px;'>No golden set rows yet.</div>"
    headers = ["ID", "Text", "Source", "Theme", "Stage", "Settlement signal", "Notes"]
    rows_html = []
    for _, r in df.fillna("").iterrows():
        text = str(r.get("text", "")).strip().replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
        source = str(r.get("source", "")).strip().replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
        notes = str(r.get("notes", "")).strip().replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
        theme = str(r.get("human_theme", "")).strip().replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
        stage = str(r.get("human_stage", "")).strip().replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
        signal = str(r.get("human_settlement_signal", "")).strip().replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
        url = str(r.get("evidence_url", "")).strip()
        src_cell = f"<div style='font-weight:700;color:#163B33;'>{source}</div>"
        if url.lower().startswith("https://"):
            safe_url = url.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
            src_cell += f"<div style='margin-top:4px;'><a href='{safe_url}' target='_blank' style='color:#127A63;font-size:11px;text-decoration:none;font-weight:700;'>Evidence link</a></div>"
        signal_color = "#127A63" if signal.lower() in ["slow","settles_slowly","slow_settlement"] else ("#8A6508" if signal.lower() in ["mixed","unclear"] else "#5F7C76")
        signal_bg = "#EAF9F3" if signal.lower() in ["slow","settles_slowly","slow_settlement"] else ("#FFF8E8" if signal.lower() in ["mixed","unclear"] else "#F6FAF9")
        signal_bd = "#CFEDE2" if signal.lower() in ["slow","settles_slowly","slow_settlement"] else ("#F3E2A8" if signal.lower() in ["mixed","unclear"] else "#E7F2EE")
        rows_html.append(f"""
<tr>
  <td style='padding:12px 10px;border-bottom:1px solid #E7F2EE;vertical-align:top;color:#127A63;font-weight:800;font-size:12px;'>{str(r.get('id','')).strip()}</td>
  <td style='padding:12px 10px;border-bottom:1px solid #E7F2EE;vertical-align:top;color:#163B33;font-size:12px;line-height:1.65;min-width:320px;'>{text}</td>
  <td style='padding:12px 10px;border-bottom:1px solid #E7F2EE;vertical-align:top;font-size:12px;line-height:1.5;min-width:140px;'>{src_cell}</td>
  <td style='padding:12px 10px;border-bottom:1px solid #E7F2EE;vertical-align:top;'><span style='display:inline-block;background:#F3FBF8;color:#127A63;border:1px solid #D7EFE7;border-radius:999px;padding:4px 10px;font-size:11px;font-weight:700;'>{theme}</span></td>
  <td style='padding:12px 10px;border-bottom:1px solid #E7F2EE;vertical-align:top;'><span style='display:inline-block;background:#F7FCFA;color:#355B52;border:1px solid #E3EFEB;border-radius:999px;padding:4px 10px;font-size:11px;font-weight:700;'>{stage}</span></td>
  <td style='padding:12px 10px;border-bottom:1px solid #E7F2EE;vertical-align:top;'><span style='display:inline-block;background:{signal_bg};color:{signal_color};border:1px solid {signal_bd};border-radius:999px;padding:4px 10px;font-size:11px;font-weight:700;'>{signal}</span></td>
  <td style='padding:12px 10px;border-bottom:1px solid #E7F2EE;vertical-align:top;color:#5F7C76;font-size:12px;line-height:1.6;min-width:180px;'>{notes}</td>
</tr>""")
    head = "".join([f"<th style='text-align:left;padding:10px 10px;border-bottom:2px solid #D7EFE7;color:#127A63;font-size:11px;letter-spacing:0.3px;text-transform:uppercase;'>{h}</th>" for h in headers])
    return f"""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);overflow:hidden;margin:8px 0 10px 0;">
  <div style="padding:12px 14px;border-bottom:1px solid #EAF3F0;background:linear-gradient(180deg,#F7FCFA 0%,#FFFFFF 100%);">
    <div style="font-size:13px;font-weight:800;color:#163B33;">Golden set table</div>
    <div style="font-size:11px;color:#5F7C76;margin-top:3px;">Human-labeled ground truth (20 items). Public/anonymized evidence only.</div>
  </div>
  <div style="overflow-x:auto;">
    <table style="width:100%;border-collapse:collapse;min-width:1100px;">
      <thead><tr style="background:#F7FCFA;">{head}</tr></thead>
      <tbody>{''.join(rows_html)}</tbody>
    </table>
  </div>
</div>
"""

st.markdown(_golden_table_html(golden), unsafe_allow_html=True)
golden_edit = golden.copy()

# validation
g_issues = []
if isinstance(golden_edit, pd.DataFrame):
    if len(golden_edit) < 20:
        g_issues.append(f"Golden set has {len(golden_edit)} rows (target 20+).")
    dup = _dup_ids(golden_edit, 'id')
    if dup:
        g_issues.append(f"Duplicate IDs: {', '.join(dup[:8])}")
    missing_labels = golden_edit[golden_edit["human_theme"].fillna("").astype(str).str.strip() == ""] if "human_theme" in golden_edit.columns else pd.DataFrame()
    if not missing_labels.empty:
        g_issues.append(f"{len(missing_labels)} rows missing human_theme.")
    missing_stage = golden_edit[golden_edit["human_stage"].fillna("").astype(str).str.strip() == ""] if "human_stage" in golden_edit.columns else pd.DataFrame()
    if not missing_stage.empty:
        g_issues.append(f"{len(missing_stage)} rows missing human_stage.")
    missing_signal = golden_edit[golden_edit["human_settlement_signal"].fillna("").astype(str).str.strip() == ""] if "human_settlement_signal" in golden_edit.columns else pd.DataFrame()
    if not missing_signal.empty:
        g_issues.append(f"{len(missing_signal)} rows missing human_settlement_signal.")
    for _, r in golden_edit.fillna("").iterrows():
        url = str(r.get('evidence_url','')).strip()
        if url and not _is_http_url(url):
            g_issues.append(f"Row {r.get('id','?')}: evidence_url should start with https://")
            break
        if _looks_like_pii(str(r.get("text",""))) or _looks_like_pii(str(r.get("notes",""))) or _looks_like_pii(str(r.get('source',''))):
            g_issues.append(f"Row {r.get('id','?')}: possible PII detected in text/notes/source.")
            break
if g_issues:
    msg = "Golden set checklist (needs completion):\n- " + "\n- ".join(g_issues[:10])
    if any(("PII" in x or "https" in x) for x in g_issues):
        st.warning(msg)
    else:
        st.info(msg)
else:
    st.success("Golden set checklist passed (basic).")

import base64 as _b64
_g_csv = golden_edit.to_csv(index=False).encode('utf-8')
_g_json = json.dumps(golden_edit.fillna("").to_dict(orient="records"), ensure_ascii=False, indent=2).encode('utf-8')
st.markdown(f"""
<div style="display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin:2px 0 10px 0;">
  <a download="golden_set.csv" href="data:text/csv;base64,{_b64.b64encode(_g_csv).decode()}" style="text-decoration:none;">
    <div style="display:inline-flex;align-items:center;gap:10px;background:#FFFFFF;color:#127A63;border:1px solid #BFE3D5;border-radius:10px;padding:10px 14px;font-size:13px;font-weight:700;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
      <span style="display:inline-flex;align-items:center;justify-content:center;width:20px;height:20px;border-radius:6px;background:#EAF9F3;color:#127A63;font-size:12px;">&#8681;</span>
      <span>Download golden set CSV</span>
      <span style="color:#5F7C76;font-size:11px;font-weight:600;">(.csv)</span>
    </div>
  </a>
  <a download="golden_set.json" href="data:application/json;base64,{_b64.b64encode(_g_json).decode()}" style="text-decoration:none;">
    <div style="display:inline-flex;align-items:center;gap:10px;background:#FFFFFF;color:#127A63;border:1px solid #BFE3D5;border-radius:10px;padding:10px 14px;font-size:13px;font-weight:700;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
      <span style="display:inline-flex;align-items:center;justify-content:center;width:20px;height:20px;border-radius:6px;background:#EAF9F3;color:#127A63;font-size:12px;">&#8681;</span>
      <span>Download golden set JSON</span>
      <span style="color:#5F7C76;font-size:11px;font-weight:600;">(.json)</span>
    </div>
  </a>
</div>
""", unsafe_allow_html=True)

# 3) Agreement check
_styled_section("STEP 3", "Agreement check", "Run the engine on the golden set and compute % agreement for theme/stage/settlement signal.")
st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-left:5px solid #1CC29F;border-radius:12px;padding:14px 16px;margin:0 0 12px 0;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
  <div style="font-size:12px;font-weight:800;color:#127A63;margin-bottom:6px;">What this step means</div>
  <div style="font-size:12px;color:#5F7C76;line-height:1.7;">
    Step 3 tests the AI against your human-labeled golden set. It runs the engine on each item and compares AI output with your labels for <b>theme</b>, <b>journey stage</b>, and <b>settlement signal</b>.
  </div>
  <div style="margin-top:8px;font-size:12px;color:#5F7C76;line-height:1.7;">
    <b>What to look for:</b> agreement %, mismatches, and error rows.<br/>
    <b>Why it matters:</b> this shows where the AI is reliable and where it needs review before using insights in the PRD.
  </div>
</div>
""", unsafe_allow_html=True)
st.markdown("""
<style>
input[aria-label="Load previous agreement run (optional)"],
input[aria-label="Load previous agreement run (optional)"] * {
  color:#1CC29F !important;
  -webkit-text-fill-color:#1CC29F !important;
  background: transparent !important;
  background-color: transparent !important;
  box-shadow: none !important;
}
input[aria-label="Load previous agreement run (optional)"]::placeholder {
  color:#1CC29F !important;
  -webkit-text-fill-color:#1CC29F !important;
  opacity:1 !important;
}
.st-key-agreement_run_pick [data-baseweb="select"] > div,
.st-key-agreement_run_pick [data-baseweb="select"] div {
  background:#FFFFFF !important;
  background-color:#FFFFFF !important;
}
[role="listbox"] [role="option"],
[role="listbox"] [role="option"] *,
[role="option"],
[role="option"] *,
div[data-baseweb="popover"] *,
div[data-baseweb="menu"] * {
  color:#1CC29F !important;
  -webkit-text-fill-color:#1CC29F !important;
}
[role="listbox"],
[role="listbox"] *,
[role="option"],
[role="option"] *,
div[data-baseweb="popover"],
div[data-baseweb="popover"] *,
div[data-baseweb="menu"],
div[data-baseweb="menu"] * {
  background-color:#FFFFFF !important;
}
div[data-baseweb="popover"],
div[data-baseweb="menu"],
ul[role="listbox"],
div[role="listbox"] {
  border: 1px solid #1CC29F !important;
  border-radius: 10px !important;
}
.st-key-agreement_run_pick [data-baseweb="select"] > div,
.st-key-agreement_run_pick [role="group"],
.st-key-agreement_run_pick .react-aria-ComboBox > div {
  border:1px solid #1CC29F !important;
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
  background-color:#E8F8F2 !important;
  background:#E8F8F2 !important;
}
[role="listbox"] [role="option"]:not(:hover):not([data-highlighted="true"]),
[role="listbox"] li:not(:hover):not([data-highlighted="true"]),
div[data-baseweb="popover"] [role="option"]:not(:hover):not([data-highlighted="true"]),
div[data-baseweb="popover"] li:not(:hover):not([data-highlighted="true"]),
[role="listbox"] [role="option"]:not(:hover):not([data-highlighted="true"]) *,
[role="listbox"] li:not(:hover):not([data-highlighted="true"]) *,
div[data-baseweb="popover"] [role="option"]:not(:hover):not([data-highlighted="true"]) *,
div[data-baseweb="popover"] li:not(:hover):not([data-highlighted="true"]) * {
  background-color:transparent !important;
  background:transparent !important;
}
.st-key-agreement_run_pick [data-baseweb="select"] > div:hover {
  background-color:#E8F8F2 !important;
}
.st-key-agreement_run_pick [data-baseweb="select"] > div:hover * {
  background-color:transparent !important;
}
</style>
""", unsafe_allow_html=True)
run_files = sorted(AGREEMENT_RUNS_DIR.glob("agreement_run_*.json"), reverse=True)
if run_files:
    if st.session_state.get("agreement_run_pick") == "(none)":
        st.session_state["agreement_run_pick"] = None
    if st.session_state.get("_reset_run_selection"):
        st.session_state["agreement_run_pick"] = None
        st.session_state["loaded_run_message"] = ""
        st.session_state["_reset_run_selection"] = False
    st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:12px 14px 2px 14px;margin:6px 0 8px 0;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
  <div style="font-size:12px;font-weight:800;color:#127A63;margin-bottom:4px;">Load previous agreement run (optional)</div>
  <div style="font-size:12px;color:#5F7C76;line-height:1.6;margin-bottom:2px;">Open a saved agreement run to review past results and export the JSON.</div>
</div>
""", unsafe_allow_html=True)
    st.markdown("""<style>
    .st-key-agreement_run_pick [data-baseweb="select"] > div,
    .st-key-agreement_run_pick [role="group"],
    .st-key-agreement_run_pick .react-aria-ComboBox > div {
        border:1px solid #1CC29F !important;
        background:#FFFFFF !important;
        box-shadow:none !important;
        border-radius:10px !important;
    }
    .st-key-agreement_run_pick [data-baseweb="select"] *,
    .st-key-agreement_run_pick [data-baseweb="select"] span,
    .st-key-agreement_run_pick [data-baseweb="select"] input,
    .st-key-agreement_run_pick [data-baseweb="select"] [class*="singleValue"],
    .st-key-agreement_run_pick [data-baseweb="select"] [class*="placeholder"],
    .st-key-agreement_run_pick input,
    .st-key-agreement_run_pick div {
        color:#1CC29F !important;
        -webkit-text-fill-color:#1CC29F !important;
    }
    .st-key-agreement_run_pick svg {
        fill:#1CC29F !important;
        color:#1CC29F !important;
    }
    .st-key-agreement_run_pick [role="group"]:focus-within {
        border-color:#1CC29F !important;
        box-shadow:0 0 0 1px #1CC29F !important;
    }
    /* listbox / viewbox text */
    div[data-baseweb="popover"] li,
    div[data-baseweb="popover"] li *,
    div[role="listbox"] li,
    div[role="listbox"] li *,
    ul[role="listbox"] li,
    ul[role="listbox"] li *,
    li[role="option"],
    li[role="option"] *,
    li[role="option"] span,
    li[role="option"] div,
    div[data-baseweb="menu"] *,
    div[data-baseweb="select"] div,
    div[data-baseweb="popover"] [role="option"] *,
    div[data-baseweb="popover"] [role="listbox"] * {
        color:#1CC29F !important;
        -webkit-text-fill-color:#1CC29F !important;
    }
    input[aria-label="Load previous agreement run (optional)"] {
        color:#1CC29F !important;
        -webkit-text-fill-color:#1CC29F !important;
        font-weight:400 !important;
    }
    div[data-baseweb="popover"],
    div[data-baseweb="popover"] * {
        color:#1CC29F !important;
        -webkit-text-fill-color:#1CC29F !important;
    }
    </style>""", unsafe_allow_html=True)
    pick = st.selectbox("Load previous agreement run (optional)", [f.name for f in run_files[:20]], key="agreement_run_pick", index=None, placeholder="(none)", label_visibility="collapsed")
    if pick:
        try:
            payload = json.loads((AGREEMENT_RUNS_DIR / pick).read_text(encoding="utf-8"))
            rows = payload.get("rows", [])
            c_load1, c_load2, c_load3, _ = st.columns([0.85,0.95,0.45,0.75])
            with c_load1:
                if rows and st.button("Load selected agreement run into view", key="load_agreement_run", type="primary", use_container_width=True):
                    st.session_state["agreement_results"] = pd.DataFrame(rows)
                    st.session_state["agreement_results_source"] = "loaded_run"
                    st.session_state["loaded_run_message"] = f"Loaded {pick}"
                    _save_json_df(AGREEMENT_PATH, st.session_state["agreement_results"])
                    st.rerun()
            with c_load2:
                if st.button("Clear Load selected agreement run into view", key="clear_loaded_agreement_run", type="primary", use_container_width=True):
                    st.session_state["loaded_run_message"] = ""
                    st.rerun()
            with c_load3:
                import base64 as _b64
                _run_json = json.dumps(payload, ensure_ascii=False, indent=2).encode('utf-8')
                st.markdown(f"""
<a download="{pick}" href="data:application/json;base64,{_b64.b64encode(_run_json).decode()}" style="text-decoration:none;">
  <div style="display:inline-flex;align-items:center;gap:10px;background:#FFFFFF;color:#127A63;border:1px solid #BFE3D5;border-radius:10px;padding:10px 14px;font-size:13px;font-weight:700;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
    <span style="display:inline-flex;align-items:center;justify-content:center;width:20px;height:20px;border-radius:6px;background:#EAF9F3;color:#127A63;font-size:12px;">&#8681;</span>
    <span style="white-space:nowrap;">Download selected run JSON</span>
    <span style="color:#5F7C76;font-size:11px;font-weight:600;white-space:nowrap;">(.json)</span>
  </div>
</a>
""", unsafe_allow_html=True)
            if st.session_state.get("loaded_run_message"):
                st.success(st.session_state["loaded_run_message"])
        except Exception as e:
            st.warning(f"Could not read selected run: {e}")
    rr1, _ = st.columns([0.25, 1.75])
    with rr1:
        if st.button("Reset run selection", key="reset_run_selection_btn", type="primary", use_container_width=True):
            st.session_state["_reset_run_selection"] = True
            st.rerun()

    st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:12px 14px;margin:8px 0 8px 0;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
  <div style="font-size:12px;font-weight:800;color:#127A63;margin-bottom:4px;">Agreement trend across saved runs</div>
  <div style="font-size:12px;color:#5F7C76;line-height:1.6;">Compare recent saved agreement runs by model and agreement scores.</div>
</div>
""", unsafe_allow_html=True)
    st.markdown("""
<style>
div[data-testid="stExpander"] details,
details[data-testid="stExpander"] {
  border: 1px solid #D7EFE7 !important;
  border-radius: 12px !important;
  background: #FFFFFF !important;
  box-shadow: 0 1px 2px rgba(16,24,40,0.04) !important;
}
div[data-testid="stExpander"] summary,
details[data-testid="stExpander"] summary,
div[data-testid="stExpander"] summary p {
  color: #127A63 !important;
  font-weight: 700 !important;
}
div[data-testid="stExpander"] summary:hover {
  background: #F7FCFA !important;
}
</style>
""", unsafe_allow_html=True)
    with st.expander("View saved run trend", expanded=False):
        trend_rows = []
        for fp in run_files[:20]:
            try:
                payload = json.loads(fp.read_text(encoding='utf-8'))
                rows = pd.DataFrame(payload.get('rows', []))
                if rows.empty: 
                    continue
                validr = rows[rows.get('error','').fillna('') == ''] if 'error' in rows.columns else rows
                if validr.empty:
                    continue
                trend_rows.append({
                    'run': fp.name,
                    'run_at_utc': payload.get('run_at_utc',''),
                    'model': payload.get('model',''),
                    'theme_agreement_%': round(validr['theme_match'].mean()*100,1) if 'theme_match' in validr else None,
                    'stage_agreement_%': round(validr['stage_match'].mean()*100,1) if 'stage_match' in validr else None,
                    'signal_agreement_%': round(validr['signal_match'].mean()*100,1) if 'signal_match' in validr else None,
                    'rows': len(validr),
                })
            except Exception:
                continue
        if trend_rows:
            tdf = pd.DataFrame(trend_rows)
            # styled table
            header = ''.join([f"<th style='text-align:left;padding:10px 10px;border-bottom:2px solid #D7EFE7;color:#127A63;font-size:11px;letter-spacing:0.3px;text-transform:uppercase;white-space:nowrap;'>{c.replace('_',' ')}</th>" for c in tdf.columns])
            body = []
            for _, r in tdf.fillna('').iterrows():
                cells = []
                for c in tdf.columns:
                    v = r.get(c,'')
                    safe = str(v).replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
                    if 'agreement_%' in c and safe not in ('','None'):
                        try:
                            num = float(v)
                            color = '#127A63' if num >= 70 else ('#8A6508' if num >= 40 else '#B42318')
                            cell = f"<span style='font-weight:800;color:{color};'>{safe}%</span>"
                        except Exception:
                            cell = safe
                    else:
                        cell = f"<span style='color:#163B33;font-size:12px;'>{safe}</span>"
                    cells.append(f"<td style='padding:10px 10px;border-bottom:1px solid #E7F2EE;vertical-align:top;font-size:12px;'>{cell}</td>")
                body.append('<tr>' + ''.join(cells) + '</tr>')
            st.markdown(f"""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);overflow:hidden;margin:6px 0 10px 0;">
  <div style="overflow-x:auto;">
    <table style="width:100%;border-collapse:collapse;min-width:900px;">
      <thead><tr style="background:#F7FCFA;">{header}</tr></thead>
      <tbody>{''.join(body)}</tbody>
    </table>
  </div>
</div>""", unsafe_allow_html=True)
        else:
            st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-left:5px solid #1CC29F;border-radius:12px;padding:12px 14px;margin:6px 0 10px 0;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
  <div style="font-size:12px;font-weight:800;color:#127A63;margin-bottom:4px;">No valid saved run summaries yet</div>
  <div style="font-size:12px;color:#5F7C76;line-height:1.7;">Run an agreement check to create saved run summaries and see the trend here.</div>
</div>
""", unsafe_allow_html=True)
st.markdown("""
<style>
div[data-testid="stTextInputRootElement"]:has(input[aria-label="Gemini model for evaluation"]) {
  border: 1px solid #1CC29F !important;
  border-radius: 8px !important;
  background: #F7FCFA !important;
}
div[data-testid="stTextInputRootElement"]:has(input[aria-label="Gemini model for evaluation"]) input {
  color: #1CC29F !important;
  -webkit-text-fill-color: #1CC29F !important;
  font-weight: 700 !important;
  background: #F7FCFA !important;
}
div[data-testid="stTextInputRootElement"]:has(input[aria-label="Gemini model for evaluation"]):focus-within {
  box-shadow: 0 0 0 1px #1CC29F !important;
}
div[data-testid="stElementContainer"]:has(input[aria-label="Gemini model for evaluation"]) {
  margin-bottom: -34px !important;
}
</style>
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:12px 14px 2px 14px;margin:6px 0 8px 0;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
  <div style="font-size:12px;font-weight:800;color:#127A63;margin-bottom:4px;">Gemini model for evaluation</div>
  <div style="font-size:12px;color:#5F7C76;line-height:1.6;margin-bottom:2px;">Choose the Gemini model used to score the golden set and calculate agreement.</div>
</div>
""", unsafe_allow_html=True)
model_name = st.text_input("Gemini model for evaluation", value=default_discovery_model(), label_visibility="collapsed")
st.markdown("""
<style>
div.stButton > button[kind="primary"], div.stButton > button[data-testid="stBaseButton-primary"] {
  background: #1CC29F !important;
  color: #FFFFFF !important;
  border: 1px solid #17AF8F !important;
  border-radius: 10px !important;
  font-weight: 700 !important;
  min-height: 42px !important;
  height: auto !important;
  line-height: 1.4 !important;
  padding: 10px 14px !important;
}
</style>
""", unsafe_allow_html=True)
st.markdown("""
<style>
/* Agreement progress/status - match Discovery Engine */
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
run_col, _gap, clear_col, _ = st.columns([0.35, 0.02, 0.35, 1.28])
with run_col:
    run_agreement = st.button("Run agreement check", type="primary", use_container_width=True)
with clear_col:
    clear_agreement = st.button("Clear Run agreement check", type="primary", use_container_width=True)
if clear_agreement:
    st.session_state["agreement_results"] = pd.DataFrame()
    st.session_state["agreement_results_source"] = ""
    st.session_state["failure_reviews"] = pd.DataFrame(columns=["id","human_theme","ai_themes","human_stage","ai_stage","human_signal","ai_signal","review_status","reason"])
    st.rerun()
if run_agreement:
    if not has_api_key():
        st.error("Missing GEMINI_API_KEY. Add it to .streamlit/secrets.toml.")
    else:
        rows = []
        prog = st.progress(0)
        status = st.empty()
        total = len(golden_edit)
        prev = st.session_state.get("agreement_results")
        prev_map = {}
        if isinstance(prev, pd.DataFrame) and not prev.empty and "id" in prev.columns:
            for _, pr in prev.iterrows():
                prev_map[str(pr.get("id", ""))] = pr.to_dict()
        reused = 0
        called = 0
        for i, (_, r) in enumerate(golden_edit.iterrows(), start=1):
            item = FeedbackItem(id=str(r["id"]), source=str(r.get("source", "other")).strip() or "other", text=str(r["text"]))
            status.markdown(f"<div style='font-size:13px;color:#1CC29F;font-weight:600;'>Analyzing {i}/{total}: {item.id}</div>", unsafe_allow_html=True)
            prog.progress((i - 1) / max(total, 1))

            prev_row = prev_map.get(str(r["id"]))
            can_reuse = False
            if prev_row:
                same_inputs = (
                    str(prev_row.get("human_theme", "")).strip().lower() == str(r.get("human_theme", "")).strip().lower()
                    and str(prev_row.get("human_stage", "")).strip().lower() == str(r.get("human_stage", "")).strip().lower()
                    and str(prev_row.get("human_signal", "")).strip().lower() == str(r.get("human_settlement_signal", "")).strip().lower()
                    and str(prev_row.get("error", "")).strip() == ""
                    and str(prev_row.get("ai_themes", "")).strip() != ""
                )
                can_reuse = same_inputs

            if can_reuse:
                reused += 1
                rows.append({
                    "id": str(r["id"]),
                    "human_theme": r.get("human_theme", ""),
                    "ai_themes": prev_row.get("ai_themes", ""),
                    "theme_match": bool(prev_row.get("theme_match", False)),
                    "human_stage": r.get("human_stage", ""),
                    "ai_stage": prev_row.get("ai_stage", ""),
                    "stage_match": bool(prev_row.get("stage_match", False)),
                    "human_signal": r.get("human_settlement_signal", ""),
                    "ai_signal": prev_row.get("ai_signal", ""),
                    "signal_match": bool(prev_row.get("signal_match", False)),
                    "ai_pain_point": prev_row.get("ai_pain_point", ""),
                    "ai_quote": prev_row.get("ai_quote", ""),
                    "error": "",
                })
            else:
                called += 1
                try:
                    pred, raw = analyze_item(item, model_name=model_name)
                    ai_theme = pred.themes[0] if pred.themes else ""
                    human_theme = str(r.get("human_theme", "")).strip().lower()
                    ai_themes_lower = [t.lower().strip() for t in pred.themes]
                    theme_match = bool(human_theme) and (human_theme in ai_themes_lower or any(human_theme in t for t in ai_themes_lower))
                    stage_match = str(r.get("human_stage", "")).strip().lower() == str(pred.journey_stage).strip().lower()
                    signal_match = str(r.get("human_settlement_signal", "")).strip().lower() == str(pred.settles_fast_signal).strip().lower()
                    rows.append({
                        "id": str(r["id"]),
                        "human_theme": r.get("human_theme", ""),
                        "ai_themes": ", ".join(pred.themes),
                        "theme_match": theme_match,
                        "human_stage": r.get("human_stage", ""),
                        "ai_stage": pred.journey_stage,
                        "stage_match": stage_match,
                        "human_signal": r.get("human_settlement_signal", ""),
                        "ai_signal": pred.settles_fast_signal,
                        "signal_match": signal_match,
                        "ai_pain_point": pred.pain_point,
                        "ai_quote": pred.quote,
                        "error": "",
                    })
                except Exception as e:
                    rows.append({"id": str(r["id"]), "error": str(e), "theme_match": False, "stage_match": False, "signal_match": False})
            prog.progress(i / max(total, 1))
        status.empty()
        res_df = pd.DataFrame(rows)
        st.markdown(f"<div style='font-size:13px;color:#1CC29F;font-weight:600;margin:4px 0 8px 0;'>Run complete: {called} Gemini calls, {reused} reused from previous results.</div>", unsafe_allow_html=True)
        st.session_state["agreement_results"] = res_df
        st.session_state["agreement_results_source"] = "run_check"
        _save_json_df(AGREEMENT_PATH, res_df)
        ts = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
        run_payload = {"run_at_utc": datetime.now(timezone.utc).isoformat(), "model": model_name, "rows": rows}
        (AGREEMENT_RUNS_DIR / f"agreement_run_{ts}.json").write_text(json.dumps(run_payload, ensure_ascii=False, indent=2), encoding="utf-8")
        st.success(f"Saved agreement results to {AGREEMENT_PATH.as_posix()} and evidence_runs/.")

res = st.session_state.get("agreement_results")
if isinstance(res, pd.DataFrame) and not res.empty and "error" in res.columns:
    valid = res[res["error"].fillna("") == ""].copy()
    if not valid.empty:
        c1, c2, c3 = st.columns(3)
        c1.metric("Theme agreement", f"{valid['theme_match'].mean() * 100:.1f}%")
        c2.metric("Stage agreement", f"{valid['stage_match'].mean() * 100:.1f}%")
        c3.metric("Settlement-signal agreement", f"{valid['signal_match'].mean() * 100:.1f}%")
    def _agreement_table_html(df: pd.DataFrame) -> str:
        if df is None or df.empty:
            return "<div style='color:#5F7C76;font-size:13px;'>No agreement results yet.</div>"
        cols = list(df.columns)
        # friendly headers
        rows_html = []
        for _, r in df.fillna("").iterrows():
            tds = []
            for c in cols:
                v = r.get(c, "")
                if isinstance(v, bool):
                    txt = "PASS" if v else "FAIL"
                    bg = "#EAF9F3" if v else "#FFF1F1"
                    fg = "#127A63" if v else "#B42318"
                    bd = "#CFEDE2" if v else "#F5CFCF"
                    cell = f"<span style='display:inline-block;background:{bg};color:{fg};border:1px solid {bd};border-radius:999px;padding:3px 8px;font-size:11px;font-weight:800;'>{txt}</span>"
                else:
                    safe = str(v).replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
                    if c in ("ai_pain_point","ai_quote","error") and safe:
                        cell = f"<div style='min-width:220px;color:#163B33;font-size:12px;line-height:1.6;'>{safe}</div>"
                    elif c == "id":
                        cell = f"<span style='color:#127A63;font-weight:800;font-size:12px;'>{safe}</span>"
                    else:
                        cell = f"<span style='color:#163B33;font-size:12px;line-height:1.5;'>{safe}</span>"
                tds.append(f"<td style='padding:10px 10px;border-bottom:1px solid #E7F2EE;vertical-align:top;'>{cell}</td>")
            rows_html.append("<tr>" + "".join(tds) + "</tr>")
        head = "".join([f"<th style='text-align:left;padding:10px 10px;border-bottom:2px solid #D7EFE7;color:#127A63;font-size:11px;letter-spacing:0.3px;text-transform:uppercase;white-space:nowrap;'>{str(c).replace('_',' ')}</th>" for c in cols])
        return f"""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);overflow:hidden;margin:8px 0 10px 0;">
  <div style="padding:12px 14px;border-bottom:1px solid #EAF3F0;background:linear-gradient(180deg,#F7FCFA 0%,#FFFFFF 100%);">
    <div style="font-size:13px;font-weight:800;color:#163B33;">Agreement results</div>
    <div style="font-size:11px;color:#5F7C76;margin-top:3px;">Row-level comparison between human labels and AI output.</div>
  </div>
  <div style="overflow-x:auto;">
    <table style="width:100%;border-collapse:collapse;min-width:1200px;">
      <thead><tr style="background:#F7FCFA;">{head}</tr></thead>
      <tbody>{''.join(rows_html)}</tbody>
    </table>
  </div>
</div>"""
    st.markdown(_agreement_table_html(res), unsafe_allow_html=True)

    with st.expander("Agreement analytics (breakdown)", expanded=False):
        if not valid.empty:
            b1, b2 = st.columns(2)
            with b1:
                st.caption("Theme agreement by human_theme")
                if 'human_theme' in valid.columns:
                    t = valid.copy()
                    t['human_theme'] = t['human_theme'].fillna('').astype(str).str.strip().str.lower()
                    g = t.groupby('human_theme')['theme_match'].mean().sort_values(ascending=False)
                    st.dataframe(g.reset_index().rename(columns={'theme_match':'theme_agreement_rate'}), use_container_width=True)
            with b2:
                st.caption("Stage agreement by human_stage")
                if 'human_stage' in valid.columns:
                    t = valid.copy()
                    t['human_stage'] = t['human_stage'].fillna('').astype(str).str.strip().str.lower()
                    g = t.groupby('human_stage')['stage_match'].mean().sort_values(ascending=False)
                    st.dataframe(g.reset_index().rename(columns={'stage_match':'stage_agreement_rate'}), use_container_width=True)
            st.caption("Settlement signal confusion (human -> ai)")
            if 'human_signal' in valid.columns and 'ai_signal' in valid.columns:
                cm = pd.crosstab(valid['human_signal'].fillna('').astype(str), valid['ai_signal'].fillna('').astype(str))
                st.dataframe(cm, use_container_width=True)
        else:
            st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-left:5px solid #1CC29F;border-radius:12px;padding:14px 16px;margin:8px 0 10px 0;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
  <div style="font-size:12px;font-weight:800;color:#127A63;margin-bottom:4px;">No valid rows to analyze</div>
  <div style="font-size:12px;color:#5F7C76;line-height:1.7;">Check that the golden set has rows with non-empty <b>text</b> and expected labels, then run the agreement check again.</div>
</div>
""", unsafe_allow_html=True)

    # Export selected/current agreement run only
    import base64 as _b64
    _ar_json = json.dumps(res.fillna("").to_dict(orient='records'), ensure_ascii=False, indent=2).encode('utf-8')
    _ar_csv = res.fillna("").to_csv(index=False).encode('utf-8')
    st.markdown(f"""
<div style="display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin:8px 0 10px 0;">
  <a download="agreement_results.csv" href="data:text/csv;base64,{_b64.b64encode(_ar_csv).decode()}" style="text-decoration:none;">
    <div style="display:inline-flex;align-items:center;gap:10px;background:#FFFFFF;color:#127A63;border:1px solid #BFE3D5;border-radius:10px;padding:10px 14px;font-size:13px;font-weight:700;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
      <span style="display:inline-flex;align-items:center;justify-content:center;width:20px;height:20px;border-radius:6px;background:#EAF9F3;color:#127A63;font-size:12px;">&#8681;</span>
      <span>Download agreement results CSV</span>
      <span style="color:#5F7C76;font-size:11px;font-weight:600;">(.csv)</span>
    </div>
  </a>
  <a download="agreement_results.json" href="data:application/json;base64,{_b64.b64encode(_ar_json).decode()}" style="text-decoration:none;">
    <div style="display:inline-flex;align-items:center;gap:10px;background:#FFFFFF;color:#127A63;border:1px solid #BFE3D5;border-radius:10px;padding:10px 14px;font-size:13px;font-weight:700;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
      <span style="display:inline-flex;align-items:center;justify-content:center;width:20px;height:20px;border-radius:6px;background:#EAF9F3;color:#127A63;font-size:12px;">&#8681;</span>
      <span>Download agreement results JSON</span>
      <span style="color:#5F7C76;font-size:11px;font-weight:600;">(.json)</span>
    </div>
  </a>
</div>
""", unsafe_allow_html=True)

else:
    st.markdown("""
<div style="background:#F7FCFA;border:1px dashed #BFE3D5;border-radius:14px;padding:16px 18px;margin:8px 0 10px 0;box-shadow:0 1px 2px rgba(16,24,40,0.02);">
  <div style="display:flex;align-items:flex-start;gap:10px;">
    <div style="width:28px;height:28px;border-radius:8px;background:#EAF9F3;color:#127A63;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:14px;flex:0 0 28px;">i</div>
    <div>
      <div style="font-size:13px;font-weight:800;color:#163B33;margin-bottom:4px;">No agreement results yet</div>
      <div style="font-size:12px;color:#5F7C76;line-height:1.7;">Run agreement check to see mismatches/failures.</div>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)


# 4) Failures
_styled_section("STEP 4", "Failures (where engine disagreed)", "Review mismatches and mark accepted/rejected/corrected with reason.")
st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-left:5px solid #1CC29F;border-radius:12px;padding:14px 16px;margin:0 0 12px 0;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
  <div style="font-size:12px;font-weight:800;color:#127A63;margin-bottom:6px;">What this step means</div>
  <div style="font-size:12px;color:#5F7C76;line-height:1.7;">
    Step 4 is where you review the cases where the AI and human labels did not match. These mismatches show the engine’s failure modes and where human judgment is needed.
  </div>
  <div style="margin-top:8px;font-size:12px;color:#5F7C76;line-height:1.7;">
    <b>What to do:</b> review each mismatch, mark it as <b>needs_review / accepted / rejected / corrected</b>, and add a short reason when needed.<br/>
    <b>Why it matters:</b> this prevents blindly trusting AI and creates evidence for what to fix in the prompt, schema, or product logic.
  </div>
</div>
""", unsafe_allow_html=True)
if isinstance(res, pd.DataFrame) and not res.empty:
    mismatches = res[(res.get("theme_match") == False) | (res.get("stage_match") == False) | (res.get("signal_match") == False)].copy()
    if mismatches.empty:
        st.success("No mismatches found in this run.")
    else:
        mismatches["review_status"] = "needs_review"
        mismatches["reason"] = ""
        if "failure_reviews" not in st.session_state or st.session_state["failure_reviews"].empty:
            needed = ["id", "human_theme", "ai_themes", "human_stage", "ai_stage", "human_signal", "ai_signal", "review_status", "reason"]
            for c in needed:
                if c not in mismatches.columns:
                    mismatches[c] = ""
            st.session_state["failure_reviews"] = mismatches[needed].copy()
        fr_df = st.session_state["failure_reviews"].copy()
        _m_total = len(fr_df)
        _m_needs = int((fr_df.get("review_status","needs_review") == "needs_review").sum()) if not fr_df.empty else 0
        _m_corr = int((fr_df.get("review_status","") == "corrected").sum()) if not fr_df.empty else 0
        _m_rej = int((fr_df.get("review_status","") == "rejected").sum()) if not fr_df.empty else 0
        st.markdown(f"""
<div style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin:6px 0 10px 0;">
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
    <div style="font-size:11px;font-weight:800;color:#5F7C76;text-transform:uppercase;letter-spacing:0.4px;margin-bottom:6px;">Mismatches</div>
    <div style="font-size:28px;font-weight:800;color:#163B33;line-height:1;">{_m_total}</div>
  </div>
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
    <div style="font-size:11px;font-weight:800;color:#5F7C76;text-transform:uppercase;letter-spacing:0.4px;margin-bottom:6px;">Needs review</div>
    <div style="font-size:28px;font-weight:800;color:#C47A12;line-height:1;">{_m_needs}</div>
  </div>
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
    <div style="font-size:11px;font-weight:800;color:#5F7C76;text-transform:uppercase;letter-spacing:0.4px;margin-bottom:6px;">Corrected</div>
    <div style="font-size:28px;font-weight:800;color:#127A63;line-height:1;">{_m_corr}</div>
  </div>
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
    <div style="font-size:11px;font-weight:800;color:#5F7C76;text-transform:uppercase;letter-spacing:0.4px;margin-bottom:6px;">Rejected</div>
    <div style="font-size:28px;font-weight:800;color:#B42318;line-height:1;">{_m_rej}</div>
  </div>
</div>
""", unsafe_allow_html=True)
        st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:12px;padding:10px 14px 2px 14px;margin:6px 0 8px 0;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
  <div style="font-size:12px;font-weight:800;color:#127A63;margin-bottom:4px;">Filter failure rows</div>
  <div style="font-size:12px;color:#5F7C76;line-height:1.6;margin-bottom:2px;">Show all rows or focus on a specific review status.</div>
</div>
""", unsafe_allow_html=True)
        st.markdown("""<style>
        .st-key-failure_filter [data-baseweb="select"] > div,
        .st-key-failure_filter [role="group"],
        .st-key-failure_filter .react-aria-ComboBox > div {
            border:1px solid #1CC29F !important;
            background:#FFFFFF !important;
            box-shadow:none !important;
            border-radius:10px !important;
        }
        .st-key-failure_filter [data-baseweb="select"] *,
        .st-key-failure_filter [data-baseweb="select"] span,
        .st-key-failure_filter [data-baseweb="select"] input,
        .st-key-failure_filter input,
        .st-key-failure_filter div {
            color:#1CC29F !important;
            -webkit-text-fill-color:#1CC29F !important;
        }
        .st-key-failure_filter svg { fill:#1CC29F !important; color:#1CC29F !important; }
        </style>""", unsafe_allow_html=True)
        filter_status = st.selectbox("Filter failure rows", ["all","needs_review","accepted","rejected","corrected"], key="failure_filter", label_visibility="collapsed")

        st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:12px;padding:10px 14px 2px 14px;margin:6px 0 8px 0;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
  <div style="font-size:12px;font-weight:800;color:#127A63;margin-bottom:4px;">Bulk set status for filtered rows</div>
  <div style="font-size:12px;color:#5F7C76;line-height:1.6;margin-bottom:2px;">Apply one review status to all rows in the current filter.</div>
</div>
""", unsafe_allow_html=True)
        st.markdown("""<style>
        .st-key-bulk_failure_status [data-baseweb="select"] > div,
        .st-key-bulk_failure_status [role="group"],
        .st-key-bulk_failure_status .react-aria-ComboBox > div {
            border:1px solid #1CC29F !important;
            background:#FFFFFF !important;
            box-shadow:none !important;
            border-radius:10px !important;
        }
        .st-key-bulk_failure_status [data-baseweb="select"] *,
        .st-key-bulk_failure_status [data-baseweb="select"] span,
        .st-key-bulk_failure_status [data-baseweb="select"] input,
        .st-key-bulk_failure_status input,
        .st-key-bulk_failure_status div {
            color:#1CC29F !important;
            -webkit-text-fill-color:#1CC29F !important;
        }
        .st-key-bulk_failure_status svg { fill:#1CC29F !important; color:#1CC29F !important; }
        </style>""", unsafe_allow_html=True)
        bulk1, bulk2, _sp = st.columns([2.6, 0.7, 0.7], vertical_alignment="bottom")
        with bulk1:
            bulk_status = st.selectbox("Bulk set status for filtered rows", ["(no change)","needs_review","accepted","rejected","corrected"], key="bulk_failure_status", label_visibility="collapsed")
        with bulk2:
            st.markdown("""<style>
            .st-key-apply_bulk_status_btn button {
                min-height: 40px !important;
                height: 40px !important;
                padding: 6px 14px !important;
                margin-top: 0px !important;
            }
            </style>""", unsafe_allow_html=True)
            apply_bulk = st.button("Apply bulk status", type="primary", use_container_width=True, key="apply_bulk_status_btn")

        if apply_bulk:
            if bulk_status == "(no change)":
                st.session_state["bulk_status_msg"] = "Select a status other than (no change) to apply bulk update."
            elif not fr_df.empty:
                mask = pd.Series([True]*len(fr_df)) if filter_status == 'all' else (fr_df.get('review_status','') == filter_status)
                fr_df.loc[mask, 'review_status'] = bulk_status
                fr_df.loc[mask, 'reviewed_at_utc'] = _now_iso()
                st.session_state["failure_reviews"] = fr_df
                _save_json_df(FAILURE_REVIEWS_PATH, fr_df)
                st.session_state["bulk_status_msg"] = ""
                st.rerun()
            else:
                st.session_state["bulk_status_msg"] = "No failure rows to update."
        if st.session_state.get("bulk_status_msg"):
            st.markdown(f"""
<div style="background:#F7FCFA;border:1px solid #D7EFE7;border-left:5px solid #1CC29F;border-radius:10px;padding:10px 14px;margin:6px 0 8px 0;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
  <div style="font-size:12px;color:#127A63;font-weight:700;line-height:1.5;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;">{st.session_state.get('bulk_status_msg')}</div>
</div>
""", unsafe_allow_html=True)

        view_df = fr_df if filter_status == "all" else fr_df[fr_df.get("review_status","") == filter_status]
        def _status_badge(val):
            v = str(val or "").strip().lower()
            if v == "corrected":
                bg, fg, bd = "#EAF9F3", "#127A63", "#CFEDE2"
            elif v == "rejected":
                bg, fg, bd = "#FFF1F1", "#B42318", "#F5CFCF"
            elif v == "accepted":
                bg, fg, bd = "#EEF6FF", "#1D4ED8", "#D6E6FF"
            else:
                bg, fg, bd = "#FFF8E8", "#C47A12", "#F3E2B8"
                v = v or "needs_review"
            return f"<span style='display:inline-block;background:{bg};color:{fg};border:1px solid {bd};border-radius:999px;padding:3px 8px;font-size:11px;font-weight:800;white-space:nowrap;'>{v}</span>"

        def _fr_table_html(df):
            if df is None or df.empty:
                return """
<div style='background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:16px 18px;margin:8px 0 10px 0;box-shadow:0 1px 2px rgba(16,24,40,0.04);'>
  <div style='font-size:13px;font-weight:800;color:#163B33;margin-bottom:4px;'>Failure review rows</div>
  <div style='font-size:12px;color:#5F7C76;'>No rows for the selected filter.</div>
</div>"""
            cols = list(df.columns)
            rows_html = []
            for _, row in df.iterrows():
                tds = []
                for c in cols:
                    v = row.get(c, "")
                    if c == "review_status":
                        cell = _status_badge(v)
                    else:
                        safe = str(v).replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
                        if c in ("human_theme","ai_themes","human_stage","ai_stage","human_signal","ai_signal","reason") and safe:
                            cell = f"<div style='min-width:180px;color:#163B33;font-size:12px;line-height:1.6;'>{safe}</div>"
                        elif c == "id":
                            cell = f"<span style='color:#127A63;font-weight:800;font-size:12px;'>{safe}</span>"
                        else:
                            cell = f"<span style='color:#163B33;font-size:12px;line-height:1.5;'>{safe}</span>"
                    tds.append(f"<td style='padding:10px 10px;border-bottom:1px solid #E7F2EE;vertical-align:top;'>{cell}</td>")
                rows_html.append("<tr>" + "".join(tds) + "</tr>")
            head = "".join([f"<th style='text-align:left;padding:10px 10px;border-bottom:2px solid #D7EFE7;color:#127A63;font-size:11px;letter-spacing:0.3px;text-transform:uppercase;white-space:nowrap;'>{str(c).replace('_',' ')}</th>" for c in cols])
            return f"""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);overflow:hidden;margin:8px 0 10px 0;">
  <div style="padding:12px 14px;border-bottom:1px solid #EAF3F0;background:linear-gradient(180deg,#F7FCFA 0%,#FFFFFF 100%);">
    <div style="font-size:13px;font-weight:800;color:#163B33;">Failure review rows</div>
    <div style="font-size:11px;color:#5F7C76;margin-top:3px;">Review mismatched rows and update review status/reason as needed.</div>
  </div>
  <div style="overflow-x:auto;">
    <table style="width:100%;border-collapse:collapse;min-width:1200px;">
      <thead><tr style="background:#F7FCFA;">{head}</tr></thead>
      <tbody>{''.join(rows_html)}</tbody>
    </table>
  </div>
</div>"""

        st.markdown(_fr_table_html(view_df), unsafe_allow_html=True)

        import base64 as _b64
        _fr_df = st.session_state.get("failure_reviews", fr_df).fillna("")
        _fr_csv = _fr_df.to_csv(index=False).encode('utf-8')
        _fr_json = json.dumps(_fr_df.to_dict(orient="records"), ensure_ascii=False, indent=2).encode('utf-8')
        st.markdown(f"""
<div style="display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin:8px 0 10px 0;">
  <a download="evidence_failure_reviews.csv" href="data:text/csv;base64,{_b64.b64encode(_fr_csv).decode()}" style="text-decoration:none;">
    <div style="display:inline-flex;align-items:center;gap:10px;background:#FFFFFF;color:#127A63;border:1px solid #BFE3D5;border-radius:10px;padding:10px 14px;font-size:13px;font-weight:700;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
      <span style="display:inline-flex;align-items:center;justify-content:center;width:20px;height:20px;border-radius:6px;background:#EAF9F3;color:#127A63;font-size:12px;">&#8681;</span>
      <span>Download failure reviews CSV</span>
      <span style="color:#5F7C76;font-size:11px;font-weight:600;">(.csv)</span>
    </div>
  </a>
  <a download="evidence_failure_reviews.json" href="data:application/json;base64,{_b64.b64encode(_fr_json).decode()}" style="text-decoration:none;">
    <div style="display:inline-flex;align-items:center;gap:10px;background:#FFFFFF;color:#127A63;border:1px solid #BFE3D5;border-radius:10px;padding:10px 14px;font-size:13px;font-weight:700;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
      <span style="display:inline-flex;align-items:center;justify-content:center;width:20px;height:20px;border-radius:6px;background:#EAF9F3;color:#127A63;font-size:12px;">&#8681;</span>
      <span>Download failure reviews JSON</span>
      <span style="color:#5F7C76;font-size:11px;font-weight:600;">(.json)</span>
    </div>
  </a>
</div>
""", unsafe_allow_html=True)
else:
    st.markdown("""
<div style="background:#F7FCFA;border:1px dashed #BFE3D5;border-radius:14px;padding:16px 18px;margin:8px 0 10px 0;box-shadow:0 1px 2px rgba(16,24,40,0.02);">
  <div style="display:flex;align-items:flex-start;gap:10px;">
    <div style="width:28px;height:28px;border-radius:8px;background:#EAF9F3;color:#127A63;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:14px;flex:0 0 28px;">i</div>
    <div>
      <div style="font-size:13px;font-weight:800;color:#163B33;margin-bottom:4px;">No failure review data yet</div>
      <div style="font-size:12px;color:#5F7C76;line-height:1.7;">Run <b>STEP 3: Agreement check</b> first to generate mismatch rows, then review them here.</div>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)

# 5) Rejected/corrected AI outputs
_styled_section("STEP 5", "Rejected/corrected AI outputs (2-3+ examples)", "Document where you rejected or corrected AI output and why.")
st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-left:5px solid #1CC29F;border-radius:12px;padding:14px 16px;margin:0 0 12px 0;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
  <div style="font-size:12px;font-weight:800;color:#127A63;margin-bottom:6px;">What this step means</div>
  <div style="font-size:12px;color:#5F7C76;line-height:1.7;">
    Step 5 documents concrete examples where the AI output was <b>wrong, incomplete, or misleading</b> and what the correct interpretation should be.
  </div>
  <div style="margin-top:8px;font-size:12px;color:#5F7C76;line-height:1.7;">
    <b>Include:</b> the original text, AI output, your corrected output, and a short reason.<br/>
    <b>Why it matters:</b> this shows human-in-the-loop judgment and gives clear evidence for improving prompts, schema, or product decisions.
  </div>
</div>
""", unsafe_allow_html=True)

corr_df = st.session_state.get("corrections", pd.DataFrame()).copy()
if not isinstance(corr_df, pd.DataFrame):
    corr_df = pd.DataFrame()
corrections_edit = corr_df.copy()

def _corrections_table_html(df):
    if df is None or df.empty:
        return """
<div style='background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:16px 18px;margin:8px 0 10px 0;box-shadow:0 1px 2px rgba(16,24,40,0.04);'>
  <div style='font-size:13px;font-weight:800;color:#163B33;margin-bottom:4px;'>Rejected/corrected AI outputs</div>
  <div style='font-size:12px;color:#5F7C76;'>No correction examples yet. Add rejected/corrected AI output examples to your evidence corrections data.</div>
</div>"""
    cols = list(df.columns)
    rows_html = []
    for _, row in df.iterrows():
        tds = []
        for c in cols:
            safe = str(row.get(c, "")).replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
            if c == "id":
                cell = f"<span style='color:#127A63;font-weight:800;font-size:12px;'>{safe}</span>"
            elif safe:
                cell = f"<div style='min-width:180px;color:#163B33;font-size:12px;line-height:1.6;'>{safe}</div>"
            else:
                cell = "<span style='color:#8AA39B;font-size:12px;'>—</span>"
            tds.append(f"<td style='padding:10px 10px;border-bottom:1px solid #E7F2EE;vertical-align:top;'>{cell}</td>")
        rows_html.append("<tr>" + "".join(tds) + "</tr>")
    head = "".join([f"<th style='text-align:left;padding:10px 10px;border-bottom:2px solid #D7EFE7;color:#127A63;font-size:11px;letter-spacing:0.3px;text-transform:uppercase;white-space:nowrap;'>{str(c).replace('_',' ')}</th>" for c in cols])
    return f"""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);overflow:hidden;margin:8px 0 10px 0;">
  <div style="padding:12px 14px;border-bottom:1px solid #EAF3F0;background:linear-gradient(180deg,#F7FCFA 0%,#FFFFFF 100%);">
    <div style="font-size:13px;font-weight:800;color:#163B33;">Rejected/corrected AI outputs</div>
    <div style="font-size:11px;color:#5F7C76;margin-top:3px;">Examples where AI output was rejected or corrected, with reasoning.</div>
  </div>
  <div style="overflow-x:auto;">
    <table style="width:100%;border-collapse:collapse;min-width:1200px;">
      <thead><tr style="background:#F7FCFA;">{head}</tr></thead>
      <tbody>{''.join(rows_html)}</tbody>
    </table>
  </div>
</div>"""

st.markdown(_corrections_table_html(corr_df), unsafe_allow_html=True)

corr_export_df = st.session_state.get("corrections", pd.DataFrame())
if not isinstance(corr_export_df, pd.DataFrame):
    corr_export_df = pd.DataFrame()
import base64 as _b64
_corr_csv = corr_export_df.fillna("").to_csv(index=False).encode('utf-8')
_corr_json = json.dumps(corr_export_df.fillna("").to_dict(orient="records"), ensure_ascii=False, indent=2).encode('utf-8')
st.markdown(f"""
<div style="display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin:8px 0 10px 0;">
  <a download="evidence_corrections.csv" href="data:text/csv;base64,{_b64.b64encode(_corr_csv).decode()}" style="text-decoration:none;">
    <div style="display:inline-flex;align-items:center;gap:10px;background:#FFFFFF;color:#127A63;border:1px solid #BFE3D5;border-radius:10px;padding:10px 14px;font-size:13px;font-weight:700;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
      <span style="display:inline-flex;align-items:center;justify-content:center;width:20px;height:20px;border-radius:6px;background:#EAF9F3;color:#127A63;font-size:12px;">&#8681;</span>
      <span>Download corrections CSV</span>
      <span style="color:#5F7C76;font-size:11px;font-weight:600;">(.csv)</span>
    </div>
  </a>
  <a download="evidence_corrections.json" href="data:application/json;base64,{_b64.b64encode(_corr_json).decode()}" style="text-decoration:none;">
    <div style="display:inline-flex;align-items:center;gap:10px;background:#FFFFFF;color:#127A63;border:1px solid #BFE3D5;border-radius:10px;padding:10px 14px;font-size:13px;font-weight:700;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
      <span style="display:inline-flex;align-items:center;justify-content:center;width:20px;height:20px;border-radius:6px;background:#EAF9F3;color:#127A63;font-size:12px;">&#8681;</span>
      <span>Download corrections JSON</span>
      <span style="color:#5F7C76;font-size:11px;font-weight:600;">(.json)</span>
    </div>
  </a>
</div>
""", unsafe_allow_html=True)

# Export
_styled_section("EXPORT", "Export evidence log", "Download the evidence log as JSON or Markdown for mentor review or sharing.")
export = {
    "meta": st.session_state.get("evidence_meta", {}),
    "sources": sources_edit.fillna("").to_dict(orient="records"),
    "golden_set": golden_edit.fillna("").to_dict(orient="records"),
    "agreement_results": res.fillna("").to_dict(orient="records") if isinstance(res, pd.DataFrame) else [],
    "failure_reviews": st.session_state.get("failure_reviews", pd.DataFrame()).fillna("").to_dict(orient="records") if isinstance(st.session_state.get("failure_reviews"), pd.DataFrame) else [],
    "corrections": corrections_edit.fillna("").to_dict(orient="records"),
}

def df_to_md(df: pd.DataFrame) -> str:
    if df is None or df.empty:
        return "_No data_"
    cols = [str(c) for c in df.columns]
    lines = ["| " + " | ".join(cols) + " |", "| " + " | ".join(["---"] * len(cols)) + " |"]
    for _, row in df.iterrows():
        vals = [str(row.get(c, "")).replace("\n", " ").replace("|", "/") for c in cols]
        lines.append("| " + " | ".join(vals) + " |")
    return "\n".join(lines)

meta = st.session_state.get("evidence_meta", {})
md_lines = ["# AI Evidence Log", "", f"Share URL: {meta.get('share_url','')}", f"Reviewer: {meta.get('reviewer','')}", "", "## 1) Sources & volume", df_to_md(sources_edit), "", "## 2) Golden set", df_to_md(golden_edit), "", "## 3) Agreement results"]
if isinstance(res, pd.DataFrame) and not res.empty:
    md_lines.append(df_to_md(res))
md_lines += ["", "## 4) Failure reviews"]
fr = st.session_state.get("failure_reviews")
if isinstance(fr, pd.DataFrame) and not fr.empty:
    md_lines.append(df_to_md(fr))
md_lines += ["", "## 5) Rejected/corrected AI outputs", df_to_md(corrections_edit)]
md_text = "\n".join(md_lines)

import base64 as _b64
_export_json = json.dumps(export, ensure_ascii=False, indent=2).encode('utf-8')
_export_md = md_text.encode('utf-8')
st.markdown(f"""
<div style="display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin:8px 0 10px 0;">
  <a download="ai_evidence_log.json" href="data:application/json;base64,{_b64.b64encode(_export_json).decode()}" style="text-decoration:none;">
    <div style="display:inline-flex;align-items:center;gap:10px;background:#FFFFFF;color:#127A63;border:1px solid #BFE3D5;border-radius:10px;padding:10px 14px;font-size:13px;font-weight:700;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
      <span style="display:inline-flex;align-items:center;justify-content:center;width:20px;height:20px;border-radius:6px;background:#EAF9F3;color:#127A63;font-size:12px;">&#8681;</span>
      <span>Download evidence log JSON</span>
      <span style="color:#5F7C76;font-size:11px;font-weight:600;">(.json)</span>
    </div>
  </a>
  <a download="ai_evidence_log.md" href="data:text/markdown;base64,{_b64.b64encode(_export_md).decode()}" style="text-decoration:none;">
    <div style="display:inline-flex;align-items:center;gap:10px;background:#FFFFFF;color:#127A63;border:1px solid #BFE3D5;border-radius:10px;padding:10px 14px;font-size:13px;font-weight:700;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
      <span style="display:inline-flex;align-items:center;justify-content:center;width:20px;height:20px;border-radius:6px;background:#EAF9F3;color:#127A63;font-size:12px;">&#8681;</span>
      <span>Download evidence log Markdown</span>
      <span style="color:#5F7C76;font-size:11px;font-weight:600;">(.md)</span>
    </div>
  </a>
</div>
""", unsafe_allow_html=True)
