import base64
import json
from pathlib import Path

import pandas as pd
import streamlit as st

from src.discovery import analyze_item, default_discovery_model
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

GOLDEN_PATH = Path("data/golden_set.csv")

# 1) Sources & volume
st.subheader("1) Sources & volume")
st.write("Document only publicly accessible sources. No logged-in scraping.")
default_sources = pd.DataFrame([
    {"source": "Google Play Store reviews (Splitwise)", "number_of_items": 0, "collection_method": "Public pages/manual export", "date_range": "", "access_note": "Publicly accessible only; no logged-in scraping"},
    {"source": "Apple App Store reviews (Splitwise)", "number_of_items": 0, "collection_method": "Public pages/manual export", "date_range": "", "access_note": "Publicly accessible only; no logged-in scraping"},
    {"source": "Reddit (r/india, r/personalfinanceindia, travel/flatmate threads)", "number_of_items": 0, "collection_method": "Public threads/manual copy", "date_range": "", "access_note": "Publicly accessible only; no logged-in scraping; anonymize usernames"},
    {"source": "YouTube comments (travel/flatmate money videos)", "number_of_items": 0, "collection_method": "Public comments/manual sample", "date_range": "", "access_note": "Publicly accessible only; no logged-in scraping"},
    {"source": "Blogs/articles about splitting expenses in India", "number_of_items": 0, "collection_method": "Public articles/manual notes", "date_range": "", "access_note": "Publicly accessible only; cite URL/note"},
])
if "evidence_sources" not in st.session_state:
    st.session_state["evidence_sources"] = default_sources
sources_edit = st.data_editor(st.session_state["evidence_sources"], num_rows="dynamic", use_container_width=True, key="sources_editor")
st.session_state["evidence_sources"] = sources_edit

# 2) Golden set
st.subheader("2) Golden set (20 items, labeled by hand)")
st.write("Load/edit the golden set. Labels are your human ground truth for evaluating the engine.")
golden = pd.read_csv(GOLDEN_PATH).fillna("")
expected_cols = ["id", "text", "source", "human_theme", "human_stage", "human_settlement_signal", "notes"]
for col in expected_cols:
    if col not in golden.columns:
        golden[col] = ""
golden = golden[expected_cols]
golden_edit = st.data_editor(golden, num_rows="dynamic", use_container_width=True, key="golden_editor")
col1, col2 = st.columns(2)
with col1:
    if st.button("Save golden set"):
        golden_edit.to_csv(GOLDEN_PATH, index=False)
        st.success("Saved to data/golden_set.csv")
with col2:
    st.download_button("Download golden set CSV", data=golden_edit.to_csv(index=False), file_name="golden_set.csv", mime="text/csv")

# 3) Agreement check
st.subheader("3) Agreement check")
st.write("Run the engine on the golden set and compute % agreement for theme/stage/settlement signal.")
model_name = st.text_input("Gemini model for evaluation", value=default_discovery_model())
if st.button("Run agreement check"):
    if not has_api_key():
        st.error("Missing GEMINI_API_KEY. Add it to .streamlit/secrets.toml.")
    else:
        rows = []
        prog = st.progress(0)
        total = len(golden_edit)
        for i, (_, r) in enumerate(golden_edit.iterrows(), start=1):
            item = FeedbackItem(id=str(r["id"]), source=str(r.get("source", "other")).strip() or "other", text=str(r["text"]))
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
        st.session_state["agreement_results"] = pd.DataFrame(rows)

res = st.session_state.get("agreement_results")
if isinstance(res, pd.DataFrame) and not res.empty and "error" in res.columns:
    valid = res[res["error"].fillna("") == ""].copy()
    if not valid.empty:
        c1, c2, c3 = st.columns(3)
        c1.metric("Theme agreement", f"{valid['theme_match'].mean() * 100:.1f}%")
        c2.metric("Stage agreement", f"{valid['stage_match'].mean() * 100:.1f}%")
        c3.metric("Settlement-signal agreement", f"{valid['signal_match'].mean() * 100:.1f}%")
    st.dataframe(res, use_container_width=True)

    # 4) Failures
    st.subheader("4) Failures (where engine disagreed)")
    mismatches = res[(res.get("theme_match") == False) | (res.get("stage_match") == False) | (res.get("signal_match") == False)].copy()
    if mismatches.empty:
        st.success("No mismatches found in this run.")
    else:
        mismatches["review_status"] = "needs_review"
        mismatches["reason"] = ""
        if "failure_reviews" not in st.session_state:
            st.session_state["failure_reviews"] = mismatches[["id", "human_theme", "ai_themes", "human_stage", "ai_stage", "human_signal", "ai_signal", "review_status", "reason"]]
        st.session_state["failure_reviews"] = st.data_editor(
            st.session_state["failure_reviews"], num_rows="dynamic", use_container_width=True, key="failure_editor",
            column_config={"review_status": st.column_config.SelectboxColumn("review_status", options=["needs_review", "accepted", "rejected", "corrected"])}
        )
else:
    st.info("Run agreement check to see mismatches/failures.")

# 5) Rejected/corrected AI outputs
st.subheader("5) Rejected/corrected AI outputs (2-3+ examples)")
st.write("Document where you rejected or corrected AI output and why.")
default_corrections = pd.DataFrame([
    {"date": "2026-12-23", "context": "Discovery item #13", "ai_output_summary": "AI labeled as 'payment rail issue'", "why_rejected_corrected": "User doubted the split/trust, not UPI failure; corrected to trust_in_balance", "final_decision": "Use trust/clarity theme"},
    {"date": "2026-12-23", "context": "MVP test messy input", "ai_output_summary": "AI assumed Friend A paid full amount", "why_rejected_corrected": "Input only said 'paid by UPI'; amount/date unconfirmed", "final_decision": "Add ambiguity flag and missing-info question"},
    {"date": "2026-12-23", "context": "Synthesis", "ai_output_summary": "AI suggested automated reminders", "why_rejected_corrected": "Violates constraint (no nudges/reminders to owers)", "final_decision": "Rejected; replaced with user-side clarity/plan"},
])
if "corrections" not in st.session_state:
    st.session_state["corrections"] = default_corrections
corrections_edit = st.data_editor(st.session_state["corrections"], num_rows="dynamic", use_container_width=True, key="corrections_editor")
st.session_state["corrections"] = corrections_edit

# Export
st.subheader("Export evidence log")
export = {
    "sources": sources_edit.to_dict(orient="records"),
    "golden_set": golden_edit.to_dict(orient="records"),
    "agreement_results": res.to_dict(orient="records") if isinstance(res, pd.DataFrame) else [],
    "failure_reviews": st.session_state.get("failure_reviews", pd.DataFrame()).to_dict(orient="records") if isinstance(st.session_state.get("failure_reviews"), pd.DataFrame) else [],
    "corrections": corrections_edit.to_dict(orient="records"),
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

md_lines = ["# AI Evidence Log", "", "## 1) Sources & volume", df_to_md(sources_edit), "", "## 2) Golden set", df_to_md(golden_edit), "", "## 3) Agreement results"]
if isinstance(res, pd.DataFrame) and not res.empty:
    md_lines.append(df_to_md(res))
md_lines += ["", "## 4) Failure reviews"]
fr = st.session_state.get("failure_reviews")
if isinstance(fr, pd.DataFrame) and not fr.empty:
    md_lines.append(df_to_md(fr))
md_lines += ["", "## 5) Rejected/corrected AI outputs", df_to_md(corrections_edit)]
md_text = "\n".join(md_lines)

st.download_button("Download evidence log JSON", data=json.dumps(export, ensure_ascii=False, indent=2), file_name="ai_evidence_log.json", mime="application/json")
st.download_button("Download evidence log Markdown", data=md_text, file_name="ai_evidence_log.md", mime="text/markdown")
