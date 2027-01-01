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
st.caption("Define the core problem using evidence from discovery and primary research.")

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:6px;">🧭 Problem framing (what makes a strong problem statement)</div>
  <div style="color:#35524B;font-size:13px;line-height:1.7;">A good problem statement explains <b>who</b> is struggling, <b>in what situation</b>, <b>what blocks them</b>, and <b>why it matters</b> to users and the business. It should be grounded in evidence and stay within product constraints.</div>
</div>
""", unsafe_allow_html=True)

problem = st.session_state.get("problem", {})
research = st.session_state.get("research", {})

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">🔎 Context (from research)</div>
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

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">📌 Evidence snapshot (from discovery + survey)</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">Signals used to define the problem (directional where noted).</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
st.markdown("""
<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;">
  <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px 16px;">
    <div style="color:#5F7C76;font-size:11px;font-weight:800;letter-spacing:0.04em;text-transform:uppercase;margin-bottom:6px;">Public discovery</div>
    <div style="color:#163B33;font-size:13px;font-weight:700;line-height:1.5;margin-bottom:6px;">Confusion + awkwardness + delayed closure</div>
    <div style="color:#35524B;font-size:12px;line-height:1.7;">Users report confusion about balances/splits, awkwardness around money, and delays in settling/recording.</div>
  </div>
  <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px 16px;">
    <div style="color:#5F7C76;font-size:11px;font-weight:800;letter-spacing:0.04em;text-transform:uppercase;margin-bottom:6px;">Primary survey (n=11)</div>
    <div style="color:#163B33;font-size:13px;font-weight:700;line-height:1.5;margin-bottom:6px;">Delay + drift + confusion signals</div>
    <div style="color:#35524B;font-size:12px;line-height:1.7;">4/11 settled in 8-15 days, 6/11 paid outside app but forgot to update, 5/11 saw confusion/disagreement at least sometimes/frequently.</div>
  </div>
  <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px 16px;">
    <div style="color:#5F7C76;font-size:11px;font-weight:800;letter-spacing:0.04em;text-transform:uppercase;margin-bottom:6px;">What this means</div>
    <div style="color:#163B33;font-size:13px;font-weight:700;line-height:1.5;margin-bottom:6px;">Not only a payment problem</div>
    <div style="color:#35524B;font-size:12px;line-height:1.7;">The problem includes <b>clarity, trust, and recording</b> before/after settlement - so the MVP should support the user's closure loop.</div>
  </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin-top:12px;">
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:12px;padding:14px 16px;">
    <div style="color:#127A63;font-size:13px;font-weight:800;margin-bottom:8px;">Constraints / non-goals</div>
    <ul style="margin:0;padding-left:18px;color:#35524B;font-size:12px;line-height:1.7;">
      <li>No reminders/nudges to people who owe money.</li>
      <li>No monetary incentives, rewards, or gamification.</li>
      <li>No changes to payments/UPI flow.</li>
      <li>MVP must not move money, hold payment credentials, or contact anyone on the user's behalf.</li>
    </ul>
  </div>
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:12px;padding:14px 16px;">
    <div style="color:#127A63;font-size:13px;font-weight:800;margin-bottom:8px;">Success criteria (problem-level)</div>
    <ul style="margin:0;padding-left:18px;color:#35524B;font-size:12px;line-height:1.7;">
      <li>Users can understand what they owe and why.</li>
      <li>Users feel confident the amount is fair/correct before acting.</li>
      <li>Users can complete/record their own settlement loop with less confusion.</li>
      <li>More shared expenses reach "fully settled/recorded within 7 days" (north-star).</li>
    </ul>
  </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">❓ Problem definition (core questions)</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">Evidence-based answers grounded in discovery, survey signals (n=11), and project constraints.</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
st.markdown("""
<div style="display:grid;gap:12px;">
  <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px 16px;">
    <div style="color:#163B33;font-size:14px;font-weight:800;margin-bottom:6px;">1. What is the true problem?</div>
    <div style="color:#35524B;font-size:13px;line-height:1.7;">
      Shared expenses are often not fully <b>settled/recorded within 7 days</b> because the current user cannot confidently close their own loop. The issue is usually <b>not just "payment did not happen"</b> - it is a breakdown across understanding, trust, decision, and recording.
      <ul style="margin:8px 0 0 0;padding-left:18px;">
        <li><b>Understanding gap:</b> users are unsure what they owe and how the split was calculated (especially for uneven/custom splits).</li>
        <li><b>Trust gap:</b> users doubt whether the amount is fair/correct, so they delay acting.</li>
        <li><b>Decision/friction gap:</b> even when they intend to settle, social awkwardness and mental effort make it easy to postpone.</li>
        <li><b>Recording gap:</b> users may pay via UPI/cash outside the app but forget to mark it settled, leaving the balance open in the system.</li>
      </ul>
      <div style="margin-top:8px;">The core problem is a <b>clarity + trust + recording gap</b> in the user's closure loop. This creates "open" expenses in both the app and the user's mind, even when money may already have been paid.</div>
    </div>
  </div>
  <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px 16px;">
    <div style="color:#163B33;font-size:14px;font-weight:800;margin-bottom:6px;">2. Who are the customers facing the problem?</div>
    <div style="color:#35524B;font-size:13px;line-height:1.7;">
      <b>Primary customers:</b> Splitwise users in India who participate in shared expenses and need to understand, confirm, and close their own share.
      <ul style="margin:8px 0 8px 0;padding-left:18px;">
        <li><b>Group contexts:</b> friend/trip groups, flatmates, office colleagues (lunch/tea/team outings), and couples/small recurring groups.</li>
        <li><b>Most affected user role:</b> the person who owes a share and must decide whether the amount is right and what to do next (not only the expense creator).</li>
        <li><b>Common situations:</b> uneven/custom splits, multiple expenses in a trip/group, or payment made outside Splitwise (UPI/cash) that is not recorded.</li>
        <li><b>Behavior pattern:</b> users may track in Splitwise but also use manual/WhatsApp/payment-app habits, which increases the chance of confusion or recording drift.</li>
      </ul>
      <b>Most affected context (initial MVP focus):</b> trip/friend-group expenses (3-8 people) where splits can feel unclear and settlements are often delayed or paid outside but not recorded. <span style="color:#5C6F6A;">This is a practical starting segment because it has frequent shared expenses, visible closure pain, and a clear path to test a user-side clarity/recording MVP.</span>
    </div>
  </div>
  <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px 16px;">
    <div style="color:#163B33;font-size:14px;font-weight:800;margin-bottom:6px;">3. How do we know it is a real problem?</div>
    <div style="color:#35524B;font-size:13px;line-height:1.7;">
      <ul style="margin:0;padding-left:18px;">
        <li><b>Public discovery signals:</b> users report confusion about balances/splits, awkwardness around money, and delayed settlement/recording. <br/><span style="color:#5C6F6A;">Why this matters: these repeated themes show the issue is not one-off; users struggle to understand, trust, and close shared-expense loops in real contexts.</span></li>
        <li style="margin-top:8px;"><b>Primary survey (n=11, directional):</b> 4/11 settled in 8-15 days (outside 7-day window), 6/11 paid outside app but forgot to update, 5/11 reported confusion/disagreement at least sometimes/frequently, and trust in balance was mixed (3/11 gave 3/5). <br/><span style="color:#5C6F6A;">Why this matters: the responses show both delayed closure and concrete causes (recording drift + confusion/trust), which directly map to the north-star metric and the proposed MVP.</span></li>
        <li style="margin-top:8px;"><b>Metric decomposition:</b> the 7-day closure metric can leak at understanding, trust, decision, and recording steps. <br/><span style="color:#5C6F6A;">Why this matters: it explains where the metric can fail in the user journey, helping us focus on product-influenceable gaps (clarity/trust/recording) instead of guessing.</span></li>
        <li style="margin-top:8px;"><b>Research hypothesis check (directional, n=11):</b> H2 ("paid outside but not recorded") was supported (6/11), H1 ("unsure split delays settling") was partially supported (5/11), H3 was mixed, and H4 was not directly measured. <br/><span style="color:#5C6F6A;">Why this matters: it shows which assumptions already have early evidence and which still need interview validation, reducing guesswork in problem selection.</span></li>
        <li style="margin-top:8px;"><b>Behavior/context mix (survey):</b> respondents used Splitwise (6/11) and also manual/WhatsApp/sheets/payment apps (5/11) for shared-expense tracking. <br/><span style="color:#5C6F6A;">Why this matters: the closure/recording gap appears across tracking behaviors, so the problem is broader than one tool habit and worth solving at the workflow level.</span></li>
        <li style="margin-top:8px;"><b>Constraint-relevant evidence fit:</b> the observed issues (confusion, trust doubt, and recording drift) can be addressed through user-side clarity and recording support. <br/><span style="color:#5C6F6A;">Why this matters: this confirms the problem is solvable within project constraints (no nudges, no incentives, no payment/UPI changes, no contacting others).</span></li>
      </ul>
    </div>
  </div>
  <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px 16px;">
    <div style="color:#163B33;font-size:14px;font-weight:800;margin-bottom:6px;">4. What is the value generated by solving this problem?</div>
    <div style="color:#35524B;font-size:13px;line-height:1.7;">
      <b>i) For the target customers</b>
      <ul style="margin:6px 0 10px 0;padding-left:18px;">
        <li><b>Clarity on the amount owed:</b> users can quickly understand what they owe and why, reducing confusion from uneven/custom splits.</li>
        <li><b>More confidence before action:</b> a clear breakdown and user-side confirmation reduces trust doubt before paying or marking settled.</li>
        <li><b>Lower mental and social friction:</b> users get a private, neutral way to make sense of the split instead of relying on awkward follow-ups or manual WhatsApp/math checks.</li>
        <li><b>Faster personal closure:</b> a clear next step (review, mark as settled, or note why not now) helps users close their own loop sooner.</li>
        <li><b>Recovery from tracking drift:</b> users who paid outside the app but forgot to record it can close the record gap without redoing the whole expense flow.</li>
      </ul>
      <b>ii) For the business</b>
      <ul style="margin:6px 0 0 0;padding-left:18px;">
        <li><b>Improves the north-star metric:</b> increases the likelihood that shared expenses are fully settled/recorded within 7 days by removing user-side closure blockers.</li>
        <li><b>Improves trust in balances:</b> clearer explanations and better recording reduce "open clutter" and make balances feel more reliable.</li>
        <li><b>Better product data quality:</b> fewer "paid outside but not recorded" mismatches improve the accuracy of group balance states.</li>
        <li><b>Supports repeat usage/retention:</b> when closure feels easy and trustworthy, users are more likely to continue using Splitwise for trips, flatmates, and recurring group expenses.</li>
        <li><b>Creates measurable learning signals:</b> explanation views, confirmation, and record actions provide product-influenceable leading indicators for the 7-day closure outcome.</li>
      </ul>
      <div style="margin-top:10px;color:#5C6F6A;font-size:12px;line-height:1.6;"><b>Value mechanism:</b> better clarity + trust + self-serve recording reduces closure friction, which can move the 7-day settlement/recording metric without nudges, incentives, or payment-flow changes.</div>
    </div>
  </div>
  <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px 16px;">
    <div style="color:#163B33;font-size:14px;font-weight:800;margin-bottom:6px;">5. Why should we solve this problem now?</div>
    <div style="color:#35524B;font-size:13px;line-height:1.7;">
      <ul style="margin:0;padding-left:18px;">
        <li><b>Evidence is already pointing to a clear gap:</b> public discovery signals and the primary survey (n=11, directional) both show delay, confusion, and tracking drift (paid outside but not recorded). <br/><span style="color:#5C6F6A;">Why now: we have enough evidence to run a focused MVP test instead of guessing.</span></li>
        <li style="margin-top:8px;"><b>High leverage, low constraint conflict:</b> the problem can be addressed through user-side clarity, trust cues, and self-serve recording. <br/><span style="color:#5C6F6A;">Why now: this improves closure without nudges, incentives, payment/UPI changes, or contacting others.</span></li>
        <li style="margin-top:8px;"><b>Closure is a core value moment:</b> Splitwise creates value when shared expenses are understood and closed, not just when they are added. <br/><span style="color:#5C6F6A;">Why now: unresolved balances and unclear splits weaken trust in balances and make the product feel incomplete.</span></li>
        <li style="margin-top:8px;"><b>Risk of compounding drift:</b> when users pay outside the app and forget to record it, balances become less accurate over time. <br/><span style="color:#5C6F6A;">Why now: small tracking gaps can accumulate into larger trust and reconciliation problems across groups.</span></li>
        <li style="margin-top:8px;"><b>Fast, low-risk validation path:</b> a lightweight MVP can test whether clearer explanation and easier recording improve 7-day closure behavior. <br/><span style="color:#5C6F6A;">Why now: we can learn quickly with manual/user-provided input before investing in deeper product changes.</span></li>
        <li style="margin-top:8px;"><b>Clear product influence:</b> the main blockers (understanding, trust, recording) are inside the product experience. <br/><span style="color:#5C6F6A;">Why now: Splitwise can act on these levers directly and measure impact through the north-star metric and leading indicators.</span></li>
      </ul>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">📣 Problem statement</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">A structured summary of the problem, grounded in evidence and project constraints.</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

_ps = st.session_state.get("problem", {})
_product_outcome = _ps.get("product_outcome", "Increase % of expenses where all shares are settled/recorded within 7 days")
_root_cause = _ps.get("root_cause", "Users delay settling when they are unsure the split is correct and feel social friction in clarifying; they lack a personal, low-friction way to validate and act on their own share.")
_workarounds = _ps.get("workarounds", "Manual WhatsApp calculations, UPI screenshots in chat, paying outside app and forgetting to record, waiting for payer to ask, settling in bulk later.")
_user_value = _ps.get("user_value", "Reduces confusion and awkwardness, gives confidence the amount is fair, helps users close their own loop faster.")
_business_value = _ps.get("business_value", "Faster settlement increases trust and repeat use of Splitwise for group expenses; reduces 'open clutter' that makes balances feel unreliable.")
_evolution = _ps.get("evolution", "Metric -> decomposition showed trust/clarity + recording gaps -> AI discovery surfaced trust/awkwardness/recording themes -> research validated/challenged...")
# aliases for draft section below
product_outcome, root_cause, workarounds, user_value, business_value, evolution = _product_outcome, _root_cause, _workarounds, _user_value, _business_value, _evolution

def _ps_card(label, value, accent=False):
    bg = "#F3FBF8" if accent else "#F8FCFB"
    border = "#BFE8D8" if accent else "#DCEFEB"
    return f"""<div style="background:{bg};border:1px solid {border};border-radius:12px;padding:14px 16px;height:100%;">
  <div style="color:#5F7C76;font-size:11px;font-weight:800;letter-spacing:0.04em;text-transform:uppercase;margin-bottom:6px;">{label}</div>
  <div style="color:#35524B;font-size:13px;line-height:1.7;">{value}</div>
</div>"""

st.markdown(
    f"""
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;">
  {_ps_card("Product outcome to influence", _product_outcome, accent=True)}
  {_ps_card("Root cause", _root_cause)}
  {_ps_card("Existing workarounds", _workarounds)}
  {_ps_card("Why meaningful user value", _user_value)}
  {_ps_card("Why business sense", _business_value)}
  {_ps_card("How thinking evolved (discovery vs research)", _evolution)}
</div>
""",
    unsafe_allow_html=True,
)

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">📝 Problem statement draft (structured)</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">A single structured statement connecting the user, context, struggle, impact, and solution direction.</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

p = st.session_state.get("problem", {})
seg = p.get("segment", research.get("segment", "Trip groups (friends, 3-8 people)"))
scen = p.get("scenario", research.get("scenario", "After a weekend trip, expenses are added during/after the trip but some participants delay settling their share because the split feels unclear or they forget to record payment made outside the app."))
_root = p.get('root_cause', root_cause)

_rows = [
    ("For", seg, "#1CC29F"),
    ("When", scen, "#1CC29F"),
    ("They struggle to", f"settle/confirm shared expenses within 7 days because {_root}", "#E67E22"),
    ("Which leads to", "open balances, confusion, and delayed closure.", "#E67E22"),
    ("A good solution should", "help the current user understand the amount, trust the split, and complete their own next step without nudging others, incentives, or payment-flow changes.", "#127A63"),
]
_items = "".join([
    f"""<div style="display:flex;gap:14px;padding:14px 16px;border-bottom:1px solid #E7F2EE;align-items:flex-start;">
  <div style="min-width:170px;color:{color};font-size:12px;font-weight:800;text-transform:uppercase;letter-spacing:0.03em;padding-top:2px;">{label}</div>
  <div style="color:#35524B;font-size:13px;line-height:1.7;">{value}</div>
</div>""" for label, value, color in _rows
])
st.markdown(
    f"""<div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:14px;overflow:hidden;box-shadow:0 1px 2px rgba(16,24,40,0.03);">{_items}</div>""",
    unsafe_allow_html=True,
)

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">⚖️ Why this problem (prioritization)</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">Why this problem is worth solving now compared with other possible Splitwise opportunities.</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

_pri = [
    ("High user pain", "Confusion, trust doubt, and social awkwardness delay closure and make shared-expense tracking feel mentally unfinished."),
    ("High business relevance", "Unresolved balances reduce trust in balances and weaken confidence in using Splitwise for repeat group expenses."),
    ("High product influence", "Splitwise can improve clarity, explanation, and user-side recording/confirmation without changing payments."),
    ("Constraint-safe", "The solution works without nudging others, incentives, gamification, or UPI/payment-flow changes."),
]
_cards = "".join([
    f"""<div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px 16px;">
  <div style="color:#163B33;font-size:13px;font-weight:800;margin-bottom:6px;">{t}</div>
  <div style="color:#35524B;font-size:12px;line-height:1.7;">{d}</div>
</div>""" for t,d in _pri
])
st.markdown(f"""<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;">{_cards}</div>""", unsafe_allow_html=True)

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">❔ Open questions / assumptions to validate</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">What we still need to learn before treating this problem framing as fully validated.</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

_questions = [
    ("Drop-off point", "Which step causes the biggest drop-off for the target segment: understanding, trust, or recording?"),
    ("Best intervention", "Do users need better split explanation, better status visibility, or an easier \"record settlement\" flow most?"),
    ("Delay type", "How much of the delay is \"not paid\" vs \"paid but not recorded\"?"),
    ("Best first context", "Which context (trip vs flatmates vs one-off) should be the first focus for MVP?"),
]
_q_cards = "".join([
    f"""<div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px 16px;">
  <div style="color:#127A63;font-size:11px;font-weight:800;letter-spacing:0.04em;text-transform:uppercase;margin-bottom:6px;">{t}</div>
  <div style="color:#35524B;font-size:13px;line-height:1.7;">{q}</div>
</div>""" for t,q in _questions
])
st.markdown(f"""<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;">{_q_cards}</div>""", unsafe_allow_html=True)

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">🛤️ Evolution trail (visual)</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">How the problem framing narrowed as evidence moved from metric to discovery to research.</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

trail = [
    ("Business Metric", "Increase % of shared expenses fully settled within 7 days of being added.", "Focused on closure (settled/recorded), not just expense creation."),
    ("Product Outcomes", "Improve capture accuracy, balance clarity, trust, decision-to-settle, and recording.", "Decomposition showed multiple drop-off points; trust/clarity and recording looked high-influence."),
    ("AI Discovery", "Public feedback showed confusion, trust/awkwardness, and delayed settlement/recording patterns.", "AI helped cluster themes, but outputs were reviewed against evidence."),
    ("Primary Research", "Survey (n=11) showed 8-15 day delays (4/11), outside-app paid-but-not-updated (6/11), and confusion/disagreement (5/11).", "Validated tracking drift + clarity/trust issues; sample is directional."),
    ("Problem Definition", "Users delay settling/recording because they're unsure the split is correct and lack a clear, low-friction way to close their own loop.", "Scoped to user-side clarity/trust/recording (no nudges, no incentives, no payment changes)."),
]
cards = []
for i, (title, what, learned) in enumerate(trail, start=1):
    cards.append(f"""
<div style='padding:14px 14px;border:1px solid #D7EFE7;border-radius:14px;background:#F8FCFB;box-shadow:0 1px 2px rgba(16,24,40,0.04);position:relative;height:100%;box-sizing:border-box;'>
  <div style='display:inline-flex;align-items:center;justify-content:center;width:24px;height:24px;border-radius:999px;background:#1CC29F;color:#FFFFFF;font-size:12px;font-weight:800;margin-bottom:10px;'>{i}</div>
  <div style='font-size:12px;font-weight:800;color:#127A63;margin-bottom:10px;line-height:1.4;'>{title}</div>
  <div style='font-size:11px;color:#5F7C76;font-weight:700;text-transform:uppercase;letter-spacing:0.03em;margin-bottom:4px;'>What we saw</div>
  <div style='font-size:12px;color:#163B33;line-height:1.6;margin-bottom:10px;'>{what}</div>
  <div style='font-size:11px;color:#5F7C76;font-weight:700;text-transform:uppercase;letter-spacing:0.03em;margin-bottom:4px;'>What changed</div>
  <div style='font-size:12px;color:#5F7C76;line-height:1.6;'>{learned}</div>
</div>""")
st.markdown("<div style='display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:12px;align-items:stretch;'>" + "".join(cards) + "</div>", unsafe_allow_html=True)
st.markdown("""
<div style="margin-top:10px;background:#FFFFFF;border:1px solid #D7EFE7;border-radius:10px;padding:10px 12px;color:#5F7C76;font-size:12px;line-height:1.6;">
  <b style="color:#127A63;">Evolution summary:</b> evidence refined the problem from a broad settlement issue to a user-side clarity/trust/recording problem.
</div>
""", unsafe_allow_html=True)

if "problem" in st.session_state:
    st.json(st.session_state["problem"])
