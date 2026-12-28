import base64
import json
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

from src.discovery import analyze_item, df_to_items, load_feedback_csv, synthesize
from src.llm import has_api_key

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

st.info(
    "**Limits:** Uses only public/user-provided data you supply (CSV). No logged-in scraping, no app scraping, no PII. "
    "Public posts over-represent complaints; quietly settled expenses leave little trace — validate with the Evidence Log and primary research."
)

with st.expander("How it works (1-slide summary)"):
    st.markdown(
        """
**Input** → public feedback CSV (reviews/Reddit/YouTube/blog/social).  
**Per-item labeling** → structured JSON (theme, journey stage, role, group type, fast/slow signal, pain point, quote).  
**Synthesis** → themes + quantified opportunity areas ranked for 7-day settlement impact.  
**Human validation** → golden set, agreement %, failures, rejected/corrected AI outputs.  
**Opportunity ranking** → impact on 7-day settlement × evidence strength × confidence.
"""
    )

DATA_PATH = Path("data/sample_feedback.csv")
uploaded = st.file_uploader("Upload feedback CSV (columns: source,text,date,group_type,url_or_note; id optional)", type=["csv"])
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
df["text"] = df["text"].astype(str).str.strip()
df = df[df["text"] != ""].copy()
df["source"] = df["source"].astype(str).str.strip().replace("", "other")
df["group_type"] = df["group_type"].astype(str).str.strip()
if df.empty:
    st.error("No valid rows found. Ensure CSV has non-empty 'text' and 'source' columns.")
    st.stop()

st.success(f"Loaded {len(df)} rows from {source_label}.")
c1, c2, c3 = st.columns(3)
c1.metric("Rows", len(df))
c2.metric("Sources", df["source"].nunique())
c3.metric("Group types", df["group_type"].replace("", "unknown").nunique())

col_a, col_b = st.columns(2)
with col_a:
    st.subheader("Source breakdown")
    st.plotly_chart(px.bar(df["source"].value_counts().reset_index(), x="source", y="count"), use_container_width=True)
with col_b:
    st.subheader("Group type breakdown")
    gt = df["group_type"].replace("", "unknown").value_counts().reset_index()
    gt.columns = ["group_type", "count"]
    st.plotly_chart(px.bar(gt, x="group_type", y="count"), use_container_width=True)

st.dataframe(df, use_container_width=True)

st.divider()
st.subheader("Run analysis")
max_rows = st.slider("Rows to analyze (cost control / batch cap)", 1, max(1, min(50, len(df))), min(20, len(df)))
model_name = st.text_input("Gemini model", value="gemini-1.5-pro")
run = st.button("Analyze sample/batch", type="primary")

if run:
    if not has_api_key():
        st.error("Missing GEMINI_API_KEY. Add it to .streamlit/secrets.toml or use the sample run below.")
    else:
        items = df_to_items(df.head(max_rows))
        analyses = []
        raw_items = []
        prog = st.progress(0)
        status = st.empty()
        for i, item in enumerate(items, start=1):
            status.write(f"Analyzing {i}/{len(items)}: {item.id}")
            try:
                analysis, raw = analyze_item(item, model_name=model_name)
                analyses.append(analysis)
                raw_items.append({"id": item.id, "raw": raw, "parsed": analysis.model_dump()})
            except Exception as e:
                raw_items.append({"id": item.id, "error": str(e)})
            prog.progress(i / len(items))
        if not analyses:
            st.error("No items were analyzed successfully. Check data/API errors.")
        else:
            status.write("Synthesizing themes and opportunities...")
            synthesis, synthesis_raw = synthesize(analyses, model_name=model_name)
            result = {
                "source": source_label,
                "rows_analyzed": len(analyses),
                "analyses": [a.model_dump() for a in analyses],
                "synthesis": synthesis.model_dump(),
                "synthesis_raw": synthesis_raw,
                "item_raw": raw_items,
            }
            st.session_state["discovery_result"] = result
            Path("data/last_discovery_run.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
            st.success("Analysis complete. Saved to session and data/last_discovery_run.json")

# Demo/sample result for no-key mode
if "discovery_result" not in st.session_state:
    st.info("No live run yet. You can load a sample synthesized view for demo mode.")
    if st.button("Load demo synthesis"):
        st.session_state["discovery_result"] = {
            "rows_analyzed": 20,
            "analyses": [],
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

result = st.session_state.get("discovery_result")
if result:
    st.divider()
    st.subheader("Synthesis")
    syn = result["synthesis"]
    st.markdown(f"**Recommended focus:** {syn.get('recommended_focus','')}")

    st.markdown("### Unknowns / biases (required)")
    for b in syn.get("unknowns_and_biases", []):
        st.write(f"- {b}")

    tdf = pd.DataFrame(syn.get("themes", []))
    if not tdf.empty:
        st.markdown("### Themes")
        st.dataframe(tdf, use_container_width=True)

    odf = pd.DataFrame(syn.get("opportunity_areas", []))
    if not odf.empty:
        odf = odf.copy()
        # Simple transparent ranking: evidence strength x confidence (impact proxy reviewed by PM)
        odf["rank_score"] = odf.get("evidence_count", 0).fillna(0) * odf.get("confidence_0_1", 0).fillna(0)
        odf = odf.sort_values(["rank_score", "evidence_count", "confidence_0_1"], ascending=False)
        st.markdown("### Opportunity areas (ranked)")
        st.caption("Ranking score = evidence_count × confidence (proxy). Validate impact on 7-day settlement with research.")
        st.dataframe(odf, use_container_width=True)
        fig = px.bar(odf, x="name", y="rank_score", color="confidence_0_1", hover_data=["evidence_count", "affected_metric_step"], title="Opportunity ranking (evidence × confidence)")
        st.plotly_chart(fig, use_container_width=True)

        st.markdown("### Evidence quotes")
        for _, row in odf.iterrows():
            quotes = row.get("sample_quotes", []) or []
            if quotes:
                st.markdown(f"**{row.get('name','')}**")
                for q in quotes:
                    st.write(f"- \"{q}\"")

    adf = pd.DataFrame(result.get("analyses", []))
    if not adf.empty:
        st.markdown("### Per-item analysis")
        st.dataframe(adf, use_container_width=True)
        st.download_button("Download item analyses CSV", data=adf.to_csv(index=False), file_name="discovery_item_analyses.csv", mime="text/csv")

    st.download_button("Download discovery JSON", data=json.dumps(result, ensure_ascii=False, indent=2), file_name="discovery_result.json", mime="application/json")
    if not tdf.empty:
        st.download_button("Download themes CSV", data=tdf.to_csv(index=False), file_name="discovery_themes.csv", mime="text/csv")
