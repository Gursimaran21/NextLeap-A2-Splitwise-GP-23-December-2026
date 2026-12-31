import base64
from pathlib import Path

import streamlit as st

_icon = Path(__file__).resolve().parents[1] / "assets" / "Problem Definition Infographic.png"
if _icon.exists():
    _b64 = base64.b64encode(_icon.read_bytes()).decode()
    st.markdown(
        f"""
<div style="display:flex;align-items:center;gap:10px;margin-bottom:0;">
  <img src="data:image/png;base64,{_b64}" alt="Problem Definition icon" style="width:56px;height:56px;object-fit:contain;" />
  <h1 style="color:#1CC29F;margin:0;">Problem Definition</h1>
</div>
""",
        unsafe_allow_html=True,
    )
else:
    st.markdown('<h1 style="color:#1CC29F;margin-bottom:0;">Problem Definition</h1>', unsafe_allow_html=True)
st.caption("Define the problem based on discovery + primary research.")

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:6px;">Problem framing (how to read this)</div>
  <div style="color:#35524B;font-size:13px;line-height:1.7;">A good problem statement explains <b>who</b> is struggling, <b>in what situation</b>, <b>what blocks them</b>, and <b>why it matters</b> to users and the business. It should be grounded in evidence and stay within product constraints.</div>
</div>
""", unsafe_allow_html=True)

problem = st.session_state.get("problem", {})
research = st.session_state.get("research", {})

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">Context (from research)</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">The target user and situation this problem focuses on.</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
_seg = research.get('segment', problem.get('segment', 'Trip groups (friends, 3-8 people)'))
_scen = research.get('scenario', problem.get('scenario', 'After a weekend trip, expenses are added during/after the trip but some participants delay settling their share because the split feels unclear or they forget to record payment made outside the app.'))
st.markdown(
    f"""
<div style="display:grid;grid-template-columns:1fr;gap:12px;">
  <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px 16px;">
    <div style="color:#5F7C76;font-size:12px;font-weight:700;margin-bottom:6px;">Target segment</div>
    <div style="color:#163B33;font-size:14px;font-weight:600;line-height:1.6;">{_seg}</div>
  </div>
  <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px 16px;">
    <div style="color:#5F7C76;font-size:12px;font-weight:700;margin-bottom:6px;">Scenario</div>
    <div style="color:#35524B;font-size:13px;line-height:1.7;">{_scen}</div>
  </div>
</div>
""",
    unsafe_allow_html=True,
)

st.subheader("Evidence snapshot (from discovery + survey)")
st.markdown("""
- **Public discovery signals:** users report confusion about balances/splits, awkwardness around money, and delays in settling/recording.
- **Survey signals (n=11, directional):** 4/11 settled in 8–15 days, 6/11 paid outside app but forgot to update, 5/11 saw confusion/disagreement at least sometimes/frequently.
- **What this means:** the problem is not only “payment” — it includes **clarity, trust, and recording** before/after settlement.

### Constraints / non-goals
- No reminders/nudges to people who owe money.
- No monetary incentives, rewards, or gamification.
- No changes to payments/UPI flow.
- MVP must not move money, hold payment credentials, or contact anyone on the user's behalf.

### Success criteria (problem-level)
- Users can understand what they owe and why.
- Users feel confident the amount is fair/correct before acting.
- Users can complete/record their own settlement loop with less confusion.
- More shared expenses reach “fully settled/recorded within 7 days” (north-star).
""")

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">Problem definition (core questions)</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">Evidence-based answers grounded in discovery, survey signals (n=11), and project constraints.</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
st.markdown("""
<div style="display:grid;gap:12px;">
  <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px 16px;">
    <div style="color:#163B33;font-size:14px;font-weight:800;margin-bottom:6px;">1. What is the true problem?</div>
    <div style="color:#35524B;font-size:13px;line-height:1.7;">Shared expenses are often not fully <b>settled/recorded within 7 days</b> because users are unsure the split is correct, feel social friction around money, or pay outside the app and forget to record it. The core problem is a <b>clarity + trust + recording gap</b> in the current user's closure loop (not just a payment-rail problem).</div>
  </div>
  <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px 16px;">
    <div style="color:#163B33;font-size:14px;font-weight:800;margin-bottom:6px;">2. Who are the customers facing the problem?</div>
    <div style="color:#35524B;font-size:13px;line-height:1.7;"><b>Primary:</b> Splitwise users in India who share expenses in small groups (friends/trips, flatmates, office colleagues, couples) and need to understand/confirm what they owe. <br/><b>Most affected context (initial focus):</b> trip/friend-group and recurring shared-expense cases where splits are confusing or settlement is paid outside but not recorded.</div>
  </div>
  <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px 16px;">
    <div style="color:#163B33;font-size:14px;font-weight:800;margin-bottom:6px;">3. How do we know it is a real problem?</div>
    <div style="color:#35524B;font-size:13px;line-height:1.7;">
      <ul style="margin:0;padding-left:18px;">
        <li><b>Public discovery signals:</b> users report confusion about balances/splits, awkwardness around money, and delayed settlement/recording.</li>
        <li><b>Primary survey (n=11, directional):</b> 4/11 settled in 8-15 days (outside 7-day window), 6/11 paid outside app but forgot to update, 5/11 reported confusion/disagreement at least sometimes/frequently, and trust in balance was mixed (3/11 gave 3/5).</li>
        <li><b>Metric decomposition:</b> the 7-day closure metric can leak at understanding, trust, decision, and recording steps.</li>
      </ul>
    </div>
  </div>
  <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px 16px;">
    <div style="color:#163B33;font-size:14px;font-weight:800;margin-bottom:6px;">4. What is the value generated by solving this problem?</div>
    <div style="color:#35524B;font-size:13px;line-height:1.7;">
      <b>i) For the target customers</b>
      <ul style="margin:6px 0 10px 0;padding-left:18px;">
        <li>Clear understanding of what they owe and why (less confusion).</li>
        <li>More confidence before paying/confirming (less trust doubt).</li>
        <li>Faster personal closure and less mental/social friction around shared expenses.</li>
      </ul>
      <b>ii) For the business</b>
      <ul style="margin:6px 0 0 0;padding-left:18px;">
        <li>Improves the north-star metric: more shared expenses fully settled/recorded within 7 days.</li>
        <li>Increases trust in Splitwise balances and reduces “open clutter.”</li>
        <li>Supports repeat usage/retention for group-expense tracking by making closure easier (without changing payments).</li>
      </ul>
    </div>
  </div>
  <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px 16px;">
    <div style="color:#163B33;font-size:14px;font-weight:800;margin-bottom:6px;">5. Why should we solve this problem now?</div>
    <div style="color:#35524B;font-size:13px;line-height:1.7;">
      <ul style="margin:0;padding-left:18px;">
        <li><b>Evidence is already pointing to a clear gap:</b> discovery + survey show delay, confusion, and tracking drift (paid outside but not recorded).</li>
        <li><b>High leverage, low constraint conflict:</b> we can improve user-side clarity/trust/recording without nudges, incentives, or payment/UPI changes.</li>
        <li><b>Fast learning opportunity:</b> a lightweight MVP can be tested now to validate whether better clarity/recording improves 7-day closure behavior.</li>
      </ul>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)

st.subheader("Problem statement")
col1, col2 = st.columns(2)
with col1:
    product_outcome = st.text_input("Product outcome to influence", value=problem.get("product_outcome", "Increase % of expenses where all shares are settled/recorded within 7 days"))
    root_cause = st.text_area("Root cause", value=problem.get("root_cause", "Users delay settling when they are unsure the split is correct and feel social friction in clarifying; they lack a personal, low-friction way to validate and act on their own share."), height=140)
    workarounds = st.text_area("Existing workarounds", value=problem.get("workarounds", "Manual WhatsApp calculations, UPI screenshots in chat, paying outside app and forgetting to record, waiting for payer to ask, settling in bulk later."), height=140)
with col2:
    user_value = st.text_area("Why meaningful user value", value=problem.get("user_value", "Reduces confusion and awkwardness, gives confidence the amount is fair, helps users close their own loop faster."), height=140)
    business_value = st.text_area("Why business sense", value=problem.get("business_value", "Faster settlement increases trust and repeat use of Splitwise for group expenses; reduces 'open clutter' that makes balances feel unreliable."), height=140)
    evolution = st.text_area("How thinking evolved (discovery vs research)", value=problem.get("evolution", "Metric -> decomposition showed trust/clarity + recording gaps -> AI discovery surfaced trust/awkwardness/recording themes -> research validated/challenged..."), height=140)

if st.button("Save problem definition"):
    merged = dict(problem)
    merged.update({
        "segment": research.get("segment", problem.get("segment", "")),
        "scenario": research.get("scenario", problem.get("scenario", "")),
        "interviews": research.get("interviews", problem.get("interviews", "")),
        "survey": research.get("survey", problem.get("survey", "")),
        "product_outcome": product_outcome,
        "root_cause": root_cause,
        "workarounds": workarounds,
        "user_value": user_value,
        "business_value": business_value,
        "evolution": evolution,
    })
    st.session_state["problem"] = merged
    st.success("Saved to session.")

st.subheader("Problem statement draft (structured)")
p = st.session_state.get("problem", {})
seg = p.get("segment", research.get("segment", "Trip groups (friends, 3-8 people)"))
scen = p.get("scenario", research.get("scenario", "After a weekend trip, expenses are added during/after the trip but some participants delay settling their share because the split feels unclear or they forget to record payment made outside the app."))
st.markdown(f"""
**For** {seg}  
**When** {scen}  
**They struggle to** settle/confirm shared expenses within 7 days because {p.get('root_cause', root_cause)}  
**Which leads to** open balances, confusion, and delayed closure.  
**A good solution should** help the current user understand the amount, trust the split, and complete their own next step without nudging others, incentives, or payment-flow changes.
""")

st.subheader("Why this problem (prioritization)")
st.markdown("""
- **High user pain:** confusion + trust doubt + social awkwardness delay closure.
- **High business relevance:** unresolved balances reduce trust in balances and repeat usage confidence.
- **High product influence:** Splitwise can improve clarity, explanation, and user-side recording/confirmation without changing payments.
- **Constraint-safe:** works without nudging others, incentives, or UPI/payment changes.
""")

st.subheader("Open questions / assumptions to validate")
st.markdown("""
- Which step causes the biggest drop-off for the target segment: understanding, trust, or recording?
- Do users need better split explanation, better status visibility, or easier “record settlement” flow most?
- How much of the delay is “not paid” vs “paid but not recorded”?
- Which context (trip vs flatmates vs one-off) should be the first focus for MVP?
""")

st.subheader("Evolution trail (visual)")
trail = [
    ("Business Metric", "Increase % of shared expenses fully settled within 7 days of being added.", "Focused on closure (settled/recorded), not just expense creation."),
    ("Product Outcomes", "Improve capture accuracy, balance clarity, trust, decision-to-settle, and recording.", "Decomposition showed multiple drop-off points; trust/clarity and recording looked high-influence."),
    ("AI Discovery", "Public feedback showed confusion, trust/awkwardness, and delayed settlement/recording patterns.", "AI helped cluster themes, but outputs were reviewed against evidence."),
    ("Primary Research", "Survey (n=11) showed 8–15 day delays (4/11), outside-app paid-but-not-updated (6/11), and confusion/disagreement (5/11).", "Validated tracking drift + clarity/trust issues; sample is directional."),
    ("Problem Definition", "Users delay settling/recording because they’re unsure the split is correct and lack a clear, low-friction way to close their own loop.", "Scoped to user-side clarity/trust/recording (no nudges, no incentives, no payment changes)."),
]
cols = st.columns(5)
for col, (title, what, learned) in zip(cols, trail):
    col.markdown(f"""
<div style='padding:12px;border:1px solid #D7EFE7;border-radius:12px;min-height:210px;background:#FFFFFF;box-shadow:0 1px 2px rgba(16,24,40,0.04);'>
  <div style='font-size:12px;font-weight:800;color:#127A63;margin-bottom:8px;'>{title}</div>
  <div style='font-size:12px;color:#163B33;line-height:1.6;margin-bottom:8px;'><b>What we saw:</b> {what}</div>
  <div style='font-size:12px;color:#5F7C76;line-height:1.6;'><b>What changed:</b> {learned}</div>
</div>
""", unsafe_allow_html=True)
st.caption("Evolution summary: evidence refined the problem from a broad settlement issue to a user-side clarity/trust/recording problem.")

if "problem" in st.session_state:
    st.json(st.session_state["problem"])
