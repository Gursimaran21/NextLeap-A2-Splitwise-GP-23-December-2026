import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

st.title("3) Metric Decomposition")
st.caption("Business metric → product outcomes → user behaviors (slide-ready)")

st.markdown("""
## North-star metric
**Shared expenses fully settled within 7 days of being added**

**Why this metric:** It captures real closure, not just expense creation. A split is only successful when money is actually settled and the group no longer carries pending dues.

**Denominator:** shared expenses added (with >= 2 participants).  
**Numerator:** expenses where *every participant's share* is paid/marked paid within 7 days of being added (in-app or recorded as paid outside it).

**How to read it:** If the numerator is low, the issue can come from capture errors, confusion, trust gaps, delayed decisions, payment friction outside the app, or missing settlement confirmation.

**Guardrails (aligned to constraints):** no reminders/nudges to people who owe money, no rewards/gamification, no payment/UPI flow changes, and no messaging others on the user's behalf.
""")

# Funnel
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
fig = go.Figure(go.Funnel(y=funnel["stage"], x=funnel["illustrative_%"], textinfo="value+percent initial"))
fig.update_layout(title="Illustrative decomposition funnel (replace with real data where available)")
st.plotly_chart(fig, use_container_width=True)

steps = pd.DataFrame([
    {"step": "1. Expense captured accurately (right people, amounts, split)", "product_influenceable": "High", "depends_on_group_behavior": "Medium", "measurable_proxy": "% expenses edited after creation; split-change rate; missing-participant corrections; user-reported 'split was wrong'", "differs_by_group_size_amount": "Trips/large groups/high amounts more error-sensitive; flatmates often use recurring templates"},
    {"step": "2. Participants see/understand what they owe", "product_influenceable": "High", "depends_on_group_behavior": "Medium", "measurable_proxy": "Time to first view (if observable); % participants who opened expense; user-reported 'I understood what I owe'", "differs_by_group_size_amount": "Large groups and couples/netting cases create confusion; small colleague amounts get ignored"},
    {"step": "3. Payer/ower agrees balance is correct (trust)", "product_influenceable": "Medium", "depends_on_group_behavior": "High", "measurable_proxy": "Disputes/comments/edits before settlement; user-reported trust score; delay between view and pay", "differs_by_group_size_amount": "Unequal splits/receipts missing in trips; shared bills in flatmates"},
    {"step": "4. Ower decides to settle now vs later", "product_influenceable": "Medium", "depends_on_group_behavior": "High", "measurable_proxy": "Time from view to user-initiated settle/record action; self-reported reason for delay", "differs_by_group_size_amount": "Small amounts deferred; post-trip dropoff; social awkwardness in friend groups"},
    {"step": "5. Settlement happens (in-app or outside)", "product_influenceable": "Low-Med", "depends_on_group_behavior": "High", "measurable_proxy": "% settled in-app vs marked paid outside; time to settlement; user-reported payment mode", "differs_by_group_size_amount": "UPI/cash habits vary; app cannot change payment rails (constraint)"},
    {"step": "6. Settlement is recorded/confirmed in app", "product_influenceable": "High", "depends_on_group_behavior": "Medium", "measurable_proxy": "Gap between self-reported payment and recorded status; stale-open balances; reopen rate", "differs_by_group_size_amount": "Outside-UPI/cash settlements often unrecorded; recurring flatmate bills"},
])

st.subheader("Decomposition table")
st.dataframe(steps, use_container_width=True)

plot_df = steps.copy()
score_map = {"High": 3, "Medium": 2, "Low-Med": 1.5, "Low": 1}
plot_df["influence_score"] = plot_df["product_influenceable"].map(score_map)
fig2 = px.bar(plot_df, x="step", y="influence_score", color="depends_on_group_behavior",
              title="Product influence by step (higher = more product-influenceable)", height=450)
fig2.update_layout(xaxis_tickangle=-20)
st.plotly_chart(fig2, use_container_width=True)

st.subheader("How to use this decomposition")
st.markdown("""
- **Start with the biggest drop-off** between funnel steps, then validate it with discovery evidence.
- **Prefer high product-influence steps** that do not depend on nagging others or changing payment rails.
- **Separate user problem vs system problem:** confusion/trust is a user-understanding problem; unrecorded cash/UPI is a tracking problem.
- **Use proxies when event data is missing:** edits, reopen rate, time-to-first-view, and self-reported confusion are acceptable early signals.
""")

st.subheader("Measurement plan (practical)")
meas = pd.DataFrame([
    {"step":"Capture accuracy","primary_metric":"% expenses edited within 24h","supporting_signal":"split-change rate; wrong-person/amount corrections","decision_use":"If high, improve add-expense clarity/templates"},
    {"step":"Understand balance","primary_metric":"% participants with viewed-expense before 7 days (proxy)","supporting_signal":"time to first view; 'what do I owe?' confusion mentions","decision_use":"If low, improve balance clarity and next-step visibility"},
    {"step":"Trust/agreement","primary_metric":"% expenses with dispute/edit after view","supporting_signal":"delay between view and settlement; trust feedback","decision_use":"If high, add user-side explanation/trust check"},
    {"step":"Decide to settle","primary_metric":"median time from view to settle/mark-paid action","supporting_signal":"self-reported reason for delay","decision_use":"If long, show clear next action for current user"},
    {"step":"Settlement recorded","primary_metric":"% settlements recorded within 24h of payment","supporting_signal":"stale-open balances; reopen rate","decision_use":"If low, simplify 'mark as paid/recorded' flow"},
])
st.dataframe(meas, use_container_width=True)

st.subheader("Focus decision rule")
st.info("Choose the step with strong evidence + high product influence + measurable proxy, while respecting constraints (no nudges to owers, no incentives, no payment-flow changes).")

st.subheader("Example calculation")
st.markdown("""
- **Expenses added in a week:** 1,000 (denominator)
- **Fully settled within 7 days:** 380
- **North-star metric:** 38%

If 380/1,000 settle within 7 days, the next question is: *where did the other 620 drop off?*  
Use the funnel to localize the loss (capture, understanding, trust, decision, settlement, recording).
""")

st.subheader("Segment lens (how the metric can differ)")
seg = pd.DataFrame([
    {"segment":"Roommates / recurring bills","common_pattern":"Repeat expenses, but settlement/recording drifts","what_to_watch":"stale balances, repeated edits, mark-paid delays"},
    {"segment":"Trips / large groups","common_pattern":"Complex splits and higher amounts increase confusion","what_to_watch":"edit rate, disputes, time from view to settle"},
    {"segment":"Friends / one-off outings","common_pattern":"Small amounts get deferred; social hesitation","what_to_watch":"small-balance aging, delay after view"},
    {"segment":"Couples / informal tracking","common_pattern":"Partial netting and informal settlement","what_to_watch":"unrecorded settlements, trust/clarity issues"},
])
st.dataframe(seg, use_container_width=True)

st.subheader("Hypotheses to validate (from decomposition)")
st.markdown("""
1. Users delay settlement when they are unsure the split is fair/correct (trust/clarity gap).
2. Users settle outside the app but don’t record it quickly, making balances look unresolved.
3. Small amounts and post-trip fatigue reduce “settle now” decisions even when users understand the balance.
4. Large-group expenses fail more at capture/understanding steps than 1:1 expenses.
""")

st.subheader("Leading vs lagging indicators")
ind = pd.DataFrame([
    {"type":"Lagging (north-star)","metric":"% shared expenses fully settled within 7 days","why_it_matters":"Confirms actual closure/outcome"},
    {"type":"Leading","metric":"% expenses with no edit after 24h","why_it_matters":"Signals capture accuracy"},
    {"type":"Leading","metric":"Median time to first balance view","why_it_matters":"Signals awareness/understanding speed"},
    {"type":"Leading","metric":"% viewed expenses with settle/mark-paid action within 24h","why_it_matters":"Signals decision-to-act momentum"},
    {"type":"Leading","metric":"% outside-app settlements recorded same day","why_it_matters":"Signals tracking closure quality"},
])
st.dataframe(ind, use_container_width=True)

st.subheader("Caveats & interpretation notes")
st.markdown("""
- **Correlation is not causation:** a funnel drop-off shows where to investigate, not the final root cause.
- **Outside-app payments:** settlement can happen in UPI/cash; the metric should count when it is paid/recorded, so recording behavior matters.
- **Small sample risk:** early evidence may be directional; validate with more public signals and real product data where available.
- **Segment mix matters:** trips and roommate groups can move the metric differently; avoid one blended conclusion.
- **Constraint-safe action:** improve clarity/trust and user-side next steps; do not add nudges to owers, incentives, or payment-flow changes.
""")

st.subheader("Pick highest-potential opportunity (from discovery evidence)")
st.write("Use discovery evidence to choose where to focus. This feeds the MVP/problem definition.")
opp = pd.DataFrame([
    {"opportunity": "Pre-settlement clarity & trust check (user-side)", "metric_step": "2-3", "evidence_strength": "High", "confidence": "Medium-High", "product_influence": "High", "notes": "Confusion/trust delays payment; can act without nudging others"},
    {"opportunity": "Record outside-app settlement friction", "metric_step": "6", "evidence_strength": "Medium", "confidence": "Medium", "product_influence": "High", "notes": "UPI/cash paid but not recorded"},
    {"opportunity": "User-side settle-now decision support", "metric_step": "4", "evidence_strength": "Medium", "confidence": "Medium", "product_influence": "Medium", "notes": "Must not nudge others; help current user act"},
])
edited_opp = st.data_editor(opp, num_rows="dynamic", use_container_width=True)
choice = st.selectbox("Selected focus", edited_opp["opportunity"].tolist() if not edited_opp.empty else ["Pre-settlement clarity & trust check (user-side)"])
rationale = st.text_area("Rationale (tie to discovery evidence)", value="Discovery shows users delay when they doubt splits or don't know their exact next action; product can improve clarity/trust for the current user without reminders, incentives, or payment changes.")
if st.button("Save focus"):
    st.session_state["metric_focus"] = {"step": choice, "rationale": rationale, "table": edited_opp.to_dict(orient="records")}
    st.success("Saved focus to session.")
