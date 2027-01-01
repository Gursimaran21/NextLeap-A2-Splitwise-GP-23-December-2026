import base64
import json
from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

_icon = Path(__file__).resolve().parents[1] / "assets" / "Metric Decomposition Dashboard.png"
if _icon.exists():
    _b64 = base64.b64encode(_icon.read_bytes()).decode()
    st.markdown(
        f"""
<div style="display:flex;align-items:center;gap:10px;margin-bottom:0;">
  <img src="data:image/png;base64,{_b64}" alt="Metric Decomposition icon" style="width:56px;height:56px;object-fit:contain;" />
  <h1 style="color:#1CC29F;margin:0;">Metric Decomposition</h1>
</div>
""",
        unsafe_allow_html=True,
    )
else:
    st.markdown('<h1 style="color:#1CC29F;margin-bottom:0;">Metric Decomposition</h1>', unsafe_allow_html=True)
st.caption("Break down the north-star metric into product outcomes and user behaviors to identify where 7-day settlement drops off.")

st.markdown(
    """
<style>
.js-plotly-plot .plotly .modebar { top: 6px !important; right: 8px !important; }
.js-plotly-plot .plotly .modebar-group {
  background: rgba(255,255,255,0.96) !important;
  border: 1px solid #D7EFE7 !important;
  border-radius: 8px !important;
  margin-left: 6px !important;
  padding: 2px 4px !important;
  box-shadow: 0 1px 2px rgba(16,24,40,0.06);
}
.js-plotly-plot .plotly .modebar-btn { color: #127A63 !important; opacity: 1 !important; }
.js-plotly-plot .plotly .modebar-btn svg path { fill: #127A63 !important; stroke: #127A63 !important; }
.js-plotly-plot .plotly .modebar-btn svg { width: 16px !important; height: 16px !important; }
.js-plotly-plot .plotly .modebar-btn:hover { background: #EAF9F3 !important; border-radius: 6px; }
.js-plotly-plot .plotly .modebar-btn:hover svg path { fill: #0F6B58 !important; stroke: #0F6B58 !important; }
.js-plotly-plot .plotly .modebar-btn.active svg path { fill: #1CC29F !important; stroke: #1CC29F !important; }
</style>
""",
    unsafe_allow_html=True,
)

chart_config = {
    "displaylogo": False,
    "displayModeBar": True,
    "responsive": True,
    "scrollZoom": True,
    "doubleClick": "reset+autosize",
    "modeBarButtonsToRemove": ["lasso2d", "select2d"],
    "toImageButtonOptions": {"format": "png", "filename": "metric_funnel", "height": 500, "width": 900, "scale": 2},
}

st.markdown("<h2 style='margin-top:-1.8rem;margin-bottom:0.15rem;'>🎯 North-star metric</h2>", unsafe_allow_html=True)
st.markdown(
    """
<div style="background:linear-gradient(135deg,#E9FBF6 0%,#F7FFFD 100%);border:1px solid #BFEFE2;border-left:6px solid #1CC29F;border-radius:14px;padding:18px 20px;margin:6px 0 14px 0;">
  <div style="font-size:12px;font-weight:700;letter-spacing:0.08em;color:#0F8F73;text-transform:uppercase;margin-bottom:6px;">🎯 North-star metric</div>
  <div style="font-size:28px;font-weight:800;color:#163B33;line-height:1.25;">% of shared expenses fully settled within 7 days of being added</div>
  <div style="margin-top:10px;color:#35524B;font-size:14px;">Measures real closure: an expense succeeds only when every participant's share is settled and recorded.</div>
</div>
""",
    unsafe_allow_html=True,
)

c1, c2, c3 = st.columns(3)
with c1:
    st.markdown(
        """
<div style="background:#FFFFFF;border:1px solid #E6ECEA;border-radius:12px;padding:14px;min-height:150px;">
  <div style="color:#1CC29F;font-weight:700;font-size:13px;margin-bottom:6px;">📊 DENOMINATOR</div>
  <div style="color:#1F2D2A;font-size:14px;">Shared expenses added (with <b>&ge; 2 participants</b>).</div>
</div>
""",
        unsafe_allow_html=True,
    )
with c2:
    st.markdown(
        """
<div style="background:#FFFFFF;border:1px solid #E6ECEA;border-radius:12px;padding:14px;min-height:150px;">
  <div style="color:#1CC29F;font-weight:700;font-size:13px;margin-bottom:6px;">✅ NUMERATOR</div>
  <div style="color:#1F2D2A;font-size:14px;">Expenses where <b>every participant's share</b> is paid/marked paid within <b>7 days</b> of being added (in-app or recorded as paid outside it).</div>
</div>
""",
        unsafe_allow_html=True,
    )
with c3:
    st.markdown(
        """
<div style="background:#FFFFFF;border:1px solid #E6ECEA;border-radius:12px;padding:14px;min-height:150px;">
  <div style="color:#1CC29F;font-weight:700;font-size:13px;margin-bottom:6px;">💡 WHY THIS METRIC</div>
  <div style="color:#1F2D2A;font-size:14px;">Captures real closure, not just expense creation. A split succeeds only when money is actually settled and no pending dues remain.</div>
</div>
""",
        unsafe_allow_html=True,
    )

st.markdown(
    """
<div style="background:#F8FAF9;border:1px solid #E6ECEA;border-radius:12px;padding:14px 16px;margin-top:4px;">
  <div style="font-weight:700;color:#163B33;margin-bottom:6px;">📖 How to read it</div>
  <div style="color:#334542;font-size:14px;">If the numerator is low, the issue can come from capture errors, confusion, trust gaps, delayed decisions, payment friction outside the app, or missing settlement confirmation.</div>
</div>
""",
    unsafe_allow_html=True,
)
st.markdown(
    """
<div style="background:#FFF9F2;border:1px solid #F2E2CC;border-radius:12px;padding:14px 16px;margin-top:10px;">
  <div style="font-weight:700;color:#7A4A12;margin-bottom:6px;">🛡️ Guardrails (aligned to constraints)</div>
  <div style="color:#5C452F;font-size:14px;">No reminders/nudges to people who owe money, no rewards/gamification, no payment/UPI flow changes, and no messaging others on the user's behalf.</div>
</div>
""",
    unsafe_allow_html=True,
)

st.markdown("""<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
<div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">📈 Business outcomes and Product outcomes</div>
<div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">How product improvements connect to the business result for Splitwise.</div>
</div>""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
st.markdown("""
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;">
  <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px 16px;">
    <div style="color:#127A63;font-size:11px;font-weight:800;letter-spacing:0.04em;text-transform:uppercase;margin-bottom:8px;">💼 Business outcomes</div>
    <ul style="margin:0;padding-left:18px;color:#35524B;font-size:13px;line-height:1.8;">
      <li><b>Improve 7-day settlement closure (north-star):</b> increase % of shared expenses fully settled/recorded within 7 days of being added.</li>
      <li><b>Increase trust in balances:</b> reduce confusion and "open clutter" from unclear splits or unpaid/unrecorded balances.</li>
      <li><b>Improve repeat usage/retention:</b> more users return to Splitwise for trips/flatmates/office groups when closure feels easy and reliable.</li>
      <li><b>Improve balance-state data quality:</b> reduce "paid outside but not recorded" mismatches so balances reflect reality.</li>
    </ul>
  </div>
  <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px 16px;">
    <div style="color:#127A63;font-size:11px;font-weight:800;letter-spacing:0.04em;text-transform:uppercase;margin-bottom:8px;">🧩 Product outcomes</div>
    <ul style="margin:0;padding-left:18px;color:#35524B;font-size:13px;line-height:1.8;">
      <li><b>Faster understanding of amount owed:</b> users quickly see what they owe and why.</li>
      <li><b>Higher confidence/trust before action:</b> users feel the amount is fair/correct (or can flag what looks wrong).</li>
      <li><b>Faster user-side decision to act:</b> users choose a clear next step (settle now / mark as settled / need to verify).</li>
      <li><b>Higher settlement/recording completion:</b> users close their own loop, including payments made outside the app.</li>
      <li><b>Lower confusion/support friction:</b> fewer ambiguous states and fewer manual workarounds (WhatsApp/math/memory).</li>
    </ul>
  </div>
</div>
<div style="margin-top:10px;background:#FFFFFF;border:1px solid #D7EFE7;border-radius:10px;padding:10px 12px;color:#5F7C76;font-size:12px;line-height:1.6;">
  <b style="color:#127A63;">Outcome linkage:</b> Product outcomes (clarity + trust + decision + recording) -> more expenses closed within 7 days -> better business outcomes (trust, retention, data quality).
</div>
""", unsafe_allow_html=True)

# Funnel
st.markdown("""<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
<div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">Metric funnel (illustrative)</div>
<div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">Illustrative decomposition showing where 7-day settlement can leak. Replace with real product data when available.</div>
</div>""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

funnel = pd.DataFrame({
    "stage": [
        "Expenses added (denominator)",
        "Captured accurately",
        "Balance seen/understood",
        "Balance trusted/agreed",
        "Ower decides to settle now",
        "Settlement happens (in/out app)",
        "Recorded/confirmed within 7 days (numerator)",
    ],
    "illustrative_%": [100, 92, 80, 68, 52, 45, 38],
})
funnel["drop_off_pp"] = funnel["illustrative_%"].shift(1).fillna(funnel["illustrative_%"]) - funnel["illustrative_%"]
funnel["conversion_from_prev_%"] = (funnel["illustrative_%"] / funnel["illustrative_%"].shift(1).fillna(funnel["illustrative_%"]) * 100).round(1)

funnel_colors = ["#0F8F73", "#1CC29F", "#43D0B2", "#74DCC7", "#A6E8D9", "#CDEFE7", "#EAF8F4"]
fig = go.Figure(
    go.Funnel(
        y=funnel["stage"],
        x=funnel["illustrative_%"],
        textposition="inside",
        textinfo="value+percent initial",
        marker={"color": funnel_colors, "line": {"width": 1, "color": "#FFFFFF"}},
        connector={"line": {"color": "#D7EDEA", "width": 1}},
        hovertemplate="<b>%{y}</b><br>Illustrative: %{x}% of expenses added<extra></extra>",
    )
)
fig.update_layout(
    title={"text": "Where shared expenses drop off before 7-day settlement", "x": 0.0, "font": {"size": 18, "color": "#127A63"}},
    margin=dict(l=10, r=10, t=50, b=10),
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color="#24413B"),
    height=420,
    dragmode="zoom",
    modebar=dict(color="#127A63", activecolor="#1CC29F", bgcolor="rgba(255,255,255,0.96)"),
)
funnel_config = {**chart_config, "toImageButtonOptions": {**chart_config["toImageButtonOptions"], "filename": "metric_funnel"}}
st.plotly_chart(fig, use_container_width=True, config=funnel_config)

drop_df = funnel.copy()
drop_rows = []
for _, r in drop_df.iterrows():
    drop_rows.append({
        "Stage": r["stage"],
        "Remaining (illustrative)": f"{r['illustrative_%']:.0f}%",
        "Drop-off vs previous": f"{r['drop_off_pp']:.0f} pp",
        "Conversion from previous": f"{r['conversion_from_prev_%']:.1f}%",
        "_drop": float(r["drop_off_pp"]),
    })
max_drop = max((r["_drop"] for r in drop_rows), default=0)

table_rows = []
for r in drop_rows:
    is_biggest = r["_drop"] == max_drop and max_drop > 0
    drop_style = "color:#B42318;font-weight:700;" if is_biggest else "color:#5C6F6A;"
    badge = " <span style='background:#FDECEC;color:#B42318;border-radius:999px;padding:2px 8px;font-size:11px;font-weight:700;margin-left:6px;'>Largest drop</span>" if is_biggest else ""
    table_rows.append(
        "<tr>"
        f"<td style='padding:10px 12px;border-bottom:1px solid #E8F1EE;color:#1F2D2A;font-size:13px;'>{r['Stage']}{badge}</td>"
        f"<td style='padding:10px 12px;border-bottom:1px solid #E8F1EE;color:#127A63;font-weight:700;font-size:13px;'>{r['Remaining (illustrative)']}</td>"
        f"<td style='padding:10px 12px;border-bottom:1px solid #E8F1EE;{drop_style}font-size:13px;'>{r['Drop-off vs previous']}</td>"
        f"<td style='padding:10px 12px;border-bottom:1px solid #E8F1EE;color:#35524B;font-size:13px;'>{r['Conversion from previous']}</td>"
        "</tr>"
    )

st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)
st.markdown(
    """
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;overflow:hidden;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
  <div style="padding:14px 16px;background:linear-gradient(180deg,#F6FCFA 0%,#FFFFFF 100%);border-bottom:1px solid #D7EFE7;">
    <div style="color:#127A63;font-size:14px;font-weight:800;">Funnel drop-off table (illustrative)</div>
    <div style="color:#5F7C76;font-size:12px;margin-top:4px;line-height:1.6;">Stage-by-stage view of where expenses fall out before 7-day settlement. The largest drop is highlighted.</div>
  </div>
  <div style="overflow-x:auto;">
  <table style="width:100%;border-collapse:collapse;min-width:720px;">
    <thead>
      <tr style="background:#FBFEFD;">
        <th style="text-align:left;padding:11px 14px;border-bottom:1px solid #D7EFE7;color:#5F7C76;font-size:12px;font-weight:700;">Stage</th>
        <th style="text-align:left;padding:11px 14px;border-bottom:1px solid #D7EFE7;color:#5F7C76;font-size:12px;font-weight:700;">Remaining</th>
        <th style="text-align:left;padding:11px 14px;border-bottom:1px solid #D7EFE7;color:#5F7C76;font-size:12px;font-weight:700;">Drop-off vs previous</th>
        <th style="text-align:left;padding:11px 14px;border-bottom:1px solid #D7EFE7;color:#5F7C76;font-size:12px;font-weight:700;">Conversion from previous</th>
      </tr>
    </thead>
    <tbody>
      """ + "".join(table_rows) + """
    </tbody>
  </table>
  </div>
</div>
""",
    unsafe_allow_html=True,
)

drop_csv_df = pd.DataFrame([{k: v for k, v in r.items() if not k.startswith("_")} for r in drop_rows])
drop_csv_b64 = base64.b64encode(drop_csv_df.to_csv(index=False).encode("utf-8")).decode()
st.markdown(f"""
<div style="display:flex;gap:10px;flex-wrap:wrap;margin:10px 0 6px 0;">
  <a download="funnel_dropoff_illustrative.csv" href="data:text/csv;base64,{drop_csv_b64}" style="text-decoration:none;">
    <div style="display:inline-flex;align-items:center;gap:10px;background:#FFFFFF;color:#127A63;border:1px solid #BFE3D5;border-radius:10px;padding:10px 14px;font-size:13px;font-weight:700;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
      <span style="display:inline-flex;align-items:center;justify-content:center;width:20px;height:20px;border-radius:6px;background:#EAF9F3;color:#127A63;font-size:12px;">&#8681;</span>
      <span>Download Funnel drop-off CSV</span>
      <span style="color:#5F7C76;font-size:11px;font-weight:600;">(.csv)</span>
    </div>
  </a>
</div>
""", unsafe_allow_html=True)

steps = pd.DataFrame([
    {"step": "1. Expense captured accurately (right people, amounts, split)", "product_influenceable": "High", "depends_on_group_behavior": "Medium", "measurable_proxy": "% expenses edited after creation; split-change rate; missing-participant corrections; user-reported 'split was wrong'", "differs_by_group_size_amount": "Trips/large groups/high amounts more error-sensitive; flatmates often use recurring templates"},
    {"step": "2. Participants see/understand what they owe", "product_influenceable": "High", "depends_on_group_behavior": "Medium", "measurable_proxy": "Time to first view (if observable); % participants who opened expense; user-reported 'I understood what I owe'", "differs_by_group_size_amount": "Large groups and couples/netting cases create confusion; small colleague amounts get ignored"},
    {"step": "3. Payer/ower agrees balance is correct (trust)", "product_influenceable": "Medium", "depends_on_group_behavior": "High", "measurable_proxy": "Disputes/comments/edits before settlement; user-reported trust score; delay between view and pay", "differs_by_group_size_amount": "Unequal splits/receipts missing in trips; shared bills in flatmates"},
    {"step": "4. Ower decides to settle now vs later", "product_influenceable": "Medium", "depends_on_group_behavior": "High", "measurable_proxy": "Time from view to user-initiated settle/record action; self-reported reason for delay", "differs_by_group_size_amount": "Small amounts deferred; post-trip dropoff; social awkwardness in friend groups"},
    {"step": "5. Settlement happens (in-app or outside)", "product_influenceable": "Low-Med", "depends_on_group_behavior": "High", "measurable_proxy": "% settled in-app vs marked paid outside; time to settlement; user-reported payment mode", "differs_by_group_size_amount": "UPI/cash habits vary; app cannot change payment rails (constraint)"},
    {"step": "6. Settlement is recorded/confirmed in app", "product_influenceable": "High", "depends_on_group_behavior": "Medium", "measurable_proxy": "Gap between self-reported payment and recorded status; stale-open balances; reopen rate", "differs_by_group_size_amount": "Outside-UPI/cash settlements often unrecorded; recurring flatmate bills"},
])

st.markdown("""<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
<div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">Decomposition table</div>
<div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">Step-by-step view of where the metric can break, how much product can influence it, and what to measure.</div>
</div>""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

def _pill(val):
    colors = {
        "High": ("#EAF9F3", "#127A63", "#BFE3D5"),
        "Medium": ("#FFF8E8", "#9A6700", "#F2DEA8"),
        "Low-Med": ("#FFF3EC", "#B54708", "#F7D7C5"),
        "Low": ("#FDECEC", "#B42318", "#F3CACA"),
    }
    bg, fg, bd = colors.get(val, ("#F6F8F7", "#5F7C76", "#DCE8E4"))
    return f"<span style='display:inline-block;background:{bg};color:{fg};border:1px solid {bd};padding:3px 10px;border-radius:999px;font-size:12px;font-weight:700;white-space:nowrap;'>{val}</span>"

step_rows = []
for _, row in steps.iterrows():
    step_rows.append(
        "<tr>"
        f"<td style='padding:12px 14px;border-bottom:1px solid #E8F1EE;color:#1F2D2A;font-size:13px;font-weight:600;min-width:220px;'>{row['step']}</td>"
        f"<td style='padding:12px 14px;border-bottom:1px solid #E8F1EE;'>{_pill(row['product_influenceable'])}</td>"
        f"<td style='padding:12px 14px;border-bottom:1px solid #E8F1EE;'>{_pill(row['depends_on_group_behavior'])}</td>"
        f"<td style='padding:12px 14px;border-bottom:1px solid #E8F1EE;color:#35524B;font-size:13px;line-height:1.6;min-width:260px;'>{row['measurable_proxy']}</td>"
        f"<td style='padding:12px 14px;border-bottom:1px solid #E8F1EE;color:#5C6F6A;font-size:13px;line-height:1.6;min-width:240px;'>{row['differs_by_group_size_amount']}</td>"
        "</tr>"
    )

st.markdown(
    """
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;overflow:hidden;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
  <div style="overflow-x:auto;">
  <table style="width:100%;border-collapse:collapse;min-width:980px;">
    <thead>
      <tr style="background:#F6FCFA;">
        <th style="text-align:left;padding:11px 14px;border-bottom:1px solid #D7EFE7;color:#5F7C76;font-size:12px;font-weight:700;">Step</th>
        <th style="text-align:left;padding:11px 14px;border-bottom:1px solid #D7EFE7;color:#5F7C76;font-size:12px;font-weight:700;">Product influence</th>
        <th style="text-align:left;padding:11px 14px;border-bottom:1px solid #D7EFE7;color:#5F7C76;font-size:12px;font-weight:700;">Depends on group behavior</th>
        <th style="text-align:left;padding:11px 14px;border-bottom:1px solid #D7EFE7;color:#5F7C76;font-size:12px;font-weight:700;">Measurable proxy</th>
        <th style="text-align:left;padding:11px 14px;border-bottom:1px solid #D7EFE7;color:#5F7C76;font-size:12px;font-weight:700;">Differs by group size / amount</th>
      </tr>
    </thead>
    <tbody>
      """ + "".join(step_rows) + """
    </tbody>
  </table>
  </div>
</div>
""",
    unsafe_allow_html=True,
)

decomp_csv_b64 = base64.b64encode(steps.to_csv(index=False).encode("utf-8")).decode()
st.markdown(f"""
<div style="display:flex;gap:10px;flex-wrap:wrap;margin:10px 0 6px 0;">
  <a download="decomposition_table.csv" href="data:text/csv;base64,{decomp_csv_b64}" style="text-decoration:none;">
    <div style="display:inline-flex;align-items:center;gap:10px;background:#FFFFFF;color:#127A63;border:1px solid #BFE3D5;border-radius:10px;padding:10px 14px;font-size:13px;font-weight:700;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
      <span style="display:inline-flex;align-items:center;justify-content:center;width:20px;height:20px;border-radius:6px;background:#EAF9F3;color:#127A63;font-size:12px;">&#8681;</span>
      <span>Download Decomposition CSV</span>
      <span style="color:#5F7C76;font-size:11px;font-weight:600;">(.csv)</span>
    </div>
  </a>
</div>
""", unsafe_allow_html=True)

plot_df = steps.copy()
score_map = {"High": 3, "Medium": 2, "Low-Med": 1.5, "Low": 1}
plot_df["influence_score"] = plot_df["product_influenceable"].map(score_map)
plot_df["step_short"] = [
    "1. Capture accurately",
    "2. Understand balance",
    "3. Trust/agreement",
    "4. Decide to settle",
    "5. Settlement happens",
    "6. Record/confirm",
]
plot_df["depends_on_group_behavior"] = pd.Categorical(
    plot_df["depends_on_group_behavior"], categories=["Low", "Medium", "High"], ordered=True
)

st.markdown("""<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
<div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">Product influence by step</div>
<div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">Higher bars = more product-influenceable steps (illustrative scoring). Hover a bar for step details.</div>
</div>""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

fig2 = px.bar(
    plot_df,
    x="step_short",
    y="influence_score",
    text="product_influenceable",
    custom_data=["step", "product_influenceable", "depends_on_group_behavior"],
    color_discrete_sequence=["#1CC29F"],
)
fig2.update_traces(
    textposition="outside",
    cliponaxis=False,
    marker_color=["#0F8F73", "#1CC29F", "#43D0B2", "#74DCC7", "#A6E8D9", "#9ADFCC"],
    marker_line_color="#17B08F",
    marker_line_width=1,
    hovertemplate="<b>%{customdata[0]}</b><br>Product influence: %{customdata[1]}<br>Depends on group behavior: %{customdata[2]}<extra></extra>",
)
fig2.update_layout(
    title={"text": "Where product can influence 7-day settlement most", "x": 0.0, "font": {"size": 18, "color": "#127A63"}},
    margin=dict(l=10, r=10, t=50, b=10),
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color="#24413B"),
    height=430,
    xaxis_title="",
    yaxis_title="Product influence (illustrative score)",
    yaxis=dict(range=[0, 3.6], tickvals=[1, 1.5, 2, 3], ticktext=["Low", "Low-Med", "Medium", "High"], gridcolor="#E8F3EF"),
    xaxis=dict(tickfont=dict(color="#5F7C76")),
    showlegend=False,
    dragmode="zoom",
    modebar=dict(color="#127A63", activecolor="#1CC29F", bgcolor="rgba(255,255,255,0.96)"),
)
influence_config = {**chart_config, "toImageButtonOptions": {**chart_config["toImageButtonOptions"], "filename": "product_influence_by_step"}}
st.plotly_chart(fig2, use_container_width=True, config=influence_config)

st.markdown("""<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
<div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">How to use this decomposition</div>
<div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">Use the funnel and table to pick the highest-leverage, measurable problem to solve first.</div>
</div>""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

how_items = [
    ("1", "Start with the biggest drop-off", "Find the largest funnel gap first, then validate it with discovery evidence before building."),
    ("2", "Prefer high product-influence steps", "Focus where the product can help without nagging others or changing payment rails."),
    ("3", "Separate user vs system problems", "Confusion/trust is a user-understanding problem; unrecorded cash/UPI is a tracking problem."),
    ("4", "Use proxies when data is missing", "Edits, reopen rate, time-to-first-view, and self-reported confusion are acceptable early signals."),
]
how_cards = []
for num, title, desc in how_items:
    how_cards.append(
        "<div style='background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px;'>"
        f"<div style='display:flex;align-items:center;gap:10px;margin-bottom:8px;'>"
        f"<span style='display:inline-flex;align-items:center;justify-content:center;width:24px;height:24px;border-radius:999px;background:#EAF9F3;color:#127A63;font-size:12px;font-weight:800;border:1px solid #BFE3D5;'>{num}</span>"
        f"<div style='color:#163B33;font-size:14px;font-weight:700;line-height:1.4;'>{title}</div>"
        "</div>"
        f"<div style='color:#5C6F6A;font-size:13px;line-height:1.6;'>{desc}</div>"
        "</div>"
    )
st.markdown(
    "<div style='display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;'>" + "".join(how_cards) + "</div>",
    unsafe_allow_html=True,
)

meas = pd.DataFrame([
    {"step":"Capture accuracy","primary_metric":"% expenses edited within 24h","supporting_signal":"split-change rate; wrong-person/amount corrections","decision_use":"If high, improve add-expense clarity/templates"},
    {"step":"Understand balance","primary_metric":"% participants with viewed-expense before 7 days (proxy)","supporting_signal":"time to first view; 'what do I owe?' confusion mentions","decision_use":"If low, improve balance clarity and next-step visibility"},
    {"step":"Trust/agreement","primary_metric":"% expenses with dispute/edit after view","supporting_signal":"delay between view and settlement; trust feedback","decision_use":"If high, add user-side explanation/trust check"},
    {"step":"Decide to settle","primary_metric":"median time from view to settle/mark-paid action","supporting_signal":"self-reported reason for delay","decision_use":"If long, show clear next action for current user"},
    {"step":"Settlement recorded","primary_metric":"% settlements recorded within 24h of payment","supporting_signal":"stale-open balances; reopen rate","decision_use":"If low, simplify 'mark as paid/recorded' flow"},
])

st.markdown("""<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
<div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">Measurement plan (practical)</div>
<div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">What to measure at each step, which signal supports it, and how to use it for decisions.</div>
</div>""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

meas_rows = []
for _, row in meas.iterrows():
    meas_rows.append(
        "<tr>"
        f"<td style='padding:12px 14px;border-bottom:1px solid #E8F1EE;color:#1F2D2A;font-size:13px;font-weight:700;min-width:160px;'>{row['step']}</td>"
        f"<td style='padding:12px 14px;border-bottom:1px solid #E8F1EE;color:#127A63;font-size:13px;font-weight:600;min-width:220px;'>{row['primary_metric']}</td>"
        f"<td style='padding:12px 14px;border-bottom:1px solid #E8F1EE;color:#5C6F6A;font-size:13px;line-height:1.6;min-width:240px;'>{row['supporting_signal']}</td>"
        f"<td style='padding:12px 14px;border-bottom:1px solid #E8F1EE;color:#35524B;font-size:13px;line-height:1.6;min-width:240px;'><span style='display:inline-block;background:#F6FCFA;border:1px solid #DCEFEB;border-radius:8px;padding:6px 10px;'>{row['decision_use']}</span></td>"
        "</tr>"
    )

st.markdown(
    """<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;overflow:hidden;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
  <div style="overflow-x:auto;">
  <table style="width:100%;border-collapse:collapse;min-width:980px;">
    <thead>
      <tr style="background:#F6FCFA;">
        <th style="text-align:left;padding:11px 14px;border-bottom:1px solid #D7EFE7;color:#5F7C76;font-size:12px;font-weight:700;">Step</th>
        <th style="text-align:left;padding:11px 14px;border-bottom:1px solid #D7EFE7;color:#5F7C76;font-size:12px;font-weight:700;">Primary metric</th>
        <th style="text-align:left;padding:11px 14px;border-bottom:1px solid #D7EFE7;color:#5F7C76;font-size:12px;font-weight:700;">Supporting signal</th>
        <th style="text-align:left;padding:11px 14px;border-bottom:1px solid #D7EFE7;color:#5F7C76;font-size:12px;font-weight:700;">Decision use</th>
      </tr>
    </thead>
    <tbody>
      """ + "".join(meas_rows) + """
    </tbody>
  </table>
  </div>
</div>""",
    unsafe_allow_html=True,
)

st.markdown(
    """
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:16px 18px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="display:flex;align-items:center;gap:10px;margin-bottom:8px;">
    <span style="display:inline-flex;align-items:center;justify-content:center;width:28px;height:28px;border-radius:8px;background:#EAF9F3;color:#127A63;font-size:14px;font-weight:800;border:1px solid #BFE3D5;">&#9678;</span>
    <div style="color:#127A63;font-size:14px;font-weight:800;">Focus decision rule</div>
  </div>
  <div style="color:#24413B;font-size:14px;line-height:1.7;">
    Choose the step with <b>strong evidence</b> + <b>high product influence</b> + <b>measurable proxy</b>, while respecting constraints
    <span style="color:#5F7C76;">(no nudges to owers, no incentives, no payment-flow changes)</span>.
  </div>
</div>
""",
    unsafe_allow_html=True,
)

st.markdown("""<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
<div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">Example calculation</div>
<div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">A simple worked example showing how to read the north-star metric.</div>
</div>""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

st.markdown(
    """
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
  <div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;">
    <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px;">
      <div style="color:#5F7C76;font-size:12px;font-weight:700;margin-bottom:6px;">Expenses added in a week</div>
      <div style="color:#163B33;font-size:28px;font-weight:800;line-height:1;">1,000</div>
      <div style="color:#5F7C76;font-size:12px;margin-top:6px;">Denominator</div>
    </div>
    <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px;">
      <div style="color:#5F7C76;font-size:12px;font-weight:700;margin-bottom:6px;">Fully settled within 7 days</div>
      <div style="color:#163B33;font-size:28px;font-weight:800;line-height:1;">380</div>
      <div style="color:#5F7C76;font-size:12px;margin-top:6px;">Numerator</div>
    </div>
    <div style="background:#EAF9F3;border:1px solid #BFE3D5;border-radius:12px;padding:14px;">
      <div style="color:#127A63;font-size:12px;font-weight:700;margin-bottom:6px;">North-star metric</div>
      <div style="color:#127A63;font-size:28px;font-weight:800;line-height:1;">38%</div>
      <div style="color:#4F7A70;font-size:12px;margin-top:6px;">380 / 1,000 settled in 7 days</div>
    </div>
  </div>
  <div style="margin-top:14px;background:#FBFEFD;border:1px solid #E8F1EE;border-radius:10px;padding:12px 14px;color:#35524B;font-size:13px;line-height:1.7;">
    If 380/1,000 settle within 7 days, the next question is: <b>where did the other 620 drop off?</b><br/>
    Use the funnel to localize the loss (capture, understanding, trust, decision, settlement, recording).
  </div>
</div>
""",
    unsafe_allow_html=True,
)

seg = pd.DataFrame([
    {"segment":"Roommates / recurring bills","common_pattern":"Repeat expenses, but settlement/recording drifts","what_to_watch":"stale balances, repeated edits, mark-paid delays"},
    {"segment":"Trips / large groups","common_pattern":"Complex splits and higher amounts increase confusion","what_to_watch":"edit rate, disputes, time from view to settle"},
    {"segment":"Friends / one-off outings","common_pattern":"Small amounts get deferred; social hesitation","what_to_watch":"small-balance aging, delay after view"},
    {"segment":"Couples / informal tracking","common_pattern":"Partial netting and informal settlement","what_to_watch":"unrecorded settlements, trust/clarity issues"},
])

st.markdown("""<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
<div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">Segment lens (how the metric can differ)</div>
<div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">The same north-star metric can break for different reasons across group contexts.</div>
</div>""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

seg_cards = []
for _, row in seg.iterrows():
    seg_cards.append(
        "<div style='background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px;'>"
        f"<div style='color:#163B33;font-size:14px;font-weight:800;margin-bottom:8px;'>{row['segment']}</div>"
        f"<div style='color:#5C6F6A;font-size:12px;font-weight:700;margin-bottom:4px;'>Common pattern</div>"
        f"<div style='color:#35524B;font-size:13px;line-height:1.6;margin-bottom:10px;'>{row['common_pattern']}</div>"
        f"<div style='color:#5C6F6A;font-size:12px;font-weight:700;margin-bottom:4px;'>What to watch</div>"
        f"<div style='display:inline-block;background:#EAF9F3;border:1px solid #BFE3D5;color:#127A63;border-radius:8px;padding:6px 10px;font-size:12px;line-height:1.5;'>{row['what_to_watch']}</div>"
        "</div>"
    )
st.markdown(
    "<div style='display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;'>" + "".join(seg_cards) + "</div>",
    unsafe_allow_html=True,
)

st.markdown("""<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
<div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">Hypotheses to validate (from decomposition)</div>
<div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">Assumptions to test with discovery evidence and user research before committing to a solution.</div>
</div>""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

hypotheses = [
    "Users delay settlement when they are unsure the split is fair/correct (trust/clarity gap).",
    "Users settle outside the app but don't record it quickly, making balances look unresolved.",
    "Small amounts and post-trip fatigue reduce \"settle now\" decisions even when users understand the balance.",
    "Large-group expenses fail more at capture/understanding steps than 1:1 expenses.",
]
hyp_cards = []
for i, h in enumerate(hypotheses, start=1):
    hyp_cards.append(
        "<div style='background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px;display:flex;gap:12px;align-items:flex-start;'>"
        f"<span style='display:inline-flex;align-items:center;justify-content:center;min-width:24px;height:24px;border-radius:999px;background:#EAF9F3;color:#127A63;font-size:12px;font-weight:800;border:1px solid #BFE3D5;'>{i}</span>"
        f"<div style='color:#35524B;font-size:13px;line-height:1.7;'>{h}</div>"
        "</div>"
    )
st.markdown(
    "<div style='display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;'>" + "".join(hyp_cards) + "</div>",
    unsafe_allow_html=True,
)

ind = pd.DataFrame([
    {"type":"Lagging (north-star)","metric":"% shared expenses fully settled within 7 days","why_it_matters":"Confirms actual closure/outcome"},
    {"type":"Leading","metric":"% expenses with no edit after 24h","why_it_matters":"Signals capture accuracy"},
    {"type":"Leading","metric":"Median time to first balance view","why_it_matters":"Signals awareness/understanding speed"},
    {"type":"Leading","metric":"% viewed expenses with settle/mark-paid action within 24h","why_it_matters":"Signals decision-to-act momentum"},
    {"type":"Leading","metric":"% outside-app settlements recorded same day","why_it_matters":"Signals tracking closure quality"},
])

st.markdown("""<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
<div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">Leading vs lagging indicators</div>
<div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">Lagging confirms the outcome; leading indicators show where to act earlier.</div>
</div>""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

ind_rows = []
for _, row in ind.iterrows():
    is_lag = str(row["type"]).lower().startswith("lag")
    badge_bg = "#EAF9F3" if is_lag else "#F3F8FF"
    badge_fg = "#127A63" if is_lag else "#3A6EA5"
    badge_bd = "#BFE3D5" if is_lag else "#D6E5F7"
    ind_rows.append(
        "<tr>"
        f"<td style='padding:12px 14px;border-bottom:1px solid #E8F1EE;'><span style='display:inline-block;background:{badge_bg};color:{badge_fg};border:1px solid {badge_bd};padding:4px 10px;border-radius:999px;font-size:12px;font-weight:700;white-space:nowrap;'>{row['type']}</span></td>"
        f"<td style='padding:12px 14px;border-bottom:1px solid #E8F1EE;color:#1F2D2A;font-size:13px;font-weight:600;min-width:260px;'>{row['metric']}</td>"
        f"<td style='padding:12px 14px;border-bottom:1px solid #E8F1EE;color:#5C6F6A;font-size:13px;line-height:1.6;'>{row['why_it_matters']}</td>"
        "</tr>"
    )

st.markdown(
    """<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;overflow:hidden;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
  <div style="overflow-x:auto;">
  <table style="width:100%;border-collapse:collapse;min-width:760px;">
    <thead>
      <tr style="background:#F6FCFA;">
        <th style="text-align:left;padding:11px 14px;border-bottom:1px solid #D7EFE7;color:#5F7C76;font-size:12px;font-weight:700;">Type</th>
        <th style="text-align:left;padding:11px 14px;border-bottom:1px solid #D7EFE7;color:#5F7C76;font-size:12px;font-weight:700;">Metric</th>
        <th style="text-align:left;padding:11px 14px;border-bottom:1px solid #D7EFE7;color:#5F7C76;font-size:12px;font-weight:700;">Why it matters</th>
      </tr>
    </thead>
    <tbody>
      """ + "".join(ind_rows) + """
    </tbody>
  </table>
  </div>
</div>""",
    unsafe_allow_html=True,
)

st.markdown("""<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
<div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">Caveats &amp; interpretation notes</div>
<div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">Read the metric and funnel as decision support, not proof of causation.</div>
</div>""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

caveats = [
    ("Correlation is not causation", "A funnel drop-off shows where to investigate, not the final root cause."),
    ("Outside-app payments", "Settlement can happen in UPI/cash; the metric should count when it is paid/recorded, so recording behavior matters."),
    ("Small sample risk", "Early evidence may be directional; validate with more public signals and real product data where available."),
    ("Segment mix matters", "Trips and roommate groups can move the metric differently; avoid one blended conclusion."),
    ("Constraint-safe action", "Improve clarity/trust and user-side next steps; do not add nudges to owers, incentives, or payment-flow changes."),
]
caveat_rows = []
for i, (title, desc) in enumerate(caveats, start=1):
    caveat_rows.append(
        "<div style='display:flex;gap:12px;align-items:flex-start;padding:12px 0;border-bottom:1px solid #EDF4F2;'>"
        f"<span style='display:inline-flex;align-items:center;justify-content:center;min-width:22px;height:22px;border-radius:999px;background:#F0FAF7;color:#127A63;font-size:11px;font-weight:800;border:1px solid #CFEAE2;margin-top:1px;'>{i}</span>"
        f"<div><div style='color:#163B33;font-size:13px;font-weight:700;margin-bottom:3px;'>{title}</div>"
        f"<div style='color:#5C6F6A;font-size:13px;line-height:1.6;'>{desc}</div></div>"
        "</div>"
    )
# remove last border
if caveat_rows:
    caveat_rows[-1] = caveat_rows[-1].replace("border-bottom:1px solid #EDF4F2;", "border-bottom:none;", 1)

st.markdown(
    "<div style='background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:6px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);'>"
    + "".join(caveat_rows) +
    "</div>",
    unsafe_allow_html=True,
)

survey_signal = pd.DataFrame([
    {"signal":"Settled within 2-3 days","value":"4/11","why_it_matters":"Some groups settle quickly"},
    {"signal":"Settled within 4-7 days","value":"1/11","why_it_matters":"Within north-star window but not immediate"},
    {"signal":"Settled within 8-15 days","value":"4/11","why_it_matters":"Falls outside 7-day north-star window"},
    {"signal":"Settled within 24 hours","value":"2/11","why_it_matters":"Fast-settler segment exists"},
    {"signal":"Paid outside app but forgot to update","value":"6/11","why_it_matters":"Supports Step 6 (recording/confirmation) gap"},
    {"signal":"Experienced confusion/disagreement (sometimes/frequently)","value":"5/11","why_it_matters":"Supports Steps 2-3 (understanding/trust)"},
    {"signal":"Balance confidence 3/5 (not fully confident)","value":"3/11","why_it_matters":"Trust/clarity issue for a meaningful minority"},
    {"signal":"Use Splitwise for tracking","value":"6/11","why_it_matters":"Product context is relevant; others use mixed/manual tracking"},
])

st.markdown("""<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
<div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">Survey-backed directional signals (real, n=11)</div>
<div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">Source: anonymized Google Form responses (Dec 2026). Directional only; not a product-event baseline.</div>
</div>""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

signal_rows = []
for _, row in survey_signal.iterrows():
    signal_rows.append(
        "<tr>"
        f"<td style='padding:12px 14px;border-bottom:1px solid #E8F1EE;color:#1F2D2A;font-size:13px;font-weight:600;'>{row['signal']}</td>"
        f"<td style='padding:12px 14px;border-bottom:1px solid #E8F1EE;'><span style='display:inline-block;background:#EAF9F3;color:#127A63;border:1px solid #BFE3D5;padding:4px 10px;border-radius:999px;font-size:12px;font-weight:800;white-space:nowrap;'>{row['value']}</span></td>"
        f"<td style='padding:12px 14px;border-bottom:1px solid #E8F1EE;color:#5C6F6A;font-size:13px;line-height:1.6;'>{row['why_it_matters']}</td>"
        "</tr>"
    )

st.markdown(
    """<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;overflow:hidden;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
  <div style="overflow-x:auto;">
  <table style="width:100%;border-collapse:collapse;min-width:720px;">
    <thead>
      <tr style="background:#F6FCFA;">
        <th style="text-align:left;padding:11px 14px;border-bottom:1px solid #D7EFE7;color:#5F7C76;font-size:12px;font-weight:700;">Signal</th>
        <th style="text-align:left;padding:11px 14px;border-bottom:1px solid #D7EFE7;color:#5F7C76;font-size:12px;font-weight:700;">Value (n=11)</th>
        <th style="text-align:left;padding:11px 14px;border-bottom:1px solid #D7EFE7;color:#5F7C76;font-size:12px;font-weight:700;">Why it matters</th>
      </tr>
    </thead>
    <tbody>
      """ + "".join(signal_rows) + """
    </tbody>
  </table>
  </div>
</div>""",
    unsafe_allow_html=True,
)

st.markdown("""<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
<div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">Metric definition details (rules)</div>
<div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">Clear counting rules so the north-star metric is measured consistently.</div>
</div>""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

rules = [
    ("Eligible expense (denominator)", "Shared expense with >=2 participants, not canceled/test."),
    ("Settled within 7 days (numerator)", "All participant shares are paid/marked paid within 7 days of expense creation."),
    ("Partial settlement", "Does not count as fully settled."),
    ("Outside-app payment (UPI/cash)", 'Counts only when recorded/confirmed in app (since north-star includes "recorded as paid").'),
    ("Canceled/duplicate expense", "Exclude from denominator."),
    ("Edits after creation", "Expense remains in denominator; edit events are tracked as a quality/clarity proxy."),
    ("Refunds/reversals", "Treat as not settled until final net state is resolved and recorded."),
]
rule_rows = []
for title, desc in rules:
    rule_rows.append(
        "<div style='display:flex;gap:12px;align-items:flex-start;padding:12px 0;border-bottom:1px solid #EDF4F2;'>"
        "<span style='display:inline-flex;align-items:center;justify-content:center;min-width:22px;height:22px;border-radius:999px;background:#EAF9F3;color:#127A63;font-size:12px;font-weight:800;border:1px solid #BFE3D5;margin-top:1px;'>&#10003;</span>"
        f"<div><div style='color:#163B33;font-size:13px;font-weight:700;margin-bottom:3px;'>{title}</div>"
        f"<div style='color:#5C6F6A;font-size:13px;line-height:1.6;'>{desc}</div></div>"
        "</div>"
    )
if rule_rows:
    rule_rows[-1] = rule_rows[-1].replace("border-bottom:1px solid #EDF4F2;", "border-bottom:none;", 1)

st.markdown(
    "<div style='background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:6px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);'>"
    + "".join(rule_rows) +
    "</div>",
    unsafe_allow_html=True,
)

events = pd.DataFrame([
    {"event":"expense_created","key_properties":"expense_id, group_id, creator_role, participants_count, split_type, amount_bucket, created_at","funnel_step":"1 / denominator"},
    {"event":"expense_edited","key_properties":"expense_id, field_changed, editor_role, time_since_create","funnel_step":"1"},
    {"event":"expense_viewed","key_properties":"expense_id, viewer_role, time_since_create","funnel_step":"2"},
    {"event":"balance_checked","key_properties":"group_id/user_id, source_screen, time_since_create","funnel_step":"2"},
    {"event":"settle_intent_started","key_properties":"expense_id, user_role, amount_bucket","funnel_step":"4"},
    {"event":"marked_paid_outside_app","key_properties":"expense_id, actor_role, time_since_create","funnel_step":"5-6"},
    {"event":"settlement_recorded","key_properties":"expense_id, method_type(cash/upi/other/unknown), recorded_by, time_since_create","funnel_step":"6 / numerator"},
    {"event":"expense_reopened_or_disputed","key_properties":"expense_id, reason_type, time_since_settlement","funnel_step":"3/6 quality guardrail"},
])

st.markdown("""<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
<div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">Proposed event instrumentation (for product analytics)</div>
<div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">Suggested events and properties to measure the funnel and north-star metric in product analytics.</div>
</div>""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

event_rows = []
for _, row in events.iterrows():
    event_rows.append(
        "<tr>"
        f"<td style='padding:12px 14px;border-bottom:1px solid #E8F1EE;color:#163B33;font-size:13px;font-weight:700;font-family:Consolas,monospace;min-width:220px;'>{row['event']}</td>"
        f"<td style='padding:12px 14px;border-bottom:1px solid #E8F1EE;color:#5C6F6A;font-size:13px;line-height:1.6;min-width:320px;'>{row['key_properties']}</td>"
        f"<td style='padding:12px 14px;border-bottom:1px solid #E8F1EE;'><span style='display:inline-block;background:#EAF9F3;color:#127A63;border:1px solid #BFE3D5;padding:4px 10px;border-radius:999px;font-size:12px;font-weight:700;white-space:nowrap;'>{row['funnel_step']}</span></td>"
        "</tr>"
    )

st.markdown(
    """<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;overflow:hidden;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
  <div style="overflow-x:auto;">
  <table style="width:100%;border-collapse:collapse;min-width:860px;">
    <thead>
      <tr style="background:#F6FCFA;">
        <th style="text-align:left;padding:11px 14px;border-bottom:1px solid #D7EFE7;color:#5F7C76;font-size:12px;font-weight:700;">Event</th>
        <th style="text-align:left;padding:11px 14px;border-bottom:1px solid #D7EFE7;color:#5F7C76;font-size:12px;font-weight:700;">Key properties</th>
        <th style="text-align:left;padding:11px 14px;border-bottom:1px solid #D7EFE7;color:#5F7C76;font-size:12px;font-weight:700;">Funnel step</th>
      </tr>
    </thead>
    <tbody>
      """ + "".join(event_rows) + """
    </tbody>
  </table>
  </div>
</div>""",
    unsafe_allow_html=True,
)

st.markdown("""<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
<div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">Counter-metrics / guardrails</div>
<div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">What must not get worse while improving 7-day settlement.</div>
</div>""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

guardrails = [
    ("Split edit rate (24h)", "Should not increase after clarity changes."),
    ("Dispute/reopen rate", "Should not increase."),
    ("Accidental mark-as-paid rate", "Monitor when making recording easier."),
    ("Support/contact complaints about confusion", "Qualitative guardrail."),
    ("Constraint guardrails", "No nudges/reminders to owers, no incentives/gamification, no payment/UPI flow changes."),
]
guard_rows = []
for title, desc in guardrails:
    guard_rows.append(
        "<div style='background:#FFF9F2;border:1px solid #F2E2CC;border-radius:12px;padding:14px;'>"
        f"<div style='color:#7A4A12;font-size:13px;font-weight:800;margin-bottom:6px;'>{title}</div>"
        f"<div style='color:#5C452F;font-size:13px;line-height:1.6;'>{desc}</div>"
        "</div>"
    )
st.markdown(
    "<div style='display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;'>" + "".join(guard_rows) + "</div>",
    unsafe_allow_html=True,
)

link = pd.DataFrame([
    {"mvp_change":"Settle Smart clarity summary (who owes what/why)","funnel_step":"2-3","leading_indicator":"time to first view-to-action; confusion reports","north_star_link":"faster confident settlement"},
    {"mvp_change":"User-side next-step checklist (no nudges to others)","funnel_step":"4","leading_indicator":"settle/mark-paid action rate after view","north_star_link":"more settlements within 7 days"},
    {"mvp_change":"Easier record/confirm outside-app settlement","funnel_step":"6","leading_indicator":"same-day recording rate","north_star_link":"more completed/recorded settlements"},
])

st.markdown("""<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
<div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">Experiment linkage (MVP &rarr; metric)</div>
<div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">How each MVP change maps to a funnel step, a leading indicator, and the north-star outcome.</div>
</div>""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

link_rows = []
for _, row in link.iterrows():
    link_rows.append(
        "<tr>"
        f"<td style='padding:12px 14px;border-bottom:1px solid #E8F1EE;color:#1F2D2A;font-size:13px;font-weight:600;min-width:220px;'>{row['mvp_change']}</td>"
        f"<td style='padding:12px 14px;border-bottom:1px solid #E8F1EE;'><span style='display:inline-block;background:#EAF9F3;color:#127A63;border:1px solid #BFE3D5;padding:4px 10px;border-radius:999px;font-size:12px;font-weight:700;white-space:nowrap;'>{row['funnel_step']}</span></td>"
        f"<td style='padding:12px 14px;border-bottom:1px solid #E8F1EE;color:#5C6F6A;font-size:13px;line-height:1.6;min-width:220px;'>{row['leading_indicator']}</td>"
        f"<td style='padding:12px 14px;border-bottom:1px solid #E8F1EE;color:#35524B;font-size:13px;line-height:1.6;min-width:180px;'><span style='display:inline-block;background:#F6FCFA;border:1px solid #DCEFEB;border-radius:8px;padding:6px 10px;'>{row['north_star_link']}</span></td>"
        "</tr>"
    )

st.markdown(
    """<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;overflow:hidden;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
  <div style="overflow-x:auto;">
  <table style="width:100%;border-collapse:collapse;min-width:900px;">
    <thead>
      <tr style="background:#F6FCFA;">
        <th style="text-align:left;padding:11px 14px;border-bottom:1px solid #D7EFE7;color:#5F7C76;font-size:12px;font-weight:700;">MVP change</th>
        <th style="text-align:left;padding:11px 14px;border-bottom:1px solid #D7EFE7;color:#5F7C76;font-size:12px;font-weight:700;">Funnel step</th>
        <th style="text-align:left;padding:11px 14px;border-bottom:1px solid #D7EFE7;color:#5F7C76;font-size:12px;font-weight:700;">Leading indicator</th>
        <th style="text-align:left;padding:11px 14px;border-bottom:1px solid #D7EFE7;color:#5F7C76;font-size:12px;font-weight:700;">North-star link</th>
      </tr>
    </thead>
    <tbody>
      """ + "".join(link_rows) + """
    </tbody>
  </table>
  </div>
</div>""",
    unsafe_allow_html=True,
)

st.markdown("""<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
<div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">Data confidence notes</div>
<div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">What is real evidence, what is defined/spec, and what is not claimed yet.</div>
</div>""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

notes = [
    ("Real (survey, n=11)", "Directional user behavior/perception signals (settlement timing, tracking drift, confusion, balance confidence).", "#EAF9F3", "#127A63", "#BFE3D5"),
    ("Defined (spec)", "Metric rules, event instrumentation, and experiment linkage are proposed product-analytics definitions.", "#F3F8FF", "#3A6EA5", "#D6E5F7"),
    ("Not claimed as product baseline", "Survey percentages are not the same as Splitwise product-event north-star baseline.", "#FFF8E8", "#9A6700", "#F2DEA8"),
    ("Next step for real baseline", "Compute 7-day settlement rate from product events using the rules above.", "#F8FCFB", "#35524B", "#DCEFEB"),
]
note_rows = []
for title, desc, bg, fg, bd in notes:
    note_rows.append(
        "<div style='background:" + bg + ";border:1px solid " + bd + ";border-radius:12px;padding:14px;'>"
        f"<div style='color:{fg};font-size:13px;font-weight:800;margin-bottom:6px;'>{title}</div>"
        f"<div style='color:#35524B;font-size:13px;line-height:1.6;'>{desc}</div>"
        "</div>"
    )
st.markdown(
    "<div style='display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;'>" + "".join(note_rows) + "</div>",
    unsafe_allow_html=True,
)

st.markdown(
    """
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
<div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">Pick highest-potential opportunity (from discovery evidence)</div>
<div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">Use discovery evidence to choose where to focus. This feeds the MVP/problem definition.</div>
</div>
""",
    unsafe_allow_html=True,
)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
opp_default = pd.DataFrame([
    {"opportunity": "Pre-settlement clarity & trust check (user-side)", "metric_step": "2-3", "evidence_strength": "High", "confidence": "Medium-High", "product_influence": "High", "notes": "Confusion/trust delays payment; can act without nudging others"},
    {"opportunity": "Record outside-app settlement friction", "metric_step": "6", "evidence_strength": "Medium", "confidence": "Medium", "product_influence": "High", "notes": "UPI/cash paid but not recorded"},
    {"opportunity": "User-side settle-now decision support", "metric_step": "4", "evidence_strength": "Medium", "confidence": "Medium", "product_influence": "Medium", "notes": "Must not nudge others; help current user act"},
])
if "metric_opp_table" not in st.session_state:
    st.session_state["metric_opp_table"] = opp_default.copy()

st.caption("Review opportunities, edit if needed, then select one focus and save it for the next pages.")

def _pill(val):
    colors = {
        "High": ("#EAF9F3", "#127A63", "#BFE3D5"),
        "Medium-High": ("#EAF9F3", "#127A63", "#BFE3D5"),
        "Medium": ("#FFF8E8", "#9A6700", "#F2DEA8"),
        "Low": ("#FDECEC", "#B42318", "#F3CACA"),
    }
    bg, fg, bd = colors.get(str(val), ("#F6F8F7", "#5F7C76", "#DCE8E4"))
    return f"<span style='display:inline-block;background:{bg};color:{fg};border:1px solid {bd};padding:3px 10px;border-radius:999px;font-size:12px;font-weight:700;white-space:nowrap;'>{val}</span>"

opp_view = st.session_state["metric_opp_table"].copy()
opp_rows = []
for _, row in opp_view.iterrows():
    opp_rows.append(
        "<tr>"
        f"<td style='padding:12px 14px;border-bottom:1px solid #E8F1EE;color:#1F2D2A;font-size:13px;font-weight:600;min-width:220px;'>{row.get('opportunity','')}</td>"
        f"<td style='padding:12px 14px;border-bottom:1px solid #E8F1EE;'><span style='display:inline-block;background:#F6FCFA;color:#127A63;border:1px solid #DCEFEB;padding:4px 10px;border-radius:999px;font-size:12px;font-weight:700;'>{row.get('metric_step','')}</span></td>"
        f"<td style='padding:12px 14px;border-bottom:1px solid #E8F1EE;'>{_pill(row.get('evidence_strength',''))}</td>"
        f"<td style='padding:12px 14px;border-bottom:1px solid #E8F1EE;'>{_pill(row.get('confidence',''))}</td>"
        f"<td style='padding:12px 14px;border-bottom:1px solid #E8F1EE;'>{_pill(row.get('product_influence',''))}</td>"
        f"<td style='padding:12px 14px;border-bottom:1px solid #E8F1EE;color:#5C6F6A;font-size:13px;line-height:1.6;min-width:220px;'>{row.get('notes','')}</td>"
        "</tr>"
    )

st.markdown(
    """<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;overflow:hidden;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
  <div style="overflow-x:auto;">
  <table style="width:100%;border-collapse:collapse;min-width:980px;">
    <thead>
      <tr style="background:#F6FCFA;">
        <th style="text-align:left;padding:11px 14px;border-bottom:1px solid #D7EFE7;color:#5F7C76;font-size:12px;font-weight:700;">Opportunity</th>
        <th style="text-align:left;padding:11px 14px;border-bottom:1px solid #D7EFE7;color:#5F7C76;font-size:12px;font-weight:700;">Metric step</th>
        <th style="text-align:left;padding:11px 14px;border-bottom:1px solid #D7EFE7;color:#5F7C76;font-size:12px;font-weight:700;">Evidence strength</th>
        <th style="text-align:left;padding:11px 14px;border-bottom:1px solid #D7EFE7;color:#5F7C76;font-size:12px;font-weight:700;">Confidence</th>
        <th style="text-align:left;padding:11px 14px;border-bottom:1px solid #D7EFE7;color:#5F7C76;font-size:12px;font-weight:700;">Product influence</th>
        <th style="text-align:left;padding:11px 14px;border-bottom:1px solid #D7EFE7;color:#5F7C76;font-size:12px;font-weight:700;">Notes</th>
      </tr>
    </thead>
    <tbody>
      """ + "".join(opp_rows) + """
    </tbody>
  </table>
  </div>
</div>""",
    unsafe_allow_html=True,
)

current_opp = st.session_state["metric_opp_table"]
options = current_opp["opportunity"].dropna().astype(str).tolist() if "opportunity" in current_opp.columns and not current_opp.empty else ["Pre-settlement clarity & trust check (user-side)"]

st.markdown("""<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:12px 16px 2px 16px;margin:4px 0 0 0;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
<div style="color:#127A63;font-size:13px;font-weight:800;margin-bottom:2px;">Select a focus</div>
<div style="color:#5F7C76;font-size:12px;line-height:1.6;">Choose the one opportunity to carry into problem definition and MVP.</div>
</div>""", unsafe_allow_html=True)
st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)
st.markdown("""<style>
.st-key-selected_focus_select [data-baseweb="select"] > div,
.st-key-selected_focus_select [role="group"],
.st-key-selected_focus_select .react-aria-ComboBox > div {
    border:1px solid #1CC29F !important;
    background:#FFFFFF !important;
    box-shadow:none !important;
    border-radius:10px !important;
}
.st-key-selected_focus_select [data-baseweb="select"] *,
.st-key-selected_focus_select [data-baseweb="select"] span,
.st-key-selected_focus_select [data-baseweb="select"] input,
.st-key-selected_focus_select [data-baseweb="select"] [class*="singleValue"],
.st-key-selected_focus_select [data-baseweb="select"] [class*="placeholder"],
.st-key-selected_focus_select input,
.st-key-selected_focus_select div {
    color:#1CC29F !important;
    -webkit-text-fill-color:#1CC29F !important;
}
.st-key-selected_focus_select svg {
    fill:#1CC29F !important;
    color:#1CC29F !important;
}
.st-key-selected_focus_select [role="group"]:focus-within {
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
div[data-baseweb="popover"] [role="option"],
div[data-baseweb="popover"] [role="option"] *,
[role="listbox"] [role="option"],
[role="listbox"] [role="option"] *,
div[data-baseweb="popover"] li,
div[data-baseweb="popover"] li * {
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
div[data-baseweb="popover"] svg {
    fill:#1CC29F !important;
    color:#1CC29F !important;
}
</style>""", unsafe_allow_html=True)

choice = st.selectbox("Select a focus", options, label_visibility="collapsed", key="selected_focus_select")
st.markdown(
    f"""<div style="margin:6px 0 10px 0;display:inline-block;background:#EAF9F3;color:#127A63;border:1px solid #BFE3D5;padding:6px 12px;border-radius:999px;font-size:12px;font-weight:700;">Current selection: {choice}</div>""",
    unsafe_allow_html=True,
)
st.markdown("""<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:12px 16px 2px 16px;margin:4px 0 0 0;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
<div style="color:#127A63;font-size:13px;font-weight:800;margin-bottom:2px;">Rationale (tie to discovery evidence)</div>
<div style="color:#5F7C76;font-size:12px;line-height:1.6;">Explain why this focus has the strongest evidence and product leverage.</div>
</div>""", unsafe_allow_html=True)
st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)
st.markdown("""<style>
.st-key-metric_rationale textarea,
.st-key-metric_rationale [data-baseweb="textarea"] > div,
.st-key-metric_rationale [data-baseweb="base-input"],
div[data-testid="stTextArea"] textarea,
div[data-testid="stTextArea"] [data-baseweb="textarea"] > div,
div[data-testid="stTextArea"] [data-baseweb="base-input"] {
    border-color:#1CC29F !important;
}
.st-key-metric_rationale [data-baseweb="textarea"] > div,
.st-key-metric_rationale [data-baseweb="base-input"],
div[data-testid="stTextArea"] [data-baseweb="textarea"] > div,
div[data-testid="stTextArea"] [data-baseweb="base-input"] {
    border:1px solid #1CC29F !important;
    border-radius:10px !important;
    box-shadow:none !important;
}
.st-key-metric_rationale textarea,
div[data-testid="stTextArea"] textarea,
div[data-testid="stTextAreaRootElement"] textarea {
    color:#1CC29F !important;
    -webkit-text-fill-color:#1CC29F !important;
}
.st-key-metric_rationale [data-baseweb="textarea"] > div:focus-within,
.st-key-metric_rationale [data-baseweb="base-input"]:focus-within,
div[data-testid="stTextArea"] [data-baseweb="textarea"] > div:focus-within,
div[data-testid="stTextArea"] [data-baseweb="base-input"]:focus-within {
    box-shadow:0 0 0 1px #1CC29F !important;
}
div[data-testid="stTextAreaRootElement"] {
    border: 1px solid #1CC29F !important;
    border-radius: 10px !important;
    box-shadow: none !important;
    background: transparent !important;
    background-color: transparent !important;
}
div[data-testid="stTextAreaRootElement"]:focus-within {
    box-shadow: 0 0 0 1px #1CC29F !important;
}
div[data-testid="stTextAreaRootElement"] textarea {
    border: none !important;
    box-shadow: none !important;
    background: transparent !important;
    background-color: transparent !important;
}
</style>""", unsafe_allow_html=True)
rationale = st.text_area("Rationale (tie to discovery evidence)", value="Discovery shows users delay when they doubt splits or don't know their exact next action; product can improve clarity/trust for the current user without reminders, incentives, or payment changes.", label_visibility="collapsed", key="metric_rationale")
st.markdown("""<style>
.st-key-save_metric_focus button,
.st-key-clear_metric_focus button,
.st-key-reset_metric_focus button {
    background: #1CC29F !important;
    color: #FFFFFF !important;
    border: 1px solid #1CC29F !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    padding: 0.6rem 1rem !important;
    box-shadow: 0 1px 2px rgba(16,24,40,0.06) !important;
}
.st-key-save_metric_focus button:hover,
.st-key-clear_metric_focus button:hover,
.st-key-reset_metric_focus button:hover {
    background: #17B08F !important;
    border-color: #17B08F !important;
    color: #FFFFFF !important;
}
.st-key-save_metric_focus button:focus,
.st-key-clear_metric_focus button:focus,
.st-key-reset_metric_focus button:focus {
    box-shadow: 0 0 0 2px rgba(28,194,159,0.2) !important;
}
</style>""", unsafe_allow_html=True)
def _reset_metric_focus_defaults():
    st.session_state["selected_focus_select"] = options[0]
    st.session_state["metric_rationale"] = "Discovery shows users delay when they doubt splits or don't know their exact next action; product can improve clarity/trust for the current user without reminders, incentives, or payment changes."

col_save, col_clear, col_reset, col_note = st.columns([1, 1, 1, 3])
with col_save:
    save_clicked = st.button("Save focus", use_container_width=True, key="save_metric_focus")
with col_clear:
    clear_clicked = st.button("Clear Save focus", use_container_width=True, key="clear_metric_focus")
with col_reset:
    st.button("Reset Save focus", use_container_width=True, key="reset_metric_focus", on_click=_reset_metric_focus_defaults)
with col_note:
    st.caption("Saves the selected focus to session for the next pages.")
if save_clicked:
    from datetime import datetime
    st.session_state["metric_focus"] = {
        "saved_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "step": choice,
        "rationale": rationale,
        "table": current_opp.to_dict(orient="records"),
    }
    st.success("Saved focus to session.")
if clear_clicked:
    st.session_state.pop("metric_focus", None)
    st.rerun()

saved_focus = st.session_state.get("metric_focus")
if saved_focus:
    import html as _html
    _step = _html.escape(str(saved_focus.get("step", "")))
    _rationale = _html.escape(str(saved_focus.get("rationale", "")))
    _saved_at = _html.escape(str(saved_focus.get("saved_at", "Not available")))
    st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
    st.markdown(
        f"""<div style="background:#F8FCFB;border:1px solid #D7EFE7;border-radius:12px;padding:14px 16px;">
  <div style="color:#127A63;font-size:13px;font-weight:800;margin-bottom:8px;">Saved focus (current session)</div>
  <div style="color:#5F7C76;font-size:12px;font-weight:700;margin-bottom:4px;">Saved at</div>
  <div style="color:#35524B;font-size:13px;margin-bottom:10px;">{_saved_at}</div>
  <div style="color:#5F7C76;font-size:12px;font-weight:700;margin-bottom:4px;">Selected focus</div>
  <div style="color:#163B33;font-size:14px;font-weight:600;margin-bottom:10px;">{_step}</div>
  <div style="color:#5F7C76;font-size:12px;font-weight:700;margin-bottom:4px;">Rationale</div>
  <div style="color:#35524B;font-size:13px;line-height:1.6;white-space:pre-wrap;">{_rationale}</div>
</div>""",
        unsafe_allow_html=True,
    )
    saved_focus_json = json.dumps(saved_focus, ensure_ascii=False, indent=2)
    saved_focus_b64 = base64.b64encode(saved_focus_json.encode("utf-8")).decode()
    saved_focus_csv_df = pd.DataFrame([{
        "saved_at": saved_focus.get("saved_at", ""),
        "step": saved_focus.get("step", ""),
        "rationale": saved_focus.get("rationale", ""),
    }])
    saved_focus_csv_b64 = base64.b64encode(saved_focus_csv_df.to_csv(index=False).encode("utf-8")).decode()
    st.markdown(f"""
<div style="display:flex;gap:10px;flex-wrap:wrap;margin:10px 0 6px 0;">
  <a download="saved_focus_current_session.csv" href="data:text/csv;base64,{saved_focus_csv_b64}" style="text-decoration:none;">
    <div style="display:inline-flex;align-items:center;gap:10px;background:#FFFFFF;color:#127A63;border:1px solid #BFE3D5;border-radius:10px;padding:10px 14px;font-size:13px;font-weight:700;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin:2px 0 10px 0;">
      <span style="display:inline-flex;align-items:center;justify-content:center;width:20px;height:20px;border-radius:6px;background:#EAF9F3;color:#127A63;font-size:12px;">&#8681;</span>
      <span>Download Saved focus (current session) CSV</span>
      <span style="color:#5F7C76;font-size:11px;font-weight:600;">(.csv)</span>
    </div>
  </a>
  <a download="saved_focus_current_session.json" href="data:application/json;base64,{saved_focus_b64}" style="text-decoration:none;">
    <div style="display:inline-flex;align-items:center;gap:10px;background:#FFFFFF;color:#127A63;border:1px solid #BFE3D5;border-radius:10px;padding:10px 14px;font-size:13px;font-weight:700;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin:2px 0 10px 0;">
      <span style="display:inline-flex;align-items:center;justify-content:center;width:20px;height:20px;border-radius:6px;background:#EAF9F3;color:#127A63;font-size:12px;">&#8681;</span>
      <span>Download Saved focus (current session)</span>
      <span style="color:#5F7C76;font-size:11px;font-weight:600;">(.json)</span>
    </div>
  </a>
</div>
""", unsafe_allow_html=True)
