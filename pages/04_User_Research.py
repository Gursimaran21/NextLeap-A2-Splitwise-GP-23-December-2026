import base64
import json
from pathlib import Path

import streamlit as st

_icon = Path(__file__).resolve().parents[1] / "assets" / "User Research Insights Dashboard.png"
if _icon.exists():
    _b64 = base64.b64encode(_icon.read_bytes()).decode()
    st.markdown(
        f"""
<div style="display:flex;align-items:center;gap:10px;margin-bottom:0;">
  <img src="data:image/png;base64,{_b64}" alt="User Research icon" style="width:56px;height:56px;object-fit:contain;" />
  <h1 style="color:#1CC29F;margin:0;">User Research</h1>
</div>
""",
        unsafe_allow_html=True,
    )
else:
    st.markdown('<h1 style="color:#1CC29F;margin-bottom:0;">User Research</h1>', unsafe_allow_html=True)
st.caption("Validate AI discovery insights with primary research while keeping responses anonymous (no PII or payment details).")

st.markdown(
    """
<div style="background:#FFF8E8;border:1px solid #F2DEA8;border-left:5px solid #E6A700;border-radius:12px;padding:14px 16px;margin:4px 0 10px 0;">
  <div style="color:#8A5A00;font-size:13px;font-weight:800;margin-bottom:4px;">Privacy reminder</div>
  <div style="color:#6A4A00;font-size:13px;line-height:1.6;">Do not collect UPI IDs, bank details, payment screenshots, phone numbers, or names of people in respondents' groups.</div>
</div>
""",
    unsafe_allow_html=True,
)


st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">📋 Research plan</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">How we'll validate discovery insights with primary research.</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
st.markdown("""
<div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px 16px;">
  <div style="display:grid;grid-template-columns:180px 1fr;gap:10px 14px;font-size:13px;line-height:1.6;">
    <div style="color:#5F7C76;font-weight:700;">Method (suggested)</div><div style="color:#1F2D2A;">5-6 user interviews + short survey</div>
    <div style="color:#5F7C76;font-weight:700;">Recruiting criteria</div><div style="color:#1F2D2A;">Shared at least one expense with a group in last 3 months</div>
    <div style="color:#5F7C76;font-weight:700;">Coverage</div><div style="color:#1F2D2A;">Include fast settlers and slow settlers; cover more than one group type</div>
    <div style="color:#5F7C76;font-weight:700;">Do not collect</div><div style="color:#1F2D2A;">UPI IDs, bank details, screenshots, phone numbers, names of group members</div>
  </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">🎯 Research goals</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">What we need to learn from real users to validate the discovery signal.</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
st.markdown("""
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;">
  <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px;"><div style="color:#163B33;font-size:13px;font-weight:700;margin-bottom:6px;">Validate pain points</div><div style="color:#5C6F6A;font-size:13px;line-height:1.6;">Validate the top discovery pain points with real user stories.</div></div>
  <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px;"><div style="color:#163B33;font-size:13px;font-weight:700;margin-bottom:6px;">Map the delay window</div><div style="color:#5C6F6A;font-size:13px;line-height:1.6;">Understand what happens between <b>expense added</b> and <b>settlement recorded</b>.</div></div>
  <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px;"><div style="color:#163B33;font-size:13px;font-weight:700;margin-bottom:6px;">Find delay causes</div><div style="color:#5C6F6A;font-size:13px;line-height:1.6;">Identify why settlement is delayed beyond 7 days (confusion, trust, timing, social friction, forgetting to record).</div></div>
  <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px;"><div style="color:#163B33;font-size:13px;font-weight:700;margin-bottom:6px;">Learn confidence triggers</div><div style="color:#5C6F6A;font-size:13px;line-height:1.6;">Learn what the user checks before settling and what would help them act confidently.</div></div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">🧪 Hypotheses to validate</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">Assumptions to test in interviews/survey before deciding the solution.</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
st.markdown("""
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;">
  <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px;display:flex;gap:12px;"><span style="display:inline-flex;align-items:center;justify-content:center;min-width:24px;height:24px;border-radius:999px;background:#EAF9F3;color:#127A63;font-size:12px;font-weight:800;border:1px solid #BFE3D5;">1</span><div style="color:#35524B;font-size:13px;line-height:1.6;">Users delay settling when they are unsure the split is correct.</div></div>
  <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px;display:flex;gap:12px;"><span style="display:inline-flex;align-items:center;justify-content:center;min-width:24px;height:24px;border-radius:999px;background:#EAF9F3;color:#127A63;font-size:12px;font-weight:800;border:1px solid #BFE3D5;">2</span><div style="color:#35524B;font-size:13px;line-height:1.6;">Users sometimes pay outside the app but do not record/confirm it quickly.</div></div>
  <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px;display:flex;gap:12px;"><span style="display:inline-flex;align-items:center;justify-content:center;min-width:24px;height:24px;border-radius:999px;background:#EAF9F3;color:#127A63;font-size:12px;font-weight:800;border:1px solid #BFE3D5;">3</span><div style="color:#35524B;font-size:13px;line-height:1.6;">Small amounts and post-trip fatigue reduce "settle now" behavior.</div></div>
  <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px;display:flex;gap:12px;"><span style="display:inline-flex;align-items:center;justify-content:center;min-width:24px;height:24px;border-radius:999px;background:#EAF9F3;color:#127A63;font-size:12px;font-weight:800;border:1px solid #BFE3D5;">4</span><div style="color:#35524B;font-size:13px;line-height:1.6;">Users avoid reminding others because it feels socially awkward (context only; product must not nudge others).</div></div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">🧩 Job To Be Done (JTBD)</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">What users are trying to get done when managing shared expenses (research framing).</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
st.markdown("""
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;">
  <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px 16px;">
    <div style="color:#127A63;font-size:11px;font-weight:800;letter-spacing:0.04em;text-transform:uppercase;margin-bottom:8px;">Primary JTBD</div>
    <div style="color:#35524B;font-size:13px;line-height:1.8;">
      <b>When</b> I share an expense with friends/flatmates/trip group,<br/>
      <b>I want to</b> understand what I owe and whether the split is correct,<br/>
      <b>so I can</b> confidently settle or record my share within 7 days without awkward follow-ups.
    </div>
  </div>
  <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px 16px;">
    <div style="color:#127A63;font-size:11px;font-weight:800;letter-spacing:0.04em;text-transform:uppercase;margin-bottom:8px;">Related JTBD (recording drift)</div>
    <div style="color:#35524B;font-size:13px;line-height:1.8;">
      <b>When</b> I have already paid someone outside the app (UPI/cash),<br/>
      <b>I want to</b> quickly record or confirm that payment for myself,<br/>
      <b>so I can</b> close the loop and keep the shared balance accurate.
    </div>
  </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">👥 Participant mix (recommended)</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">Suggested mix to cover different group-expense contexts.</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;overflow:hidden;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
  <table style="width:100%;border-collapse:collapse;">
    <thead><tr style="background:#F6FCFA;">
      <th style="text-align:left;padding:11px 14px;border-bottom:1px solid #D7EFE7;color:#5F7C76;font-size:12px;font-weight:700;">Segment</th>
      <th style="text-align:left;padding:11px 14px;border-bottom:1px solid #D7EFE7;color:#5F7C76;font-size:12px;font-weight:700;">Why include</th>
      <th style="text-align:left;padding:11px 14px;border-bottom:1px solid #D7EFE7;color:#5F7C76;font-size:12px;font-weight:700;">Target</th>
    </tr></thead>
    <tbody>
      <tr><td style="padding:12px 14px;border-bottom:1px solid #E8F1EE;color:#1F2D2A;font-size:13px;font-weight:600;">Trip group members</td><td style="padding:12px 14px;border-bottom:1px solid #E8F1EE;color:#5C6F6A;font-size:13px;">High-complexity splits, post-trip delays</td><td style="padding:12px 14px;border-bottom:1px solid #E8F1EE;"><span style="background:#EAF9F3;color:#127A63;border:1px solid #BFE3D5;padding:3px 10px;border-radius:999px;font-size:12px;font-weight:700;">2</span></td></tr>
      <tr><td style="padding:12px 14px;border-bottom:1px solid #E8F1EE;color:#1F2D2A;font-size:13px;font-weight:600;">Flatmates</td><td style="padding:12px 14px;border-bottom:1px solid #E8F1EE;color:#5C6F6A;font-size:13px;">Recurring shared expenses, partial settlements</td><td style="padding:12px 14px;border-bottom:1px solid #E8F1EE;"><span style="background:#EAF9F3;color:#127A63;border:1px solid #BFE3D5;padding:3px 10px;border-radius:999px;font-size:12px;font-weight:700;">2</span></td></tr>
      <tr><td style="padding:12px 14px;color:#1F2D2A;font-size:13px;font-weight:600;">Office/friends one-off</td><td style="padding:12px 14px;color:#5C6F6A;font-size:13px;">Small amounts, informal settlement</td><td style="padding:12px 14px;"><span style="background:#EAF9F3;color:#127A63;border:1px solid #BFE3D5;padding:3px 10px;border-radius:999px;font-size:12px;font-weight:700;">1-2</span></td></tr>
    </tbody>
  </table>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">📝 What to capture (evidence)</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">Capture the minimum useful evidence without collecting sensitive PII/payment details.</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
st.markdown("""
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;">
  <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px;"><div style="color:#163B33;font-size:13px;font-weight:700;margin-bottom:6px;">Context</div><div style="color:#5C6F6A;font-size:13px;line-height:1.6;">Group type, expense type, rough amount band (not exact sensitive details).</div></div>
  <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px;"><div style="color:#163B33;font-size:13px;font-weight:700;margin-bottom:6px;">Timeline</div><div style="color:#5C6F6A;font-size:13px;line-height:1.6;">When added, when viewed, when settled/recorded.</div></div>
  <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px;"><div style="color:#163B33;font-size:13px;font-weight:700;margin-bottom:6px;">Behavior</div><div style="color:#5C6F6A;font-size:13px;line-height:1.6;">What they checked, what confused them, what they did next.</div></div>
  <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px;"><div style="color:#163B33;font-size:13px;font-weight:700;margin-bottom:6px;">Outcome & quotes</div><div style="color:#5C6F6A;font-size:13px;line-height:1.6;">Settled within 7 days? If not, why. Capture anonymized quotes/paraphrases.</div></div>
</div>
""", unsafe_allow_html=True)
st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">💬 Interview / survey guide</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">Structured questionnaire for understanding shared-expense behavior, settlement delays, trust, and improvement opportunities.</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

guide_sections = [
    {
        "title": "Section 1: Respondent Background",
        "questions": [
            ("Q1. Which type of group do you most frequently share expenses with?", "Multiple choice", ["Flatmates / Roommates", "Friends", "Colleagues", "Family members", "Travel groups", "Couples / Partners", "Other"]),
            ("Q2. How frequently do you share expenses with others?", "Multiple choice", ["Daily", "Several times a week", "Weekly", "Monthly", "Occasionally"]),
            ("Q3. When did you last share an expense with a group?", "Multiple choice", ["Within the last 7 days", "Within the last 30 days", "Within the last 2 months", "Within the last 3 months", "More than 3 months ago"]),
            ("Q4. Which types of expenses do you commonly share?", "Checkboxes", ["Rent", "Groceries", "Electricity / Water bills", "Internet / Wi-Fi", "Restaurant / Food bills", "Travel / Transportation", "Hotel / Accommodation", "Shopping", "Entertainment", "Other"]),
        ],
    },
    {
        "title": "Section 2: Expense Management Behaviour",
        "questions": [
            ("Q5. How do you usually track shared expenses?", "Multiple choice", ["Splitwise", "Google Pay", "PhonePe", "Excel / Google Sheets", "WhatsApp messages", "Manual calculations", "I don't track expenses", "Other"]),
            ("Q6. Who usually pays for shared expenses initially?", "Multiple choice", ["I usually pay first.", "Another group member usually pays.", "Different people take turns paying.", "Everyone pays their individual share.", "It depends on the situation."]),
            ("Q7. How does your group usually divide expenses?", "Multiple choice", ["Equally among everyone.", "Based on individual consumption.", "Based on agreed percentages.", "One person calculates and shares the amounts.", "It varies depending on the expense."]),
        ],
    },
    {
        "title": "Section 3: Payment Settlement Behaviour",
        "questions": [
            ("Q8. How quickly does your group usually settle shared expenses?", "Multiple choice", ["Immediately / Within 24 hours", "Within 2-3 days", "Within 4-7 days", "Within 8-15 days", "Within a month", "More than a month", "Some expenses are never settled."]),
            ("Q9. What are the main reasons why people delay settling shared expenses?", "Checkboxes - Select all that apply", ["They forget to make the payment.", "They are unsure about the outstanding amount.", "They have already paid outside the expense-sharing application.", "They disagree with the expense calculation.", "They are waiting for other expenses to accumulate.", "They prefer settling everything together.", "They feel uncomfortable discussing money.", "They are waiting for someone else to settle first.", "They are facing temporary financial constraints.", "Other."]),
            ("Q10. Have you ever paid someone through UPI or cash but forgotten to update the expense-sharing application?", "Multiple choice", ["Frequently", "Sometimes", "Rarely", "Never", "I don't use an expense-sharing application."]),
            ("Q11. Have you ever experienced confusion or disagreement about an outstanding expense?", "Multiple choice", ["Frequently", "Sometimes", "Rarely", "Never"]),
            ("Q12. What do you usually do when an expense remains unsettled?", "Multiple choice", ["Personally contact the person.", "Discuss it in the group.", "Wait until the next shared expense.", "Check payment history.", "Recalculate the expenses manually.", "Ignore it temporarily.", "Other."]),
        ],
    },
    {
        "title": "Section 4: Trust and Challenges",
        "questions": [
            ("Q13. How confident are you that the outstanding balance shown in your expense tracker is accurate?", "Linear scale (1-5)", ["1 - Not confident", "2 - Slightly confident", "3 - Neutral", "4 - Confident", "5 - Very confident"]),
            ("Q14. What makes you question the outstanding balance?", "Checkboxes", ["Payments made outside the application are not updated.", "Incorrect expense splitting.", "Missing expense entries.", "Multiple expenses are difficult to track.", "Unclear payment status.", "Differences between my records and the application's records.", "I generally trust the displayed balance.", "Other."]),
            ("Q15. What would help your group settle shared expenses sooner?", "Checkboxes - Select up to 3", ["Clear breakdown of who owes whom.", "Better tracking of external UPI and cash payments.", "Ability to identify incorrect expense calculations.", "Clear summary of outstanding balances.", "Better visibility of payment history.", "Easier reconciliation of multiple expenses.", "Clear agreement between group members.", "Other."]),
        ],
    },
    {
        "title": "Section 5: Open Feedback",
        "questions": [
            ("Q16. Can you describe a recent situation where a shared expense remained unsettled longer than expected?", "Paragraph", []),
            ("Q17. What is the biggest difficulty you experience when managing shared expenses?", "Paragraph", []),
            ("Q18. Is there anything else you would like to improve about the way shared expenses are managed?", "Paragraph", []),
        ],
    },
]

for section in guide_sections:
    st.markdown(
        f"""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:10px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">{section["title"]}</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">{len(section["questions"])} question(s)</div>
</div>
""",
        unsafe_allow_html=True,
    )
    st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
    for q, qtype, options in section["questions"]:
        opts_html = ""
        if options:
            chips = "".join([f"<span style='display:inline-block;background:#F6FCFA;border:1px solid #DCEFEB;color:#35524B;padding:4px 10px;border-radius:999px;font-size:12px;margin:3px 6px 0 0;'>{o}</span>" for o in options])
            opts_html = f"<div style='margin-top:8px;'>{chips}</div>"
        st.markdown(
            f"""
<div style="background:#FFFFFF;border:1px solid #E8F1EE;border-radius:12px;padding:14px;margin-bottom:10px;">
  <div style="color:#163B33;font-size:13px;font-weight:700;line-height:1.6;">{q}</div>
  <div style="margin-top:6px;"><span style="display:inline-block;background:#EAF9F3;color:#127A63;border:1px solid #BFE3D5;padding:2px 8px;border-radius:999px;font-size:11px;font-weight:700;">{qtype}</span></div>
  {opts_html}
</div>
""",
            unsafe_allow_html=True,
        )

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">🧠 Synthesis template (use after interviews)</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">Use this structure to turn interview notes into clear, evidence-based insights.</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
st.markdown("""
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;">
  <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px;"><div style="color:#163B33;font-size:13px;font-weight:700;margin-bottom:6px;">Top pain points (ranked)</div><div style="color:#5C6F6A;font-size:13px;line-height:1.6;">List the most frequent/severe pain points with evidence.</div></div>
  <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px;"><div style="color:#163B33;font-size:13px;font-weight:700;margin-bottom:6px;">What blocks settlement within 7 days</div><div style="color:#5C6F6A;font-size:13px;line-height:1.6;">Capture the specific blockers and when they happen.</div></div>
  <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px;"><div style="color:#163B33;font-size:13px;font-weight:700;margin-bottom:6px;">What users checked before paying</div><div style="color:#5C6F6A;font-size:13px;line-height:1.6;">Note trust/clarity checks users perform before settling.</div></div>
  <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px;"><div style="color:#163B33;font-size:13px;font-weight:700;margin-bottom:6px;">What built/destroyed trust in the split</div><div style="color:#5C6F6A;font-size:13px;line-height:1.6;">Identify cues that increase or reduce confidence.</div></div>
  <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px;"><div style="color:#163B33;font-size:13px;font-weight:700;margin-bottom:6px;">Behaviors Splitwise can influence (without nudging others)</div><div style="color:#5C6F6A;font-size:13px;line-height:1.6;">Focus on user-side actions product can support.</div></div>
  <div style="background:#FFF9F2;border:1px solid #F2E2CC;border-radius:12px;padding:14px;"><div style="color:#7A4A12;font-size:13px;font-weight:700;margin-bottom:6px;">Out of scope (by constraint)</div><div style="color:#5C452F;font-size:13px;line-height:1.6;">Reminders to owers, incentives, payment/UPI changes.</div></div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">✅ Quality &amp; bias checks</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">Guardrails to keep research evidence trustworthy and usable.</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:6px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
  <div style="display:flex;gap:12px;align-items:flex-start;padding:12px 0;border-bottom:1px solid #EDF4F2;"><span style="display:inline-flex;align-items:center;justify-content:center;min-width:22px;height:22px;border-radius:999px;background:#EAF9F3;color:#127A63;font-size:12px;font-weight:800;border:1px solid #BFE3D5;margin-top:1px;">1</span><div style="color:#35524B;font-size:13px;line-height:1.6;">Avoid leading questions ("Did you hate reminders?"); ask for real stories.</div></div>
  <div style="display:flex;gap:12px;align-items:flex-start;padding:12px 0;border-bottom:1px solid #EDF4F2;"><span style="display:inline-flex;align-items:center;justify-content:center;min-width:22px;height:22px;border-radius:999px;background:#EAF9F3;color:#127A63;font-size:12px;font-weight:800;border:1px solid #BFE3D5;margin-top:1px;">2</span><div style="color:#35524B;font-size:13px;line-height:1.6;">Separate observed behavior from opinions.</div></div>
  <div style="display:flex;gap:12px;align-items:flex-start;padding:12px 0;border-bottom:1px solid #EDF4F2;"><span style="display:inline-flex;align-items:center;justify-content:center;min-width:22px;height:22px;border-radius:999px;background:#EAF9F3;color:#127A63;font-size:12px;font-weight:800;border:1px solid #BFE3D5;margin-top:1px;">3</span><div style="color:#35524B;font-size:13px;line-height:1.6;">Cover both fast and slow settlers to avoid survivorship bias.</div></div>
  <div style="display:flex;gap:12px;align-items:flex-start;padding:12px 0;"><span style="display:inline-flex;align-items:center;justify-content:center;min-width:22px;height:22px;border-radius:999px;background:#EAF9F3;color:#127A63;font-size:12px;font-weight:800;border:1px solid #BFE3D5;margin-top:1px;">4</span><div style="color:#35524B;font-size:13px;line-height:1.6;">Keep notes anonymized and remove any accidental PII/payment details.</div></div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">📊 Primary survey synthesis (real responses, n=11)</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">Source: Google Form responses (anonymized). Collected Dec 2026. Small sample; directional insights only.</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

c1,c2,c3,c4 = st.columns(4)
for col, label, val in [(c1,"Responses","11"), (c2,"Use Splitwise","6/11"), (c3,"Paid outside but forgot to update","6/11"), (c4,"Confusion/disagreement","5/11")]:
    col.markdown(f"""<div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px;min-height:92px;">
<div style="color:#5F7C76;font-size:12px;font-weight:700;margin-bottom:6px;">{label}</div>
<div style="color:#127A63;font-size:28px;font-weight:800;line-height:1;">{val}</div>
</div>""", unsafe_allow_html=True)

st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)

st.markdown("""
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;">
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:12px;padding:14px;">
    <div style="color:#127A63;font-size:13px;font-weight:800;margin-bottom:8px;">Who responded</div>
    <div style="color:#35524B;font-size:13px;line-height:1.7;"><b>Groups:</b> Friends (5), Flatmates/roommates (2), Colleagues (2), Travel group (1), Couple/partner (1)<br/>
    <b>Frequency:</b> Occasionally (5), Monthly (3), Several times/week (2), Daily (1)<br/>
    <b>Tracking:</b> Splitwise (6), plus manual/WhatsApp/sheets/payment apps (5)</div>
  </div>
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:12px;padding:14px;">
    <div style="color:#127A63;font-size:13px;font-weight:800;margin-bottom:8px;">Implication for MVP (constraint-safe)</div>
    <div style="color:#35524B;font-size:13px;line-height:1.7;">Focus on <b>clarity + trust + recording</b> for the current user: show what is owed, why, what changed, and make it easy to record/confirm settlement status. No nudges to others, no incentives, no payment-flow changes.</div>
  </div>
</div>
""", unsafe_allow_html=True)

st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)
st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:12px;padding:14px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);">
  <div style="color:#127A63;font-size:13px;font-weight:800;margin-bottom:10px;">Key findings (from responses)</div>
  <div style="display:grid;gap:10px;">
    <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:10px;padding:10px 12px;color:#35524B;font-size:13px;line-height:1.6;"><b>Settlement is not always immediate:</b> 4/11 settle within 2-3 days, 1/11 within 4-7 days, 4/11 within 8-15 days, 2/11 within 24 hours.</div>
    <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:10px;padding:10px 12px;color:#35524B;font-size:13px;line-height:1.6;"><b>Tracking drift is common:</b> 6/11 reported paying via UPI/cash but forgetting to update the app (Sometimes/Frequently); 3/11 don't use an expense-sharing app.</div>
    <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:10px;padding:10px 12px;color:#35524B;font-size:13px;line-height:1.6;"><b>Confusion/disagreement exists:</b> 5/11 reported confusion/disagreement at least sometimes/frequently; 4/11 rarely; 2/11 never.</div>
    <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:10px;padding:10px 12px;color:#35524B;font-size:13px;line-height:1.6;"><b>Trust is mixed but fragile:</b> confidence in outstanding balance accuracy was 5/5 (6), 4/5 (2), 3/5 (3).</div>
    <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:10px;padding:10px 12px;color:#35524B;font-size:13px;line-height:1.6;"><b>Why balances feel doubtful:</b> payments made outside the app not updated, incorrect split, missing entries, unclear payment status, multiple expenses hard to track.</div>
    <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:10px;padding:10px 12px;color:#35524B;font-size:13px;line-height:1.6;"><b>What users want:</b> clear "who owes whom" breakdown, clear outstanding-balance summary, better tracking of external UPI/cash payments, better payment history visibility, easier reconciliation.</div>
  </div>
</div>
""", unsafe_allow_html=True)

st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)
st.markdown("""
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;">
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:12px;padding:14px 16px;">
    <div style="color:#127A63;font-size:13px;font-weight:800;margin-bottom:10px;">Representative anonymized quotes</div>
    <div style="display:grid;gap:10px;">
      <div style="background:#F8FCFB;border-left:4px solid #1CC29F;border-radius:8px;padding:10px 12px;color:#35524B;font-size:13px;line-height:1.6;">"Had a Diwali party... expenses were added... I was tagged on a different id and was completely unaware... later got to know."</div>
      <div style="background:#F8FCFB;border-left:4px solid #1CC29F;border-radius:8px;padding:10px 12px;color:#35524B;font-size:13px;line-height:1.6;">"Groceries bill, when some of the group members were lazy."</div>
      <div style="background:#F8FCFB;border-left:4px solid #1CC29F;border-radius:8px;padding:10px 12px;color:#35524B;font-size:13px;line-height:1.6;">"Everyone pay their part at a specific time frame and must not delay settling the payment."</div>
    </div>
  </div>
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:12px;padding:14px 16px;">
    <div style="color:#127A63;font-size:13px;font-weight:800;margin-bottom:10px;">Hypothesis check (directional, n=11)</div>
    <div style="display:grid;gap:10px;">
      <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:10px;padding:10px 12px;color:#35524B;font-size:13px;line-height:1.6;"><b>H1 (unsure split delays settling):</b> <span style="color:#127A63;font-weight:700;">Supported partially</span> - confusion/disagreement reported by 5/11; incorrect split/missing entries cited.</div>
      <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:10px;padding:10px 12px;color:#35524B;font-size:13px;line-height:1.6;"><b>H2 (paid outside but not recorded):</b> <span style="color:#127A63;font-weight:700;">Supported</span> - 6/11 reported paying outside and forgetting to update.</div>
      <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:10px;padding:10px 12px;color:#35524B;font-size:13px;line-height:1.6;"><b>H3 (small amounts/fatigue delay):</b> <span style="color:#9A6700;font-weight:700;">Mixed</span> - delays exist (8-15 days for 4/11), but reasons vary; needs interview validation.</div>
      <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:10px;padding:10px 12px;color:#35524B;font-size:13px;line-height:1.6;"><b>H4 (social awkwardness):</b> <span style="color:#5F7C76;font-weight:700;">Not directly measured</span> in survey; validate in interviews.</div>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)

st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)
st.markdown("""
<div style="background:#FFF9F2;border:1px solid #F2E2CC;border-radius:12px;padding:14px 16px;">
  <div style="color:#7A4A12;font-size:13px;font-weight:800;margin-bottom:8px;">Limitations / next steps</div>
  <div style="color:#5C452F;font-size:13px;line-height:1.7;">• Small sample (n=11), self-reported responses.<br/>
  • Add 5-6 interviews for deeper "why" and timeline evidence.<br/>
  • Avoid collecting any PII/payment details in future research.</div>
</div>
""", unsafe_allow_html=True)

st.markdown("""<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">Target segment</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">Define who this research is focused on and the scenario being explored.</div>
</div>""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
st.markdown("""<style>
.st-key-research_segment [data-baseweb="select"] > div,
.st-key-research_segment [role="group"] { border:1px solid #1CC29F !important; background:#FFFFFF !important; box-shadow:none !important; border-radius:10px !important; }
.st-key-research_segment [data-baseweb="select"] *,
.st-key-research_segment [data-baseweb="select"] span,
.st-key-research_segment [data-baseweb="select"] input,
.st-key-research_segment div { color:#1CC29F !important; -webkit-text-fill-color:#1CC29F !important; }
.st-key-research_segment svg { fill:#1CC29F !important; color:#1CC29F !important; }
.st-key-research_segment [role="group"]:focus-within { border-color:#1CC29F !important; box-shadow:0 0 0 1px #1CC29F !important; }
.st-key-research_scenario [data-testid="stTextAreaRootElement"] { border:1px solid #1CC29F !important; border-radius:10px !important; box-shadow:none !important; background:transparent !important; }
.st-key-research_scenario [data-testid="stTextAreaRootElement"] textarea { color:#1CC29F !important; -webkit-text-fill-color:#1CC29F !important; background:transparent !important; border:none !important; }
div[data-baseweb="popover"] > div, div[data-baseweb="menu"], [role="listbox"], div[data-baseweb="popover"] [role="listbox"], div[data-baseweb="popover"] ul { border:1px solid #1CC29F !important; border-radius:10px !important; }
div[data-baseweb="popover"] [role="option"], div[data-baseweb="popover"] [role="option"] *, [role="listbox"] [role="option"], [role="listbox"] [role="option"] * { color:#1CC29F !important; -webkit-text-fill-color:#1CC29F !important; background-color: transparent !important; background: transparent !important; background-image: none !important; }
[role="listbox"] [role="option"]:hover, [role="listbox"] [role="option"]:hover *, [role="listbox"] [role="option"][data-highlighted="true"], [role="listbox"] [role="option"][data-highlighted="true"] *, div[data-baseweb="popover"] [role="option"]:hover, div[data-baseweb="popover"] [role="option"]:hover *, div[data-baseweb="popover"] [role="option"][data-highlighted="true"], div[data-baseweb="popover"] [role="option"][data-highlighted="true"] * { background-color:#E8F8F2 !important; background:#E8F8F2 !important; background-image:none !important; color:#1CC29F !important; -webkit-text-fill-color:#1CC29F !important; }
div[data-baseweb="popover"] svg { fill:#1CC29F !important; color:#1CC29F !important; }
</style>""", unsafe_allow_html=True)
st.markdown("""<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:12px;padding:10px 14px 2px 14px;margin:2px 0 0 0;">
<div style="color:#127A63;font-size:13px;font-weight:800;margin-bottom:2px;">Chosen segment</div>
<div style="color:#5F7C76;font-size:12px;line-height:1.6;">Select the primary group context for this research.</div>
</div>""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
segment = st.selectbox("Chosen segment", ["Trip groups (friends, 3-8 people)", "Flatmates (2-5 people)", "Office colleagues", "Couples", "Families", "Other"], key="research_segment", label_visibility="collapsed")
st.markdown("""<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:12px;padding:10px 14px 2px 14px;margin:2px 0 0 0;">
<div style="color:#127A63;font-size:13px;font-weight:800;margin-bottom:2px;">Scenario in group-expense journey</div>
<div style="color:#5F7C76;font-size:12px;line-height:1.6;">Describe the situation/context being researched.</div>
</div>""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
scenario = st.text_area("Scenario in group-expense journey", "After a weekend trip, expenses are added during/after the trip but some participants delay settling their share because the split feels unclear or socially awkward to resolve.", key="research_scenario", label_visibility="collapsed")

st.markdown("""<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">Capture findings (paste/summarize)</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">Paste anonymized interview/survey notes to keep research evidence in one place.</div>
</div>""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
st.markdown("""<style>
.st-key-research_interviews [data-testid="stTextAreaRootElement"],
.st-key-research_survey [data-testid="stTextAreaRootElement"] { border:1px solid #1CC29F !important; border-radius:10px !important; box-shadow:none !important; background:transparent !important; }
.st-key-research_interviews [data-testid="stTextAreaRootElement"] textarea,
.st-key-research_survey [data-testid="stTextAreaRootElement"] textarea { color:#163B33 !important; -webkit-text-fill-color:#163B33 !important; background:transparent !important; border:none !important; }
.st-key-save_research_notes button, .st-key-clear_research_notes button, .st-key-reset_research_notes button { background:#1CC29F !important; color:#FFFFFF !important; border:1px solid #1CC29F !important; border-radius:10px !important; font-weight:700 !important; }
.st-key-save_research_notes button:hover, .st-key-clear_research_notes button:hover, .st-key-reset_research_notes button:hover { background:#17B08F !important; border-color:#17B08F !important; color:#FFFFFF !important; }
</style>""", unsafe_allow_html=True)
st.markdown("""<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:12px;padding:10px 14px 2px 14px;margin:2px 0 0 0;">
<div style="color:#127A63;font-size:13px;font-weight:800;margin-bottom:2px;">Interview synthesis (5-6 interviews)</div>
<div style="color:#5F7C76;font-size:12px;line-height:1.6;">Summarize anonymized interview notes, patterns, and quotes.</div>
</div>""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
interviews = st.text_area("Interview synthesis (5-6 interviews)", height=180, placeholder="Participant A (flatmate, slow settler): ...", key="research_interviews", label_visibility="collapsed")
st.markdown("""<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:12px;padding:10px 14px 2px 14px;margin:2px 0 0 0;">
<div style="color:#127A63;font-size:13px;font-weight:800;margin-bottom:2px;">Survey synthesis (optional)</div>
<div style="color:#5F7C76;font-size:12px;line-height:1.6;">Summarize survey patterns and notable responses (anonymized).</div>
</div>""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
survey = st.text_area("Survey synthesis (optional)", height=120, key="research_survey", label_visibility="collapsed")

def _reset_research_notes_defaults():
    st.session_state["research_segment"] = "Trip groups (friends, 3-8 people)"
    st.session_state["research_scenario"] = "After a weekend trip, expenses are added during/after the trip but some participants delay settling their share because the split feels unclear or socially awkward to resolve."
    st.session_state["research_interviews"] = ""
    st.session_state["research_survey"] = ""

col_save, col_clear, col_reset, _ = st.columns([1, 1, 1, 3])
with col_save:
    save_clicked = st.button("Save research notes", key="save_research_notes", use_container_width=True)
with col_clear:
    clear_clicked = st.button("Clear Save research notes", key="clear_research_notes", use_container_width=True)
with col_reset:
    st.button("Reset Save research notes", key="reset_research_notes", use_container_width=True, on_click=_reset_research_notes_defaults)

if save_clicked:
    from datetime import datetime
    st.session_state["research"] = {
        "saved_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "segment": segment,
        "scenario": scenario,
        "interviews": interviews,
        "survey": survey,
    }
    # keep compatibility with problem page
    existing = st.session_state.get("problem", {})
    existing.update({"segment": segment, "scenario": scenario, "interviews": interviews, "survey": survey})
    st.session_state["problem"] = existing
    st.success("Saved to session.")
if clear_clicked:
    st.session_state.pop("research", None)
    st.rerun()

if "research" in st.session_state:
    import html as _html
    r = st.session_state["research"]
    st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
    st.markdown(
        f"""<div style="background:#F8FCFB;border:1px solid #D7EFE7;border-radius:12px;padding:14px 16px;">
  <div style="color:#127A63;font-size:13px;font-weight:800;margin-bottom:8px;">Saved research notes (current session)</div>
  <div style="color:#5F7C76;font-size:12px;font-weight:700;margin-bottom:4px;">Saved at</div>
  <div style="color:#35524B;font-size:13px;margin-bottom:10px;">{_html.escape(str(r.get('saved_at','Not available')))}</div>
  <div style="color:#5F7C76;font-size:12px;font-weight:700;margin-bottom:4px;">Chosen segment</div>
  <div style="color:#163B33;font-size:14px;font-weight:600;margin-bottom:10px;">{_html.escape(str(r.get('segment','')))}</div>
  <div style="color:#5F7C76;font-size:12px;font-weight:700;margin-bottom:4px;">Scenario</div>
  <div style="color:#35524B;font-size:13px;line-height:1.6;white-space:pre-wrap;margin-bottom:10px;">{_html.escape(str(r.get('scenario','')))}</div>
  <div style="color:#5F7C76;font-size:12px;font-weight:700;margin-bottom:4px;">Interview synthesis</div>
  <div style="color:#35524B;font-size:13px;line-height:1.6;white-space:pre-wrap;margin-bottom:10px;">{_html.escape(str(r.get('interviews','')))}</div>
  <div style="color:#5F7C76;font-size:12px;font-weight:700;margin-bottom:4px;">Survey synthesis</div>
  <div style="color:#35524B;font-size:13px;line-height:1.6;white-space:pre-wrap;">{_html.escape(str(r.get('survey','')))}</div>
</div>""",
        unsafe_allow_html=True,
    )
    import pandas as _pd
    notes_csv = _pd.DataFrame([{
        "saved_at": r.get("saved_at", ""),
        "segment": r.get("segment", ""),
        "scenario": r.get("scenario", ""),
        "interviews": r.get("interviews", ""),
        "survey": r.get("survey", ""),
    }]).to_csv(index=False).encode("utf-8")
    notes_json = json.dumps(r, ensure_ascii=False, indent=2).encode("utf-8")
    csv_b64 = base64.b64encode(notes_csv).decode()
    json_b64 = base64.b64encode(notes_json).decode()
    st.markdown(f"""
<div style="display:flex;gap:10px;flex-wrap:wrap;margin:10px 0 6px 0;">
  <a download="saved_research_notes_current_session.csv" href="data:text/csv;base64,{csv_b64}" style="text-decoration:none;">
    <div style="display:inline-flex;align-items:center;gap:10px;background:#FFFFFF;color:#127A63;border:1px solid #BFE3D5;border-radius:10px;padding:10px 14px;font-size:13px;font-weight:700;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin:2px 0 10px 0;">
      <span style="display:inline-flex;align-items:center;justify-content:center;width:20px;height:20px;border-radius:6px;background:#EAF9F3;color:#127A63;font-size:12px;">&#8681;</span>
      <span>Download Saved research notes (current session) CSV</span>
      <span style="color:#5F7C76;font-size:11px;font-weight:600;">(.csv)</span>
    </div>
  </a>
  <a download="saved_research_notes_current_session.json" href="data:application/json;base64,{json_b64}" style="text-decoration:none;">
    <div style="display:inline-flex;align-items:center;gap:10px;background:#FFFFFF;color:#127A63;border:1px solid #BFE3D5;border-radius:10px;padding:10px 14px;font-size:13px;font-weight:700;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin:2px 0 10px 0;">
      <span style="display:inline-flex;align-items:center;justify-content:center;width:20px;height:20px;border-radius:6px;background:#EAF9F3;color:#127A63;font-size:12px;">&#8681;</span>
      <span>Download Saved research notes (current session) JSON</span>
      <span style="color:#5F7C76;font-size:11px;font-weight:600;">(.json)</span>
    </div>
  </a>
</div>
""", unsafe_allow_html=True)
