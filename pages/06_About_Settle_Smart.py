import base64
from pathlib import Path

import streamlit as st

_icon = Path(__file__).resolve().parents[1] / "assets" / "About Settle Smart_ Trust, Community, Togetherness.png"
if _icon.exists():
    _b64 = base64.b64encode(_icon.read_bytes()).decode()
    st.markdown(
        f"""
<div style="display:flex;align-items:center;gap:10px;margin-bottom:0;">
  <img src="data:image/png;base64,{_b64}" alt="About Settle Smart icon" style="width:56px;height:56px;object-fit:contain;" />
  <h1 style="color:#1CC29F;margin:0;">About Settle Smart</h1>
</div>
""",
        unsafe_allow_html=True,
    )
else:
    st.markdown('<h1 style="color:#1CC29F;">About Settle Smart</h1>', unsafe_allow_html=True)
st.caption("Product overview for the AI-native MVP - before you open the interactive Settle Smart page")

from pathlib import Path as _Path
_ss_dir = _Path(__file__).resolve().parents[1] / "assets" / "Settle Smart Mobile Version Images_2026" / "from_google"
_ss_imgs = [
    ("Home Dashboard", _ss_dir / "01_Home_Dashboard_correct.png"),
    ("Add Expense Information", _ss_dir / "02_Add_Expense_Information_correct.png"),
    ("AI Expense Analysis", _ss_dir / "03_AI_Expense_Analysis_correct.png"),
    ("Settlement Summary", _ss_dir / "04_Settlement_Summary_correct.png"),
]
import base64 as _b64
_ss_cols = st.columns(4)
for _col, (_label, _img_path) in zip(_ss_cols, _ss_imgs):
    with _col:
        if _img_path.exists():
            try:
                _img_b64 = _b64.b64encode(_img_path.read_bytes()).decode()
                _ext = _img_path.suffix.lower().lstrip('.')
                _mime = "image/jpeg" if _ext in ("jpg","jpeg") else "image/png"
                st.markdown(
                    f"""
<div style="background:#FFFFFF;padding:8px;border-radius:8px;">
  <img src="data:{_mime};base64,{_img_b64}" alt="{_label}" style="width:100%;display:block;background:#FFFFFF;border-radius:4px;" />
  <div style="color:#5F7C76;font-size:12px;line-height:1.5;margin-top:8px;text-align:center;background:#FFFFFF;">{_label}</div>
</div>
""",
                    unsafe_allow_html=True,
                )
            except Exception:
                st.caption(f"{_label} (image could not be loaded)")
        else:
            st.caption(f"{_label} (image not found)")

st.markdown('<h2 style="color:#1CC29F;margin-bottom:10px;">What is Settle Smart?</h2>', unsafe_allow_html=True)
st.markdown(
    '''
<div style="background:#F3FBF8;border:1px solid #D7EFE7;border-radius:16px;padding:18px 20px;margin:0 0 14px 0;">
  <div style="font-size:18px;font-weight:700;color:#127A63;margin-bottom:8px;">AI-native, user-side settlement clarity for Splitwise (India)</div>
  <div style="color:#2F5E57;font-size:15px;line-height:1.7;">
    <strong>Settle Smart</strong> helps a user understand a shared expense and make a personal plan to fully settle it within <strong>7 days of being added</strong>.
    It works on the messy reality around the ledger: unclear splits, unrecorded outside payments, disputed items, and missing confirmations.
  </div>
</div>
''',
    unsafe_allow_html=True,
)

c1, c2 = st.columns(2)
with c1:
    st.markdown(
        '''
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:16px;min-height:260px;">
  <div style="display:flex;align-items:center;gap:10px;margin-bottom:10px;">
    <div style="width:30px;height:30px;border-radius:10px;background:#E8F8F2;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;flex:0 0 auto;">
      <svg width="15" height="15" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M9 12l2 2 4-5" stroke="#127A63" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><circle cx="12" cy="12" r="9" stroke="#127A63" stroke-width="2"/></svg>
    </div>
    <div style="font-weight:700;color:#1CC29F;font-size:16px;">What it does</div>
  </div>
  <div style="color:#2F5E57;line-height:1.8;font-size:14px;">
    Takes user-provided expense details (and optional messy notes), then uses AI to:
    <ul style="margin:8px 0 0 18px;padding:0;">
      <li>Summarize the expense in plain language</li>
      <li>Check splits/math and flag ambiguities</li>
      <li>Show what is settled vs. unclear</li>
      <li>Suggest user-only next actions and a 7-day checklist</li>
      <li>Draft optional clarification messages the user can manually copy</li>
    </ul>
  </div>
</div>
''',
        unsafe_allow_html=True,
    )
with c2:
    st.markdown(
        '''
<div style="background:#FFF8F7;border:1px solid #F2D7D5;border-radius:14px;padding:16px;min-height:260px;">
  <div style="display:flex;align-items:center;gap:10px;margin-bottom:10px;">
    <div style="width:30px;height:30px;border-radius:10px;background:#FDECEC;border:1px solid #F2D7D5;display:flex;align-items:center;justify-content:center;flex:0 0 auto;">
      <svg width="15" height="15" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><circle cx="12" cy="12" r="9" stroke="#8A1F1F" stroke-width="2"/><path d="M8 8l8 8M16 8l-8 8" stroke="#8A1F1F" stroke-width="2" stroke-linecap="round"/></svg>
    </div>
    <div style="font-weight:700;color:#8A1F1F;font-size:16px;">What it does not do</div>
  </div>
  <div style="color:#6B3A3A;line-height:1.8;font-size:14px;">
    <ul style="margin:8px 0 0 18px;padding:0;">
      <li>Does <strong>not</strong> move money</li>
      <li>Does <strong>not</strong> hold payment credentials</li>
      <li>Does <strong>not</strong> contact anyone</li>
      <li>Does <strong>not</strong> send reminders or nudges</li>
      <li>Does <strong>not</strong> change UPI/payment flows</li>
      <li>Nothing is sent automatically - the user decides</li>
    </ul>
  </div>
</div>
''',
        unsafe_allow_html=True,
    )

st.markdown('<h2 style="color:#1CC29F;margin-bottom:10px;">Business metric this MVP targets</h2>', unsafe_allow_html=True)
st.markdown(
    '''
<div style="background:linear-gradient(135deg,#1CC29F 0%,#17A887 100%);color:#FFFFFF;border-radius:16px;padding:18px 20px;margin:0 0 14px 0;box-shadow:0 2px 10px rgba(28,194,159,0.18);">
  <div style="display:flex;align-items:center;gap:12px;margin-bottom:10px;">
    <div style="width:40px;height:40px;border-radius:12px;background:rgba(255,255,255,0.18);border:1px solid rgba(255,255,255,0.28);display:flex;align-items:center;justify-content:center;flex:0 0 auto;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><circle cx="12" cy="12" r="8" stroke="#FFFFFF" stroke-width="2"/><circle cx="12" cy="12" r="4" stroke="#FFFFFF" stroke-width="2"/><circle cx="12" cy="12" r="1.5" fill="#FFFFFF"/></svg>
    </div>
    <div style="font-size:12px;font-weight:700;letter-spacing:0.04em;opacity:0.95;">NORTH STAR METRIC</div>
  </div>
  <div style="font-size:24px;font-weight:800;line-height:1.3;">Increase % of shared expenses fully settled within 7 days of being added.</div>
  <div style="margin-top:8px;font-size:14px;opacity:0.95;">Focus: faster closure of shared expenses (not just adding expenses or tracking balances).</div>
</div>
''',
    unsafe_allow_html=True,
)

m1, m2, m3 = st.columns(3)
with m1:
    st.markdown(
        '''
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:16px;min-height:220px;">
  <div style="display:flex;align-items:center;gap:8px;margin-bottom:8px;"><div style="width:28px;height:28px;border-radius:8px;background:#E8F8F2;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;flex:0 0 auto;"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M12 3v18M7 7c0-1.7 2.2-3 5-3s5 1.3 5 3-2.2 3-5 3-5 1.3-5 3 2.2 3 5 3 5-1.3 5-3" stroke="#127A63" stroke-width="2" stroke-linecap="round"/></svg></div><div style="font-weight:700;color:#127A63;">Why this metric</div></div>
  <div style="color:#2F5E57;font-size:14px;line-height:1.7;">
    <ul style="margin:0 0 0 18px;padding:0;">
      <li>Shared expenses stay unresolved due to unclear splits, missing confirmations, or unrecorded outside payments.</li>
      <li>A 7-day window creates a clear, measurable target for reducing settlement friction.</li>
    </ul>
  </div>
</div>
''',
        unsafe_allow_html=True,
    )
with m2:
    st.markdown(
        '''
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:16px;min-height:220px;">
  <div style="display:flex;align-items:center;gap:8px;margin-bottom:8px;"><div style="width:28px;height:28px;border-radius:8px;background:#E8F8F2;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;flex:0 0 auto;"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M9 12l2 2 4-5" stroke="#127A63" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><circle cx="12" cy="12" r="9" stroke="#127A63" stroke-width="2"/></svg></div><div style="font-weight:700;color:#127A63;">What "fully settled" means</div></div>
  <div style="color:#2F5E57;font-size:14px;line-height:1.7;">
    <ul style="margin:0 0 0 18px;padding:0;">
      <li>Amount is understood and split correctly.</li>
      <li>Required payments/records are confirmed by the user.</li>
      <li>No blocking ambiguity remains (mismatch, missing confirmation, dispute, or unrecorded outside payment).</li>
    </ul>
  </div>
</div>
''',
        unsafe_allow_html=True,
    )
with m3:
    st.markdown(
        '''
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:16px;min-height:220px;">
  <div style="display:flex;align-items:center;gap:8px;margin-bottom:8px;"><div style="width:28px;height:28px;border-radius:8px;background:#E8F8F2;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;flex:0 0 auto;"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M13 3L4 14h7l-1 7 9-11h-7l1-7Z" stroke="#127A63" stroke-width="2" stroke-linejoin="round"/></svg></div><div style="font-weight:700;color:#127A63;">How Settle Smart influences it</div></div>
  <div style="color:#2F5E57;font-size:14px;line-height:1.7;">
    <ul style="margin:0 0 0 18px;padding:0;">
      <li>Surfaces blockers early (ambiguity flags + trust checks).</li>
      <li>Converts confusion into a clear user-side next-step plan.</li>
      <li>Provides a 7-day personal checklist to move from <strong>unclear</strong> to <strong>ready to settle</strong>.</li>
    </ul>
  </div>
</div>
''',
        unsafe_allow_html=True,
    )

st.markdown(
    '''
<div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:16px;margin-top:14px;">
  <div style="font-weight:700;color:#127A63;margin-bottom:8px;">Leading indicators to watch</div>
  <div style="display:flex;flex-wrap:wrap;gap:8px;">
    <span style="background:#E8F8F2;color:#127A63;border:1px solid #CFEFE5;border-radius:999px;padding:6px 10px;font-size:13px;">% expenses with clear status</span>
    <span style="background:#E8F8F2;color:#127A63;border:1px solid #CFEFE5;border-radius:999px;padding:6px 10px;font-size:13px;">% analyzed expenses with blockers identified</span>
    <span style="background:#E8F8F2;color:#127A63;border:1px solid #CFEFE5;border-radius:999px;padding:6px 10px;font-size:13px;">% blocked expenses clarified/record updated</span>
    <span style="background:#E8F8F2;color:#127A63;border:1px solid #CFEFE5;border-radius:999px;padding:6px 10px;font-size:13px;">Median time to "ready to settle"</span>
  </div>
</div>
''',
    unsafe_allow_html=True,
)

st.markdown('<h2 style="color:#1CC29F;margin-bottom:10px;">Who this is for</h2>', unsafe_allow_html=True)
who = [
    ("Splitwise users in India", "Managing shared expenses across trips, flats, food orders, events, or office groups.", '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M16 11a3 3 0 1 0-3-3 3 3 0 0 0 3 3ZM8 11a3 3 0 1 0-3-3 3 3 0 0 0 3 3Zm0 2c-2.67 0-8 1.34-8 4v1h10v-1c0-1.1.45-2.1 1.2-2.9C9.9 13.4 8.9 13 8 13Zm8 0c-.9 0-1.9.4-3.2 1.1.75.8 1.2 1.8 1.2 2.9v1h10v-1c0-2.66-5.33-4-8-4Z" fill="#127A63"/></svg>'),
    ("The person who paid or tracks it", "Wants to know whether an expense can actually be marked settled - with clear reasons.", '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M9 5H7a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-1M9 5a2 2 0 0 0 2 2h2a2 2 0 0 0 2-2M9 5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2" stroke="#127A63" stroke-width="2" stroke-linecap="round"/><path d="M9 12l2 2 4-4" stroke="#127A63" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'),
    ("Users stuck before settlement", "Split, payment record, or context is unclear (missing confirmation, dispute, or outside UPI paid but not recorded).", '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><circle cx="12" cy="12" r="9" stroke="#127A63" stroke-width="2"/><path d="M12 7v5l3 3" stroke="#127A63" stroke-width="2" stroke-linecap="round"/></svg>'),
    ("Flatmates / roommates", "Handling recurring shared bills where small mismatches and missed records pile up over time.", '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M3 10.5 12 3l9 7.5V21H3V10.5Z" stroke="#127A63" stroke-width="2" stroke-linejoin="round"/><path d="M9 21v-6h6v6" stroke="#127A63" stroke-width="2"/></svg>'),
    ("Trip / event organizers", "Dealing with messy group expenses, exclusions (e.g., someone did not take a cab), and partial payments.", '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M3 7h18l-2 12H5L3 7Z" stroke="#127A63" stroke-width="2" stroke-linejoin="round"/><path d="M8 7V5a4 4 0 0 1 8 0v2" stroke="#127A63" stroke-width="2" stroke-linecap="round"/></svg>'),
    ("People who want clarity without awkwardness", "Need a personal next-step plan and draft text you can copy manually - without nudges, reminders, or payment automation.", '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v10Z" stroke="#127A63" stroke-width="2" stroke-linejoin="round"/></svg>'),
    ("Office lunch / team outing planners", "Managing quick group bills where one person pays first and settlement gets delayed.", '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 7V3m8 4V3M4 11h16M5 5h14a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2Z" stroke="#127A63" stroke-width="2" stroke-linecap="round"/></svg>'),
    ("Users juggling UPI, cash, and app records", "Need one clear view when some payments happened outside the app and records don’t match.", '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M7 7h14l-4-4M17 17H3l4 4" stroke="#127A63" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'),
    ("Users who want a safe next step before closing", "Want to confirm assumptions and take the right user-only action before marking an expense settled.", '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M12 3l7 3v5c0 5-3 7.5-7 9-4-1.5-7-4-7-9V6l7-3Z" stroke="#127A63" stroke-width="2" stroke-linejoin="round"/><path d="m9 12 2 2 4-5" stroke="#127A63" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'),
    ("People handling partial repayments", "Need clarity when someone has paid only part of their share and the balance is still confusing.", '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M12 3v18M7 8c0-1.7 2.2-3 5-3s5 1.3 5 3-2.2 3-5 3-5 1.3-5 3 2.2 3 5 3 5-1.3 5-3" stroke="#127A63" stroke-width="2" stroke-linecap="round"/></svg>'),
    ("Users returning to an old group expense", "Want to quickly understand what happened and what is still pending days after the expense was added.", '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M3 12a9 9 0 1 0 3-6.7" stroke="#127A63" stroke-width="2" stroke-linecap="round"/><path d="M3 4v5h5" stroke="#127A63" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M12 7v5l3 3" stroke="#127A63" stroke-width="2" stroke-linecap="round"/></svg>'),
    ("Users who prefer private, low-pressure closure", "Want help deciding their own next step without the app nudging or messaging anyone else.", '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M12 3 5 6v5c0 5 3.5 7.5 7 9 3.5-1.5 7-4 7-9V6l-7-3Z" stroke="#127A63" stroke-width="2" stroke-linejoin="round"/><path d="M9 12h6" stroke="#127A63" stroke-width="2" stroke-linecap="round"/></svg>'),
]
rows = [who[:3], who[3:6], who[6:9], who[9:]]
for row in rows:
    cols = st.columns(3)
    for col, (title, desc, icon) in zip(cols, row):
        with col:
            st.markdown(
                f'''
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:16px;min-height:150px;margin-bottom:12px;">
  <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:10px;">
    <div style="display:inline-block;background:#E8F8F2;color:#127A63;border:1px solid #CFEFE5;border-radius:999px;padding:4px 10px;font-size:11px;font-weight:700;">FOR</div>
    <div style="width:28px;height:28px;border-radius:8px;background:#E8F8F2;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;flex:0 0 auto;">{icon}</div>
  </div>
  <div style="font-weight:700;color:#127A63;margin-bottom:6px;font-size:15px;line-height:1.4;">{title}</div>
  <div style="color:#2F5E57;font-size:13px;line-height:1.7;">{desc}</div>
</div>
''',
                unsafe_allow_html=True,
            )

st.markdown('<h2 style="color:#1CC29F;margin-bottom:10px;">How Settle Smart Works?</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#2F5E57;font-size:15px;margin-bottom:14px;">Settle Smart turns one messy shared expense into a clear, user-verified settlement plan. Here is the step-by-step flow:</div>', unsafe_allow_html=True)

steps = [
    {
        "n": "1",
        "title": "Add the expense context",
        "you_do": "Enter one shared expense details (group type, description, total, who paid, participants/shares, paid/recorded status, days since added, goal) and optionally paste messy notes using role labels only (Me / Friend A / Friend B).",
        "app_does": "Accepts the user-provided input in a structured form and prepares it for AI parsing/validation (without asking for sensitive payment/personal data).",
        "output": "A clean, structured expense context ready for analysis.",
        "body": "Examples of useful context: who was excluded from an item, who paid outside UPI but was not recorded, which part is disputed, or what was already confirmed. <strong>Privacy rule:</strong> do not enter UPI IDs, bank details, screenshots, phone numbers, or real names.",
        "tip": "<strong>Tip:</strong> Add just enough context to explain what is unclear (e.g., \"Friend C did not take cab\", \"Friend A paid outside app but not recorded\").",
        "why": "<strong>Why this matters:</strong> Most settlement delays start with missing or messy context. Capturing it early prevents confusion later.",
        "out": "A clean, structured input the AI can check - even when the real-world context is messy or incomplete.",
    },
    {
        "n": "2",
        "title": "AI parses and validates the details",
        "you_do": "Submit the expense for analysis.",
        "app_does": "Settle Smart's analysis logic reads the expense and notes, checks arithmetic/consistency (shares vs total, participant count), detects missing confirmations/unrecorded outside payments/disputed items, separates facts from assumptions, and flags contradictions without guessing.",
        "output": "A validated understanding of what is clear, missing, contradictory, or blocking settlement.",
        "body": "Important: if key information is missing, Settle Smart does not guess. It flags the gap and asks for user-side verification.",
        "tip": "<strong>Example checks:</strong> shares sum to Rs. 4,800 but total is Rs. 5,000; participant count mismatch; payment marked settled but confirmation is missing.",
        "why": "<strong>Why this matters:</strong> Hidden math/trust issues are what keep expenses \"pending\" for days. Catching them early reduces back-and-forth.",
        "out": "Early detection of math issues, missing confirmations, trust gaps, contradictions, and exactly what needs review before settlement.",
    },
    {
        "n": "3",
        "title": "Settle Smart generates a structured plan",
        "you_do": "Review the plan, ambiguity flags, and trust checks.",
        "app_does": "Generates a plain-language summary, balance/split view, ambiguity flags, trust checks, missing-info questions, labeled safe assumptions, user-only next actions, a 7-day personal checklist, and optional draft message text you can copy manually.",
        "output": "A practical user-side settlement plan (what is clear now, what blocks settlement, and what to do next).",
        "body": "The plan is designed for action: what is clear now, what is blocking settlement, what you should verify, and what you can do next (without contacting anyone automatically).",
        "tip": "<strong>Example output:</strong> \"Cannot mark settled yet - Rs. 200 mismatch\" + a checklist to verify receipt, fix split, and confirm records within 7 days.",
        "why": "<strong>Why this matters:</strong> A clear plan reduces decision fatigue and makes the next step obvious, which helps close expenses within 7 days.",
        "out": "A practical, user-side plan to move the expense from unclear to ready to settle within 7 days.",
    },
    {
        "n": "4",
        "title": "You review, decide, and take action",
        "you_do": "Verify facts (receipt/split/records), update details, choose next actions, and manually copy any draft text only if you want to.",
        "app_does": "Keeps actions user-only: no money movement, no reminders/nudges, no contacting anyone, no UPI/payment changes. Supports manual status updates in the prototype (reviewed / settled) after user confirmation.",
        "output": "A user-confirmed closure path (or a clear blocked/needs-review status) with next steps.",
        "body": "You stay in control: no money is moved, no one is contacted, and no payment/UPI flow is changed by the app. You can review the case, update details, and mark it as reviewed or settled in the prototype based on your own confirmation.",
        "tip": "<strong>Example action:</strong> correct the split, update the record after checking the outside UPI payment, then manually copy a clarification draft if needed.",
        "why": "<strong>Why this matters:</strong> User control preserves trust, while clear next actions help resolve blockers without awkward nudges.",
        "out": "You stay in control while closing settlement blockers faster and with less awkward back-and-forth.",
    },
]

for s_ in steps:
    st.markdown(
        f'''
<div style="display:flex;gap:14px;align-items:flex-start;background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:16px;margin-bottom:12px;">
  <div style="width:34px;height:34px;min-width:34px;border-radius:999px;background:#1CC29F;color:#fff;display:flex;align-items:center;justify-content:center;font-weight:800;">{s_["n"]}</div>
  <div style="flex:1;">
    <div style="font-weight:700;color:#127A63;font-size:16px;margin-bottom:10px;">Step {s_["n"]}: {s_["title"]}</div>
    <div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin-bottom:10px;">
      <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:10px;padding:10px 12px;">
        <div style="font-size:12px;font-weight:700;color:#1CC29F;margin-bottom:4px;">WHAT YOU DO</div>
        <div style="color:#2F5E57;font-size:13px;line-height:1.6;">{s_["you_do"]}</div>
      </div>
      <div style="background:#F7FAFF;border:1px solid #D7E5F2;border-radius:10px;padding:10px 12px;">
        <div style="font-size:12px;font-weight:700;color:#3A6EA5;margin-bottom:4px;">WHAT THE APP DOES</div>
        <div style="color:#35516B;font-size:13px;line-height:1.6;">{s_["app_does"]}</div>
      </div>
      <div style="background:#F3FBF8;border:1px solid #D7EFE7;border-radius:10px;padding:10px 12px;">
        <div style="font-size:12px;font-weight:700;color:#127A63;margin-bottom:4px;">OUTPUT</div>
        <div style="color:#2F5E57;font-size:13px;line-height:1.6;">{s_["output"]}</div>
      </div>
    </div>
    <div style="color:#2F5E57;font-size:14px;line-height:1.7;margin-bottom:10px;">{s_["body"]}</div>
    <div style="background:#FFFDF3;border:1px solid #F1E7B8;border-radius:10px;padding:10px 12px;color:#6A5A1F;font-size:13px;line-height:1.6;margin-bottom:10px;">{s_["tip"]}</div>
    <div style="background:#F7FAFF;border:1px solid #D7E5F2;border-radius:10px;padding:10px 12px;color:#35516B;font-size:13px;line-height:1.6;margin-bottom:10px;">{s_["why"]}</div>
    <div style="background:#F3FBF8;border:1px solid #D7EFE7;border-radius:10px;padding:10px 12px;color:#127A63;font-size:13px;line-height:1.6;"><strong>What you get:</strong> {s_["out"]}</div>
  </div>
</div>
''',
        unsafe_allow_html=True,
    )

st.markdown(
    '''
<div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:16px;margin-top:2px;">
  <div style="font-weight:700;color:#127A63;margin-bottom:10px;">At a glance</div>
  <div style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;">
    <div style="background:#FFFFFF;border:1px solid #E3F2EE;border-radius:10px;padding:12px;"><div style="font-weight:700;color:#1CC29F;font-size:12px;margin-bottom:4px;">INPUT</div><div style="color:#2F5E57;font-size:13px;line-height:1.6;">One shared expense + optional messy context (role labels only).</div></div>
    <div style="background:#FFFFFF;border:1px solid #E3F2EE;border-radius:10px;padding:12px;"><div style="font-weight:700;color:#1CC29F;font-size:12px;margin-bottom:4px;">AI JOB</div><div style="color:#2F5E57;font-size:13px;line-height:1.6;">Parse, validate, flag ambiguity, and structure the situation.</div></div>
    <div style="background:#FFFFFF;border:1px solid #E3F2EE;border-radius:10px;padding:12px;"><div style="font-weight:700;color:#1CC29F;font-size:12px;margin-bottom:4px;">OUTPUT</div><div style="color:#2F5E57;font-size:13px;line-height:1.6;">A personal settlement plan (summary, checks, next actions, 7-day checklist, draft text to copy manually).</div></div>
    <div style="background:#FFFFFF;border:1px solid #E3F2EE;border-radius:10px;padding:12px;"><div style="font-weight:700;color:#1CC29F;font-size:12px;margin-bottom:4px;">USER CONTROL</div><div style="color:#2F5E57;font-size:13px;line-height:1.6;">You review and decide; no money movement or auto-contact.</div></div>
  </div>
</div>
''',
    unsafe_allow_html=True,
)

st.markdown('<h3 style="color:#127A63;margin-top:18px;margin-bottom:8px;">How a Typical Settle Smart Flow Works</h3>', unsafe_allow_html=True)
st.markdown(
    '''
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px;margin-bottom:12px;">
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="display:flex;align-items:center;gap:10px;margin-bottom:8px;">
      <div style="min-width:30px;height:30px;border-radius:9px;background:#E8F8F2;border:1px solid #D7EFE7;color:#127A63;font-weight:800;display:flex;align-items:center;justify-content:center;">1</div>
      <div style="font-weight:800;color:#127A63;font-size:14px;">See the blocker</div>
    </div>
    <div style="color:#2F5E57;font-size:13px;line-height:1.75;">
      <strong>User sees:</strong> after running a demo case (or adding an expense), the unresolved expense, pending amount, days since added, and the top blocker.<br>
      <strong>Typical blockers:</strong> split confusion, amount mismatch, missing confirmation, or paid-outside-but-not-recorded.<br>
      <strong>Why it matters:</strong> the user starts with one clear problem instead of scanning the whole group.
    </div>
  </div>
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="display:flex;align-items:center;gap:10px;margin-bottom:8px;">
      <div style="min-width:30px;height:30px;border-radius:9px;background:#E8F8F2;border:1px solid #D7EFE7;color:#127A63;font-weight:800;display:flex;align-items:center;justify-content:center;">2</div>
      <div style="font-weight:800;color:#127A63;font-size:14px;">Add expense details</div>
    </div>
    <div style="color:#2F5E57;font-size:13px;line-height:1.75;">
      <strong>User enters:</strong> group type, description, total, who paid, participants/shares, paid/recorded status, days since added, and goal.<br>
      <strong>Optional context:</strong> messy notes in plain language (role labels only: Me / Friend A / Friend B).<br>
      <strong>Boundary:</strong> no UPI IDs, bank details, screenshots, phone numbers, or real names.
    </div>
  </div>
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="display:flex;align-items:center;gap:10px;margin-bottom:8px;">
      <div style="min-width:30px;height:30px;border-radius:9px;background:#E8F8F2;border:1px solid #D7EFE7;color:#127A63;font-weight:800;display:flex;align-items:center;justify-content:center;">3</div>
      <div style="font-weight:800;color:#127A63;font-size:14px;">Review AI analysis</div>
    </div>
    <div style="color:#2F5E57;font-size:13px;line-height:1.75;">
      <strong>AI does:</strong> structures the case, checks the math, flags missing/unclear details, and suggests a user-only next action.<br>
      <strong>User sees:</strong> plain-language summary, confidence, assumptions, and what needs verification.<br>
      <strong>User control:</strong> AI does not guess missing facts; the user reviews before acting.
    </div>
  </div>
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="display:flex;align-items:center;gap:10px;margin-bottom:8px;">
      <div style="min-width:30px;height:30px;border-radius:9px;background:#E8F8F2;border:1px solid #D7EFE7;color:#127A63;font-weight:800;display:flex;align-items:center;justify-content:center;">4</div>
      <div style="font-weight:800;color:#127A63;font-size:14px;">Get a settlement summary</div>
    </div>
    <div style="color:#2F5E57;font-size:13px;line-height:1.75;">
      <strong>User gets:</strong> a clear summary, 7-day checklist, and optional draft message text to copy manually.<br>
      <strong>User decides:</strong> edit the record, mark reviewed, mark as settled (after confirmation), or do nothing.<br>
      <strong>Boundary:</strong> no auto-send, no nudges, no payment action, no contacting others.
    </div>
  </div>
</div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px;margin-bottom:10px;">
  <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:14px;">
    <div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">What the user puts in</div>
    <div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">One expense case + optional messy context. Only what the user chooses to share.</div>
  </div>
  <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:14px;">
    <div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">What Settle Smart returns</div>
    <div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Structured case, blocker, next action, 7-day plan, and draft message text you can copy manually (if useful).</div>
  </div>
  <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:14px;">
    <div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">What stays with the user</div>
    <div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Final judgment, record edits, whether to message anyone, and whether to mark settled.</div>
  </div>
</div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px;margin-bottom:10px;">
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;">
    <div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Example (30-second flow)</div>
    <div style="color:#2F5E57;font-size:12.5px;line-height:1.75;">
      <strong>Input:</strong> "Dinner Rs 1,200, I paid, split with Friend A/B, maybe paid outside."<br>
      <strong>AI finds:</strong> record says pending but note suggests outside payment - confirmation gap.<br>
      <strong>Next step:</strong> check whether it was recorded in Splitwise; then mark reviewed or settled (after confirmation).
    </div>
  </div>
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;">
    <div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Second example (mismatch case)</div>
    <div style="color:#2F5E57;font-size:12.5px;line-height:1.75;">
      <strong>Input:</strong> "Trip cab Rs 900, split 3 ways, but total entered as Rs 600."<br>
      <strong>AI finds:</strong> amount mismatch and unclear per-person share.<br>
      <strong>Next step:</strong> correct the amount/split, then confirm the pending balance before settling.
    </div>
  </div>
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;">
    <div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Common outcomes</div>
    <div style="color:#2F5E57;font-size:12.5px;line-height:1.75;">
      • Clarify the split before asking anyone.<br>
      • Fix a wrong amount/payer/participant record.<br>
      • Confirm an outside payment was actually recorded.<br>
      • Mark the case as reviewed, or mark settled after confirmation.
    </div>
  </div>
</div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px;margin-bottom:10px;">
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;">
    <div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Before vs after Settle Smart</div>
    <div style="color:#2F5E57;font-size:12.5px;line-height:1.75;">
      <strong>Before:</strong> "I think this was settled, but I'm not sure."<br>
      <strong>After:</strong> "I know what's pending, what's unclear, and the next safe step to close it."
    </div>
  </div>
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;">
    <div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Day 0 -> Day 7 mini timeline</div>
    <div style="color:#2F5E57;font-size:12.5px;line-height:1.75;">
      <strong>Day 0-1:</strong> add/spot the case.<br>
      <strong>Day 2-3:</strong> clarify split/mismatch.<br>
      <strong>Day 4-6:</strong> confirm record/payment status.<br>
      <strong>Day 7:</strong> close with confidence (settled or clearly resolved).
    </div>
  </div>
  <div style="background:#FFF8F7;border:1px solid #F2D7D5;border-radius:14px;padding:14px;">
    <div style="font-weight:800;color:#A03A3A;font-size:13px;margin-bottom:6px;">Not for this (in this flow)</div>
    <div style="color:#6A4A4A;font-size:12.5px;line-height:1.75;">
      No sending reminders, no contacting people, no collecting money, no UPI/payment actions, and no auto-marking as settled without user confirmation.
    </div>
  </div>
</div>
<div style="background:#F7FCFA;border:1px dashed #BFE8D8;border-radius:12px;padding:12px 14px;color:#4F6F69;font-size:12.5px;line-height:1.7;margin-bottom:10px;">
  <span style="font-weight:700;color:#127A63;">Typical outcome:</span> the user moves from "I'm not sure this is settled" to a clear, confidence-backed next step - without auto-contact, nudges, or payment actions.
</div>
''',
    unsafe_allow_html=True,
)

st.markdown('<h3 style="color:#127A63;margin-top:18px;margin-bottom:8px;">How Settle Smart works end-to-end</h3>', unsafe_allow_html=True)
st.markdown(
    '''
<div style="display:grid;gap:12px;margin-bottom:6px;">
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="display:flex;gap:12px;align-items:flex-start;">
      <div style="min-width:34px;height:34px;border-radius:10px;background:#E8F8F2;border:1px solid #D7EFE7;color:#127A63;font-weight:800;display:flex;align-items:center;justify-content:center;">1</div>
      <div style="flex:1;">
        <div style="font-weight:800;color:#127A63;font-size:15px;margin-bottom:6px;">User adds one expense</div>
        <div style="color:#2F5E57;font-size:13px;line-height:1.75;">• Enters structured fields (group type, description, total, who paid, participants/shares, paid/recorded status, days since added, goal).<br>• Optionally pastes messy notes using role labels only (Me / Friend A / Friend B).</div>
      </div>
    </div>
  </div>
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="display:flex;gap:12px;align-items:flex-start;">
      <div style="min-width:34px;height:34px;border-radius:10px;background:#E8F8F2;border:1px solid #D7EFE7;color:#127A63;font-weight:800;display:flex;align-items:center;justify-content:center;">2</div>
      <div style="flex:1;">
        <div style="font-weight:800;color:#127A63;font-size:15px;margin-bottom:6px;">App prepares and validates the input</div>
        <div style="color:#2F5E57;font-size:13px;line-height:1.75;">• Checks share-total math and participant-count consistency.<br>• Detects missing confirmations, disputed items, and unrecorded outside payments.<br>• Separates confirmed facts from assumptions and flags contradictions (no guessing).</div>
      </div>
    </div>
  </div>
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="display:flex;gap:12px;align-items:flex-start;">
      <div style="min-width:34px;height:34px;border-radius:10px;background:#E8F8F2;border:1px solid #D7EFE7;color:#127A63;font-weight:800;display:flex;align-items:center;justify-content:center;">3</div>
      <div style="flex:1;">
        <div style="font-weight:800;color:#127A63;font-size:15px;margin-bottom:6px;">AI generates a structured settlement plan</div>
        <div style="color:#2F5E57;font-size:13px;line-height:1.75;">• Plain-language summary of what is settled vs unclear.<br>• Balance/split view, ambiguity flags, trust checks, and missing-info questions.<br>• User-only next actions, a 7-day personal checklist, and optional manual-copy drafts.</div>
      </div>
    </div>
  </div>
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="display:flex;gap:12px;align-items:flex-start;">
      <div style="min-width:34px;height:34px;border-radius:10px;background:#E8F8F2;border:1px solid #D7EFE7;color:#127A63;font-weight:800;display:flex;align-items:center;justify-content:center;">4</div>
      <div style="flex:1;">
        <div style="font-weight:800;color:#127A63;font-size:15px;margin-bottom:6px;">User reviews and takes action (user-only)</div>
        <div style="color:#2F5E57;font-size:13px;line-height:1.75;">• Verifies receipt/split/records and corrects details if needed.<br>• Updates status (needs review / clarified / record updated / settled) based on confirmation.<br>• Manually copies a draft message only if they choose to (nothing is auto-sent).</div>
      </div>
    </div>
  </div>
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="display:flex;gap:12px;align-items:flex-start;">
      <div style="min-width:34px;height:34px;border-radius:10px;background:#E8F8F2;border:1px solid #D7EFE7;color:#127A63;font-weight:800;display:flex;align-items:center;justify-content:center;">5</div>
      <div style="flex:1;">
        <div style="font-weight:800;color:#127A63;font-size:15px;margin-bottom:6px;">User follows the 7-day plan (private)</div>
        <div style="color:#2F5E57;font-size:13px;line-height:1.75;">• Uses the checklist to verify details, record payments, or confirm what’s pending.<br>• Revisits the case as new info appears (e.g., partial payment or corrected split).<br>• Keeps control of timing and communication; no reminders are sent by the app.</div>
      </div>
    </div>
  </div>
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="display:flex;gap:12px;align-items:flex-start;">
      <div style="min-width:34px;height:34px;border-radius:10px;background:#E8F8F2;border:1px solid #D7EFE7;color:#127A63;font-weight:800;display:flex;align-items:center;justify-content:center;">6</div>
      <div style="flex:1;">
        <div style="font-weight:800;color:#127A63;font-size:15px;margin-bottom:6px;">User handles exceptions (if any)</div>
        <div style="color:#2F5E57;font-size:13px;line-height:1.75;">• Handles partial payments, missing confirmations, disputes, or “paid outside but not recorded”.<br>• Rechecks the split if the expense was edited or someone was excluded.<br>• Uses the app’s prompts to resolve the blocker before taking the next action.</div>
      </div>
    </div>
  </div>
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="display:flex;gap:12px;align-items:flex-start;">
      <div style="min-width:34px;height:34px;border-radius:10px;background:#E8F8F2;border:1px solid #D7EFE7;color:#127A63;font-weight:800;display:flex;align-items:center;justify-content:center;">7</div>
      <div style="flex:1;">
        <div style="font-weight:800;color:#127A63;font-size:15px;margin-bottom:6px;">User updates the record after confirmation</div>
        <div style="color:#2F5E57;font-size:13px;line-height:1.75;">- Records what was actually paid/confirmed (user-side).<br>- Keeps the status aligned with reality: reviewed, clarified, record updated, or settled.<br>- Avoids marking "settled" when evidence is still missing.</div>
      </div>
    </div>
  </div>
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="display:flex;gap:12px;align-items:flex-start;">
      <div style="min-width:34px;height:34px;border-radius:10px;background:#E8F8F2;border:1px solid #D7EFE7;color:#127A63;font-weight:800;display:flex;align-items:center;justify-content:center;">8</div>
      <div style="flex:1;">
        <div style="font-weight:800;color:#127A63;font-size:15px;margin-bottom:6px;">User confirms closure</div>
        <div style="color:#2F5E57;font-size:13px;line-height:1.75;">- Confirms the split and payment/record status before marking anything settled.<br>- Marks the case as clarified/ready/settled based on what is actually true.<br>- If something is still unclear, the case stays in review instead of being guessed as settled.</div>
      </div>
    </div>
  </div>
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="display:flex;gap:12px;align-items:flex-start;">
      <div style="min-width:34px;height:34px;border-radius:10px;background:#E8F8F2;border:1px solid #D7EFE7;color:#127A63;font-weight:800;display:flex;align-items:center;justify-content:center;">9</div>
      <div style="flex:1;">
        <div style="font-weight:800;color:#127A63;font-size:15px;margin-bottom:6px;">User chooses the right closure path</div>
        <div style="color:#2F5E57;font-size:13px;line-height:1.75;">• Decides whether to pay, record a past payment, clarify a split, or wait for missing confirmation.<br>• Uses the app’s suggested next action as guidance, not an automatic action.<br>• Keeps the decision user-owned and context-specific.</div>
      </div>
    </div>
  </div>
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="display:flex;gap:12px;align-items:flex-start;">
      <div style="min-width:34px;height:34px;border-radius:10px;background:#E8F8F2;border:1px solid #D7EFE7;color:#127A63;font-weight:800;display:flex;align-items:center;justify-content:center;">10</div>
      <div style="flex:1;">
        <div style="font-weight:800;color:#127A63;font-size:15px;margin-bottom:6px;">User rechecks if details change</div>
        <div style="color:#2F5E57;font-size:13px;line-height:1.75;">- Updates the case and re-runs analysis when new info appears (new receipt, corrected amount, partial payment).<br>- Saves/reopens the current case locally (browser demo) if they need to continue later.<br>- Confirms the updated summary before taking action to prevent stale assumptions.</div>
      </div>
    </div>
  </div>
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="display:flex;gap:12px;align-items:flex-start;">
      <div style="min-width:34px;height:34px;border-radius:10px;background:#E8F8F2;border:1px solid #D7EFE7;color:#127A63;font-weight:800;display:flex;align-items:center;justify-content:center;">11</div>
      <div style="flex:1;">
        <div style="font-weight:800;color:#127A63;font-size:15px;margin-bottom:6px;">User closes the loop within 7 days</div>
        <div style="color:#2F5E57;font-size:13px;line-height:1.75;">- Completes the remaining user-only action (verify, record, confirm, or settle).<br>- Uses the 7-day checklist to avoid the case going stale.<br>- Reaches a clear end state: settled, or clearly blocked with known next step.</div>
      </div>
    </div>
  </div>
  <div style="background:linear-gradient(135deg,#F2FBF8 0%,#FFFFFF 100%);border:1px solid #BFE8D8;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="display:flex;gap:12px;align-items:flex-start;">
      <div style="min-width:34px;height:34px;border-radius:10px;background:#1CC29F;border:1px solid #1CC29F;color:#FFFFFF;font-weight:800;display:flex;align-items:center;justify-content:center;">12</div>
      <div style="flex:1;">
        <div style="font-weight:800;color:#127A63;font-size:15px;margin-bottom:6px;">Outcome and metric impact</div>
        <div style="color:#2F5E57;font-size:13px;line-height:1.75;">- Expense moves from <strong>unclear</strong> to <strong>ready to settle</strong> (or <strong>settled</strong> when confirmed).<br>- Blockers are resolved faster through clear next steps, supporting the 7-day settlement metric.<br>- Guardrails hold throughout: no money movement, no payment credentials, no nudges, no contacting others, no UPI/payment changes.<br>- <em>Note:</em> This is an intended product flow; the current embedded demo implements the core steps with basic local save/reopen.</div>
      </div>
    </div>
  </div>
</div>
''',
    unsafe_allow_html=True,
)

st.markdown('<h2 style="color:#1CC29F;margin-bottom:10px;">What the MVP gives you</h2>', unsafe_allow_html=True)
items = [
    ("Plain-language summary", "Explains what the expense is, what is settled, and what is still unclear in simple user-facing language.", '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M4 7h16M4 12h16M4 17h10" stroke="#127A63" stroke-width="2" stroke-linecap="round"/></svg>'),
    ("Balance & split view", "Shows who owes what based on the user-provided split, including payer/share context and amounts.", '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M7 7h10v10H7z" stroke="#127A63" stroke-width="2"/><path d="M9 11h6M9 15h4" stroke="#127A63" stroke-width="2" stroke-linecap="round"/></svg>'),
    ("Ambiguity flags", "Highlights math mismatches, missing confirmations, disputed items, or unrecorded outside payments that block settlement.", '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M12 8v5" stroke="#127A63" stroke-width="2" stroke-linecap="round"/><circle cx="12" cy="16" r="1" fill="#127A63"/><path d="M10.3 4.5l-7 12A2 2 0 0 0 5 19.5h14a2 2 0 0 0 1.7-3l-7-12a2 2 0 0 0-3.4 0Z" stroke="#127A63" stroke-width="2"/></svg>'),
    ("Trust checks", "Lists what the user should verify before treating the expense as settled (receipt, record, split, confirmation).", '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M12 3l7 3v5c0 5-3 7.5-7 9-4-1.5-7-4-7-9V6l7-3Z" stroke="#127A63" stroke-width="2" stroke-linejoin="round"/></svg>'),
    ("Missing-info questions", "Prompts the user for details still needed to confirm the case, without guessing or inventing facts.", '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M9 9a3 3 0 1 1 5.2 2c-.9.9-2.2 1.5-2.2 3" stroke="#127A63" stroke-width="2" stroke-linecap="round"/><circle cx="12" cy="17" r="1" fill="#127A63"/><circle cx="12" cy="12" r="9" stroke="#127A63" stroke-width="2"/></svg>'),
    ("Safe assumptions (labeled)", "Makes any assumption explicit and visible so the user can accept, edit, or reject it.", '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M4 6h16M4 12h10M4 18h7" stroke="#127A63" stroke-width="2" stroke-linecap="round"/></svg>'),
    ("User-only next actions", "Gives concrete steps the user can take now (check receipt, update record, confirm split, mark reviewed/clarified/record updated).", '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M5 12h14M13 6l6 6-6 6" stroke="#127A63" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'),
    ("7-day personal checklist", "Turns the next steps into a practical day-by-day plan to move the expense toward full settlement within 7 days.", '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 7V3m8 4V3M4 11h16M5 5h14a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2Z" stroke="#127A63" stroke-width="2" stroke-linecap="round"/></svg>'),
    ("Draft message text (manual copy)", "Provides optional clarification/record-update draft text you can copy and send yourself (never auto-sent).", '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v10Z" stroke="#127A63" stroke-width="2" stroke-linejoin="round"/></svg>'),
    ("Status visibility", "Shows whether the case is ready to settle, needs review, or blocked - and why.", '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M3 12h4l2 7 4-14 2 7h6" stroke="#127A63" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'),
    ("Paid vs. pending clarity", "Separates what is already paid/recorded from what is still pending so the user knows the true remaining amount.", '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M12 3v18M7 8c0-1.7 2.2-3 5-3s5 1.3 5 3-2.2 3-5 3-5 1.3-5 3 2.2 3 5 3 5-1.3 5-3" stroke="#127A63" stroke-width="2" stroke-linecap="round"/></svg>'),
    ("Ready-to-settle decision support", "Helps the user decide when it’s safe to mark settled vs. when to wait for confirmation or correction.", '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M9 12l2 2 4-5" stroke="#127A63" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><circle cx="12" cy="12" r="9" stroke="#127A63" stroke-width="2"/></svg>'),
    ("Why it’s blocked (clear reason)", "Explains exactly what is preventing closure (e.g., mismatch, missing confirmation, disputed item, unrecorded payment).", '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><rect x="5" y="10" width="14" height="10" rx="2" stroke="#127A63" stroke-width="2"/><path d="M8 10V7a4 4 0 1 1 8 0v3" stroke="#127A63" stroke-width="2" stroke-linecap="round"/></svg>'),
    ("One-expense focused case view", "Keeps the full context for a single expense in one place so the user can review and close it without losing details.", '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M7 3h7l5 5v13H7z" stroke="#127A63" stroke-width="2" stroke-linejoin="round"/><path d="M14 3v5h5" stroke="#127A63" stroke-width="2"/></svg>'),
]
for i in range(0, len(items), 2):
    cols = st.columns(2)
    for col, (title, desc, icon) in zip(cols, items[i:i+2]):
        with col:
            st.markdown(
                f'''
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px;margin-bottom:12px;min-height:126px;">
  <div style="display:flex;align-items:center;gap:10px;margin-bottom:8px;">
    <div style="width:28px;height:28px;border-radius:8px;background:#E8F8F2;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;flex:0 0 auto;">{icon}</div>
    <div style="font-weight:700;color:#127A63;font-size:15px;line-height:1.35;">{title}</div>
  </div>
  <div style="color:#2F5E57;font-size:13px;line-height:1.7;">{desc}</div>
</div>
''',
                unsafe_allow_html=True,
            )

st.markdown('<h2 style="color:#1CC29F;margin-bottom:10px;">Example scenarios</h2>', unsafe_allow_html=True)
st.caption("S1-S10 are example cases (simulated demo presets, not real user-verified case evidence). In the Settle Smart demo prototype, use quick presets (demo, mentor test, mismatch) and edit inputs to test the other scenarios. Evidence refs: AI Evidence Log S1-S10 / data/golden_set.csv#S1-S10.")
scenarios = [
    ("S1 - Trip expense (exclusion issue)", "A cab was included for someone who didn't travel. Settle Smart flags the split mismatch, explains the impact, and suggests a user-side correction before settlement.", "#E8F8F2", "#127A63", '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M3 7h18l-2 12H5L3 7Z" stroke="#127A63" stroke-width="2" stroke-linejoin="round"/><path d="M8 7V5a4 4 0 0 1 8 0v2" stroke="#127A63" stroke-width="2" stroke-linecap="round"/></svg>'),
    ("S2 - Outside UPI payment not recorded", "Someone paid outside the app but the record wasn't updated. Settle Smart flags the trust gap, asks for confirmation, and suggests updating the record (no payment action).", "#F7FAFF", "#3A6EA5", '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M7 7h14l-4-4M17 17H3l4 4" stroke="#3A6EA5" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'),
    ("S3 - Math mismatch", "Shares don't add up to the total (e.g., Rs. 4,800 vs Rs. 5,000). Settle Smart blocks \"settled now\" and shows the exact difference.", "#FFF8F7", "#8A1F1F", '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 8l8 8M16 8l-8 8" stroke="#8A1F1F" stroke-width="2" stroke-linecap="round"/></svg>'),
    ("S4 - Messy note / incomplete context", "User pastes informal notes. Settle Smart extracts structured details, highlights missing info, and labels assumptions instead of guessing.", "#FFFDF3", "#6A5A1F", '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M4 7h16M4 12h16M4 17h10" stroke="#6A5A1F" stroke-width="2" stroke-linecap="round"/></svg>'),
    ("S5 - Disputed split", "One participant disagrees with an item in the split. Settle Smart marks the case as needs review and gives user-only next steps to clarify and confirm.", "#FFF8F7", "#8A1F1F", '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M12 9v4" stroke="#8A1F1F" stroke-width="2" stroke-linecap="round"/><circle cx="12" cy="16" r="1" fill="#8A1F1F"/><circle cx="12" cy="12" r="9" stroke="#8A1F1F" stroke-width="2"/></svg>'),
    ("S6 - Partial confirmation", "Some people confirmed, others didn't. Settle Smart shows what's confirmed vs pending and creates a 7-day checklist to close the remaining blockers.", "#F7FCFA", "#127A63", '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M9 12l2 2 4-5" stroke="#127A63" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><circle cx="12" cy="12" r="9" stroke="#127A63" stroke-width="2"/></svg>'),
    ("S7 - Partial repayment confusion", "A friend paid part of the amount but no one is sure what remains. Settle Smart separates paid vs pending and gives a user-only next step to confirm the balance.", "#FFFDF3", "#6A5A1F", '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M12 3v18M7 8c0-1.7 2.2-3 5-3s5 1.3 5 3-2.2 3-5 3-5 1.3-5 3 2.2 3 5 3 5-1.3 5-3" stroke="#6A5A1F" stroke-width="2" stroke-linecap="round"/></svg>'),
    ("S8 - Edited bill after settlement attempt", "The total changed after someone already paid. Settle Smart flags the changed context, asks the user to verify the latest amount, and prevents a premature \"settled\" status.", "#F7FAFF", "#3A6EA5", '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M4 20h4l10-10-4-4L4 16v4Z" stroke="#3A6EA5" stroke-width="2" stroke-linejoin="round"/></svg>'),
    ("S9 - Receipt missing / amount unclear", "The group remembers the expense but not the exact total. Settle Smart asks for the missing details, labels assumptions, and keeps the case in review until verified.", "#FFFDF3", "#6A5A1F", '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M7 3h7l5 5v13H7z" stroke="#6A5A1F" stroke-width="2" stroke-linejoin="round"/><path d="M14 3v5h5" stroke="#6A5A1F" stroke-width="2"/></svg>'),
    ("S10 - Paid in chat, not marked settled", "Someone says \"paid\" in chat, but the shared record is not updated. Settle Smart separates confirmation from record update and gives a user-only checklist to close the loop.", "#F7FCFA", "#127A63", '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v10Z" stroke="#127A63" stroke-width="2" stroke-linejoin="round"/><path d="m9 10 2 2 4-4" stroke="#127A63" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'),
]
for i in range(0, len(scenarios), 2):
    cols = st.columns(2)
    for col, (title, desc, bg, accent, icon) in zip(cols, scenarios[i:i+2]):
        with col:
            st.markdown(
                f'''
<div style="background:{bg};border:1px solid #D7EFE7;border-radius:14px;padding:16px;margin-bottom:12px;min-height:150px;">
  <div style="display:flex;align-items:center;gap:10px;margin-bottom:8px;">
    <div style="width:28px;height:28px;border-radius:10px;background:#FFFFFF;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;flex:0 0 auto;">{icon}</div>
    <div style="font-weight:700;color:{accent};font-size:15px;line-height:1.35;">{title}</div>
  </div>
  <div style="color:#2F5E57;font-size:13px;line-height:1.7;">{desc}</div>
</div>
''',
                unsafe_allow_html=True,
            )

st.markdown('<h2 style="color:#1CC29F;margin-bottom:10px;">Why AI? (non-AI baseline)</h2>', unsafe_allow_html=True)
c1, c2, c3 = st.columns(3)
with c1:
    st.markdown(
        '''
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:16px;min-height:400px;">
  <div style="display:flex;align-items:center;gap:8px;margin-bottom:8px;"><div style="width:28px;height:28px;border-radius:8px;background:#F3F4F6;border:1px solid #E5E7EB;display:flex;align-items:center;justify-content:center;flex:0 0 auto;"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M4 7h16M4 12h16M4 17h10" stroke="#6B7280" stroke-width="2" stroke-linecap="round"/></svg></div><div style="font-weight:700;color:#6B7280;">Non-AI baseline</div></div>
  <div style="color:#2F5E57;font-size:14px;line-height:1.7;">
    <ul style="margin:0 0 0 18px;padding:0;">
      <li>Static split calculator works only when input is already clean and structured.</li>
      <li>FAQs/rules explain concepts, but cannot interpret a specific messy expense case.</li>
      <li>Fixed forms/checklists cannot adapt to exclusions, partial confirmations, disputes, or unrecorded outside payments.</li>
      <li>Manual notes/spreadsheets require the user to do all interpretation and follow-up planning themselves.</li>
      <li>Generic reminders (if used) would not explain <em>why</em> a case is blocked or what to verify first.</li>
    </ul>
  </div>
</div>
''',
        unsafe_allow_html=True,
    )
with c2:
    st.markdown(
        '''
<div style="background:#FFF8F7;border:1px solid #F2D7D5;border-radius:14px;padding:16px;min-height:400px;">
  <div style="display:flex;align-items:center;gap:8px;margin-bottom:8px;"><div style="width:28px;height:28px;border-radius:8px;background:#FDECEC;border:1px solid #F2D7D5;display:flex;align-items:center;justify-content:center;flex:0 0 auto;"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M12 8v5" stroke="#8A1F1F" stroke-width="2" stroke-linecap="round"/><circle cx="12" cy="16" r="1" fill="#8A1F1F"/><circle cx="12" cy="12" r="9" stroke="#8A1F1F" stroke-width="2"/></svg></div><div style="font-weight:700;color:#8A1F1F;">Where the baseline fails</div></div>
  <div style="color:#6B3A3A;font-size:14px;line-height:1.7;">
    <ul style="margin:0 0 0 18px;padding:0;">
      <li>Cannot parse unstructured notes ("Friend C didn't take cab", "A paid outside app").</li>
      <li>Cannot detect contradictions (shares don't add up, settled status but confirmation missing).</li>
      <li>Cannot produce case-specific next steps, 7-day checklist, and clarification drafts.</li>
      <li>Forces manual reasoning through ambiguity, delaying settlement.</li>
      <li>Cannot separate confirmed facts from assumptions, so users may act on wrong or incomplete context.</li>
      <li>Does not adapt guidance when the case changes (partial payment, edited total, new confirmation).</li>
    </ul>
  </div>
</div>
''',
        unsafe_allow_html=True,
    )
with c3:
    st.markdown(
        '''
<div style="background:#F3FBF8;border:1px solid #D7EFE7;border-radius:14px;padding:16px;min-height:400px;">
  <div style="display:flex;align-items:center;gap:8px;margin-bottom:8px;"><div style="width:28px;height:28px;border-radius:8px;background:#E8F8F2;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;flex:0 0 auto;"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M12 3l1.8 4.2L18 9l-4.2 1.8L12 15l-1.8-4.2L6 9l4.2-1.8L12 3Z" stroke="#127A63" stroke-width="2" stroke-linejoin="round"/><path d="M18.5 14l.9 2.1 2.1.9-2.1.9-.9 2.1-.9-2.1-2.1-.9 2.1-.9.9-2.1Z" fill="#127A63"/></svg></div><div style="font-weight:700;color:#127A63;">Why AI is needed in Settle Smart</div></div>
  <div style="color:#2F5E57;font-size:14px;line-height:1.7;">
    <ul style="margin:0 0 0 18px;padding:0;">
      <li>Converts messy real-world input into structured, checkable fields.</li>
      <li>Surfaces trust gaps explicitly (missing confirmation, unrecorded payment, disputed split).</li>
      <li>Refuses to guess missing facts; labels assumptions and asks for verification.</li>
      <li>Produces a contextual, schema-validated personal plan (<code>MVPOutput</code>) with user-only next actions and draft message text you can copy manually.</li>
      <li>Explains the blocker in plain language so the user knows what to do next.</li>
      <li>Adapts the plan to the specific case while staying within safety constraints (no nudges, no payments, no auto-send).</li>
    </ul>
  </div>
</div>
''',
        unsafe_allow_html=True,
    )

st.markdown('<h2 style="color:#1CC29F;margin-bottom:10px;">How it supports the 7-day settlement metric</h2>', unsafe_allow_html=True)
st.markdown(
    '''
<div style="background:linear-gradient(135deg,#F3FBF8 0%,#FFFFFF 100%);border:1px solid #D7EFE7;border-radius:18px;padding:18px;margin-bottom:14px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
  <div style="display:flex;align-items:center;gap:10px;margin-bottom:12px;">
    <div style="width:34px;height:34px;border-radius:10px;background:#E8F8F2;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;flex:0 0 auto;">
      <svg width="16" height="16" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M4 19h16M7 16V9m5 7V5m5 11v-7" stroke="#127A63" stroke-width="2" stroke-linecap="round"/></svg>
    </div>
    <div>
      <div style="font-weight:800;color:#127A63;font-size:16px;line-height:1.2;">How Settle Smart moves the metric</div>
      <div style="color:#5F7C76;font-size:12.5px;line-height:1.6;">From unclear expense to confident closure within 7 days.</div>
    </div>
  </div>
  <div style="color:#2F5E57;font-size:13px;line-height:1.75;margin-bottom:12px;">Settle Smart targets <strong>pre-settlement friction</strong> (confusion about amount, who paid, missing records, unresolved disputes) and helps users move expenses from <strong>"unclear"</strong> to <strong>"ready to settle"</strong> faster.</div>
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px;">
    <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:12px;padding:12px;"><div style="display:flex;align-items:center;gap:8px;margin-bottom:6px;"><div style="width:26px;height:26px;border-radius:8px;background:#E8F8F2;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;flex:0 0 auto;"><svg width="13" height="13" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M12 7v5l3 3" stroke="#127A63" stroke-width="2" stroke-linecap="round"/><circle cx="12" cy="12" r="9" stroke="#127A63" stroke-width="2"/></svg></div><div style="font-weight:700;color:#127A63;font-size:13px;">Reduces delay from confusion</div></div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Makes the split and pending amount understandable quickly.</div></div>
    <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:12px;padding:12px;"><div style="display:flex;align-items:center;gap:8px;margin-bottom:6px;"><div style="width:26px;height:26px;border-radius:8px;background:#E8F8F2;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;flex:0 0 auto;"><svg width="13" height="13" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M12 8v5" stroke="#127A63" stroke-width="2" stroke-linecap="round"/><circle cx="12" cy="16" r="1" fill="#127A63"/><circle cx="12" cy="12" r="9" stroke="#127A63" stroke-width="2"/></svg></div><div style="font-weight:700;color:#127A63;font-size:13px;">Surfaces blockers early</div></div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Flags missing confirmation, mismatch, or unrecorded outside payment before Day 7.</div></div>
    <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:12px;padding:12px;"><div style="display:flex;align-items:center;gap:8px;margin-bottom:6px;"><div style="width:26px;height:26px;border-radius:8px;background:#E8F8F2;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;flex:0 0 auto;"><svg width="13" height="13" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M5 12h14M13 6l6 6-6 6" stroke="#127A63" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></div><div style="font-weight:700;color:#127A63;font-size:13px;">Turns ambiguity into action</div></div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Gives a user-only next step and 7-day checklist instead of a vague balance.</div></div>
    <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:12px;padding:12px;"><div style="display:flex;align-items:center;gap:8px;margin-bottom:6px;"><div style="width:26px;height:26px;border-radius:8px;background:#E8F8F2;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;flex:0 0 auto;"><svg width="13" height="13" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M12 3l7 3v5c0 5-3 7.5-7 9-4-1.5-7-4-7-9V6l7-3Z" stroke="#127A63" stroke-width="2" stroke-linejoin="round"/><path d="m9 12 2 2 4-5" stroke="#127A63" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></div><div style="font-weight:700;color:#127A63;font-size:13px;">Improves closure confidence</div></div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Users settle when facts are verified, not when they are guessing.</div></div>
  </div>
</div>
''',
    unsafe_allow_html=True,
)

days = [
    ("Day 0-1", "Understand", "Converts messy input into a clear summary of what is settled vs unclear."),
    ("Day 1-3", "Detect blockers", "Flags math mismatches, missing confirmations, disputes, and unrecorded outside payments early."),
    ("Day 2-5", "Act", "Gives user-only next actions and a 7-day personal checklist to resolve blockers."),
    ("Day 5-7", "Close", "Helps the user confirm records/split and mark the expense as ready/settled when facts are verified."),
]
cols = st.columns(4)
for col, (day, title, desc) in zip(cols, days):
    with col:
        st.markdown(
            f'''
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;min-height:170px;margin-bottom:12px;">
  <div style="display:inline-block;background:#E8F8F2;color:#127A63;border:1px solid #D7EFE7;border-radius:999px;padding:4px 10px;font-size:11px;font-weight:700;margin-bottom:8px;">{day}</div>
  <div style="font-weight:700;color:#127A63;margin-bottom:6px;font-size:15px;">{title}</div>
  <div style="color:#2F5E57;font-size:13px;line-height:1.7;">{desc}</div>
</div>
''',
            unsafe_allow_html=True,
        )

metric_cards = [
    ("What improves", "Time-to-clarity, confidence to act, and % of expenses fully settled within 7 days.", "#F7FFFC", '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M4 19h16M7 15l4-4 3 3 5-7" stroke="#127A63" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'),
    ("What does not change", "No money movement, no UPI/payment changes, no reminders, no nudges, no contacting others.", "#FFF8F7", '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><circle cx="12" cy="12" r="9" stroke="#8A1F1F" stroke-width="2"/><path d="M8 8l8 8" stroke="#8A1F1F" stroke-width="2" stroke-linecap="round"/></svg>'),
    ("How to read success", "A case is successful when the user understands the split, resolves blockers, and confirms closure within 7 days.", "#FFFDF3", '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M9 12l2 2 4-5" stroke="#6A5A1F" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><circle cx="12" cy="12" r="9" stroke="#6A5A1F" stroke-width="2"/></svg>'),
]
mcols = st.columns(3)
for col, (title, desc, bg, icon) in zip(mcols, metric_cards):
    with col:
        st.markdown(
            f'''
<div style="background:{bg};border:1px solid #D7EFE7;border-radius:14px;padding:14px;min-height:120px;margin-bottom:12px;">
  <div style="display:flex;align-items:center;gap:8px;margin-bottom:8px;">
    <div style="width:28px;height:28px;border-radius:8px;background:#FFFFFF;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;flex:0 0 auto;">{icon}</div>
    <div style="font-weight:700;color:#127A63;font-size:14px;">{title}</div>
  </div>
  <div style="color:#2F5E57;font-size:13px;line-height:1.7;">{desc}</div>
</div>
''',
            unsafe_allow_html=True,
        )

b1, b2 = st.columns(2)
with b1:
    st.markdown(
        '''
<div style="background:#FFF8F7;border:1px solid #F2D7D5;border-radius:14px;padding:16px;min-height:150px;">
  <div style="display:flex;align-items:center;gap:8px;margin-bottom:8px;"><div style="width:28px;height:28px;border-radius:8px;background:#FDECEC;border:1px solid #F2D7D5;display:flex;align-items:center;justify-content:center;flex:0 0 auto;"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><circle cx="12" cy="12" r="9" stroke="#8A1F1F" stroke-width="2"/><path d="M8 8l8 8" stroke="#8A1F1F" stroke-width="2" stroke-linecap="round"/></svg></div><div style="font-weight:700;color:#8A1F1F;">Before</div></div>
  <div style="color:#6B3A3A;font-size:14px;line-height:1.7;">"I think this is settled, but I'm not sure." <br><strong>Result:</strong> expense stays pending.</div>
</div>
''',
        unsafe_allow_html=True,
    )
with b2:
    st.markdown(
        '''
<div style="background:#F3FBF8;border:1px solid #D7EFE7;border-radius:14px;padding:16px;min-height:150px;">
  <div style="display:flex;align-items:center;gap:8px;margin-bottom:8px;"><div style="width:28px;height:28px;border-radius:8px;background:#E8F8F2;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;flex:0 0 auto;"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M9 12l2 2 4-5" stroke="#127A63" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><circle cx="12" cy="12" r="9" stroke="#127A63" stroke-width="2"/></svg></div><div style="font-weight:700;color:#127A63;">After</div></div>
  <div style="color:#2F5E57;font-size:14px;line-height:1.7;">"I know exactly what's missing and what to do next." <br><strong>Result:</strong> faster path to confirmed settlement.</div>
</div>
''',
        unsafe_allow_html=True,
    )

st.markdown(
    '''
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:16px;margin-top:12px;">
  <div style="display:flex;align-items:center;gap:8px;margin-bottom:10px;"><div style="width:28px;height:28px;border-radius:8px;background:#E8F8F2;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;flex:0 0 auto;"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M13 3L4 14h7l-1 7 9-11h-7l1-7Z" stroke="#127A63" stroke-width="2" stroke-linejoin="round"/></svg></div><div style="font-weight:700;color:#127A63;">Blocker-to-action examples (how delay is reduced)</div></div>
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px;">
    <div style="background:#F7FCFA;border:1px solid #E3F2EE;border-radius:10px;padding:12px;color:#2F5E57;font-size:13px;line-height:1.7;"><strong style="color:#127A63;">Math mismatch</strong><br>Shows exact difference -> user fixes split -> ready to settle.</div>
    <div style="background:#F7FCFA;border:1px solid #E3F2EE;border-radius:10px;padding:12px;color:#2F5E57;font-size:13px;line-height:1.7;"><strong style="color:#127A63;">Outside UPI paid but not recorded</strong><br>Flags trust gap -> user verifies and updates record -> avoids false "unsettled".</div>
    <div style="background:#F7FCFA;border:1px solid #E3F2EE;border-radius:10px;padding:12px;color:#2F5E57;font-size:13px;line-height:1.7;"><strong style="color:#127A63;">Disputed item / exclusion</strong><br>Marks needs review -> user clarifies with manual-copy draft -> reduces back-and-forth.</div>
  </div>
</div>
<div style="background:#FFFDF3;border:1px solid #F1E7B8;border-radius:14px;padding:14px 16px;margin-top:12px;color:#6A5A1F;font-size:13px;line-height:1.7;">
  <strong>What this metric measures:</strong> speed/clarity of reaching confirmed settlement within 7 days. <strong>Does not measure:</strong> payment volume moved, nudges sent, or engagement from reminder pressure (intentionally out of scope).
</div>
''',
    unsafe_allow_html=True,
)

st.markdown('<h2 style="color:#1CC29F;margin-bottom:10px;">Product constraints (hard rules)</h2>', unsafe_allow_html=True)
constraints = [
    ("1", "No money movement / no payment actions", ["Does not move money, collect payments, or trigger UPI/payment flows.", "Does not hold payment credentials or access bank/UPI accounts.", "No changes to payments or UPI.", "Does not read or verify bank/UPI balances."]),
    ("2", "No contacting others / no nudges", ["Does not contact anyone in a group on the user's behalf.", "Does not send automated reminders or nudges to people who owe money.", "Draft messages are manual-copy only; the user chooses whether to send them.", "No auto-messages to groups, contacts, or individuals."]),
    ("3", "No incentives / gamification", ["No monetary incentives, rewards, cashback, discounts, or gamification.", "No streaks, badges, or pressure mechanics to force settlement behavior."]),
    ("4", "Data & privacy boundaries", ["Uses only user-provided / publicly accessible information.", "Do not enter: UPI IDs, bank details, payment screenshots, phone numbers, or real names of people in respondents' groups.", "Use role labels only (Me / Friend A / Friend B) when sharing examples or notes.", "No logged-in scraping or app scraping."]),
    ("5", "AI behavior guardrails", ["AI can summarize, validate, flag ambiguity, and suggest user-only next steps.", "AI must not guess missing facts; it should label assumptions and ask for verification.", "Final decisions (edit record, mark clarified, mark settled) remain with the user.", "AI output is structured and reviewable before any user action."]),
    ("6", "Scope & control boundaries", ["Works on one expense/case at a time from user-provided input.", "User can edit inputs and rerun analysis when details change.", "The product supports decisions; it does not take actions on the user's behalf.", "Designed to complement Splitwise, not replace tracking or payment flows."]),
]
row1 = st.columns(3)
for col, (n, title, items) in zip(row1, constraints[:3]):
    with col:
        lis = "".join([f"<li>{it}</li>" for it in items])
        st.markdown(f'''
<div style="background:#FFF8F7;border:1px solid #F2D7D5;border-radius:14px;padding:16px;min-height:240px;margin-bottom:12px;">
  <div style="display:flex;align-items:center;gap:8px;margin-bottom:8px;"><span style="background:#8A1F1F;color:#fff;border-radius:999px;width:24px;height:24px;display:inline-flex;align-items:center;justify-content:center;font-size:12px;font-weight:700;">{n}</span><div style="font-weight:700;color:#8A1F1F;font-size:15px;">{title}</div></div>
  <ul style="margin:0 0 0 18px;padding:0;color:#6B3A3A;font-size:13px;line-height:1.7;">{lis}</ul>
</div>''', unsafe_allow_html=True)
row2 = st.columns(3)
for col, (n, title, items) in zip(row2, constraints[3:]):
    with col:
        lis = "".join([f"<li>{it}</li>" for it in items])
        st.markdown(f'''
<div style="background:#FFF8F7;border:1px solid #F2D7D5;border-radius:14px;padding:16px;min-height:240px;margin-bottom:12px;">
  <div style="display:flex;align-items:center;gap:8px;margin-bottom:8px;"><span style="background:#8A1F1F;color:#fff;border-radius:999px;width:24px;height:24px;display:inline-flex;align-items:center;justify-content:center;font-size:12px;font-weight:700;">{n}</span><div style="font-weight:700;color:#8A1F1F;font-size:15px;">{title}</div></div>
  <ul style="margin:0 0 0 18px;padding:0;color:#6B3A3A;font-size:13px;line-height:1.7;">{lis}</ul>
</div>''', unsafe_allow_html=True)

st.markdown('<h2 style="color:#1CC29F;margin-bottom:10px;">Where to try it</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#2F5E57;font-size:15px;margin-bottom:12px;">Open the <strong>Settle Smart</strong> page from the top navigation to run the interactive workflow.</div>', unsafe_allow_html=True)

c1, c2 = st.columns(2)
with c1:
    st.markdown(
        '''
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:16px;min-height:260px;">
  <div style="font-weight:700;color:#127A63;margin-bottom:10px;">How to try it (quick path)</div>
  <ol style="margin:0 0 0 18px;padding:0;color:#2F5E57;font-size:14px;line-height:1.8;">
    <li>Open <strong>Settle Smart</strong> (top nav).</li>
    <li>Click <strong>Run demo case (10-sec mentor view)</strong> or load a sample.</li>
    <li>Review the <strong>Home Dashboard</strong> status and blockers.</li>
    <li>Open <strong>AI Expense Analysis</strong> to see flags, trust checks, and next actions.</li>
    <li>Open <strong>Settlement Summary</strong> to see the 7-day checklist and draft message text you can copy manually.</li>
  </ol>
</div>
''',
        unsafe_allow_html=True,
    )
with c2:
    st.markdown(
        '''
<div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:16px;min-height:260px;">
  <div style="font-weight:700;color:#127A63;margin-bottom:10px;">What to look for</div>
  <ul style="margin:0 0 0 18px;padding:0;color:#2F5E57;font-size:14px;line-height:1.8;">
    <li>Clear status: ready to settle / needs review / blocked.</li>
    <li>Explicit ambiguity flags (math mismatch, missing confirmation, dispute, unrecorded outside payment).</li>
    <li>User-only next actions (no money movement, no auto-contact).</li>
    <li>7-day checklist and copy-ready drafts.</li>
    <li>Trust checks and missing-info prompts before settlement.</li>
  </ul>
</div>
''',
        unsafe_allow_html=True,
    )

st.markdown(
    '''
<div style="background:#FFFDF3;border:1px solid #F1E7B8;border-radius:14px;padding:16px;margin-top:12px;">
  <div style="font-weight:700;color:#6A5A1F;margin-bottom:8px;">Mentor test task</div>
  <div style="color:#6A5A1F;font-size:14px;line-height:1.7;">
    Trip, total <code>12000</code>, paid by <code>Me</code>, 3 days since added; four equal shares of <code>3000</code> with Friend C excluded from the <code>2400</code> cab; Friend A paid by UPI but not recorded; Friend B unpaid; Friend C disputes the split. 
    <strong>Verify:</strong> the plan flags ambiguity, lists trust checks, gives user-only actions, and provides draft message text you can copy manually.
  </div>
</div>
<div style="background:#E8F8F2;border:1px solid #CFEFE5;border-radius:14px;padding:14px 16px;margin-top:12px;color:#127A63;font-size:14px;line-height:1.7;">
  <strong>How to test in the current demo:</strong> open the <strong>Settle Smart</strong> page and click <strong>Load mentor test task</strong> (or load the demo case and edit inputs). The current Settle Smart page embeds an interactive prototype for this flow; no Gemini API key is required for this demo.
</div>
''',
    unsafe_allow_html=True,
)

st.markdown('<h2 style="color:#1CC29F;margin:20px 0 6px 0;">Settle Smart FAQ</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#2F5E57;font-size:14px;margin-bottom:14px;line-height:1.7;">Quick answers about what Settle Smart does, what it does not do, and how to use the demo safely. Expand a question to view the answer.</div>', unsafe_allow_html=True)

faqs = [
    ("What does Settle Smart actually do?", "It turns messy expense details into a structured summary, flags blockers/missing confirmations, shows a 7-day checklist, and prepares copy-ready draft text for the user."),
    ("Does Settle Smart send messages or contact anyone?", "No. It does not send reminders, nudges, or messages. Drafts are only for you to copy and send manually."),
    ("Does it move money or handle UPI/payments?", "No. It does not move money, hold payment credentials, change UPI/payment flows, or collect UPI IDs/bank details/payment screenshots."),
    ("Can it mark an expense settled automatically?", "No. It suggests status/readiness, but you review the evidence and confirm or update the status manually."),
    ("Is Live AI analysis (Gemini) required?", "No. The prototype demo works without it. Live Gemini analysis is optional and falls back to a cached sample plan when the key is missing or a live call fails."),
    ("What inputs does it need?", "Only user-provided expense details (e.g., amount, people/shares, notes, payment context). It works from the info you enter in the demo form."),
    ("What do statuses like “needs review” / “partially settled” / “settled” mean?", "They indicate settlement readiness based on the entered details: <strong>needs review</strong> means blockers/ambiguity remain, <strong>partially settled</strong> means some amount/progress is recorded but not fully resolved, and <strong>settled</strong> means no pending amount/blocker in that case context."),
    ("Does it store my data on a server?", "The prototype demo stores case state locally in your browser (<code>localStorage</code>) for demo use. There is no backend sync/multi-device history/server audit log in this prototype."),
    ("Can it handle messy notes or unclear splits?", "Yes, for demo cases. It can flag ambiguity (math mismatch, missing confirmation, dispute, unclear amount/split) and ask you to review before settling."),
    ("Is this a production-ready Splitwise feature?", "No. This is a demo MVP/prototype for the NextLeap PMF case study, built to test clarity, trust, and settlement-readiness workflows safely."),
    ("Who is Settle Smart for?", "It’s mainly for the person managing a shared expense (the “who paid / coordinator”) who wants to understand what’s blocking settlement and what to do next."),
    ("Does it use my real Splitwise account data?", "No. The demo works on user-provided/anonymized inputs you enter manually. It does not connect to your Splitwise account or pull private group data."),
    ("What happens if details are missing or disputed?", "Settle Smart flags the issue (for example: missing confirmation, disputed split, unclear amount) and keeps the case in a review state instead of pretending it’s settled."),
    ("Can it detect math mismatches in splits?", "Yes. If shares don’t add up to the total (or amounts look inconsistent), it flags a math/blocker and asks you to fix or confirm the split before settling."),
    ("Why does it show “needs review”?", "“Needs review” means there is still ambiguity or missing confirmation (e.g., disputed split, unrecorded payment, math issue, or unclear details) that should be checked before marking settled."),
    ("Can I save, reopen, or export a case?", "Yes (demo level). You can save/reopen cases locally in the prototype and export/copy outputs (e.g., summary/JSON/CSV/XLSX depending on the view) for review."),
    ("Does it support Hindi or Hinglish?", "The demo includes a localization preview for key terms/labels (English/Hindi/Hinglish). It is not a full end-to-end translation of every screen yet."),
    ("What should I do after Settle Smart gives a plan?", "Review the blockers/checklist, confirm missing details yourself, update the status manually, and (if needed) copy the draft message to send manually outside the app."),
    ("Is my data sent to Gemini?", "Only if you use the optional <strong>Live AI analysis (Gemini)</strong> feature and a key is configured. The embedded prototype demo can be used without Gemini. Avoid entering sensitive personal/payment data."),
    ("What is the “mentor test task”?", "It’s a prefilled demo scenario used to quickly verify behavior: ambiguity detection, trust checks, user-only next actions, and a copy-ready draft message."),
    ("Does Settle Smart send reminders or notifications to group members?", "No. There are no reminders, nudges, push notifications, or auto-messages to people who owe money."),
    ("What if someone paid by UPI/cash but it’s not recorded?", "Settle Smart can flag it as an unrecorded/outside payment and ask you to confirm the record yourself. It will not mark it settled automatically."),
    ("Can it handle “paid in chat/WhatsApp” cases?", "Yes, as a review case. You can enter that context, and the app will prompt you to verify/record it manually instead of assuming settlement."),
    ("Does it change Splitwise balances or group records automatically?", "No. It’s a separate demo workflow and does not write back to Splitwise balances or change group records automatically."),
    ("Can I edit the expense after analysis?", "Yes. You can change the inputs and rerun analysis. This is useful when amounts, shares, or payment confirmations are updated."),
    ("Why does it block or discourage marking something as settled?", "When there’s a blocker (math mismatch, missing confirmation, dispute, or unclear amount), marking settled could be misleading. Settle Smart asks you to review first."),
    ("What does the AI do vs. simple rules?", "Rules/checks handle clear validations (like totals and required confirmations). The AI helps structure messy input into a readable plan/summary. It should not guess missing facts."),
    ("Can I test multiple scenarios/cases?", "Yes. The demo includes preset scenarios (e.g., math mismatch, disputed split, missing receipt) and lets you load/save/reopen cases locally during testing."),
    ("Can mentors/reviewers test it without setup?", "Yes. They can use the embedded prototype demo and preset cases without a Gemini API key. Live Gemini analysis is optional for deeper testing."),
    ("What evidence does Settle Smart show for its decisions?", "It shows visible status, blockers, missing-info prompts, checklist/next actions, and case details used for the decision. In the Gemini section, it can also show structured JSON output."),
    ("What if the total amount or receipt is missing?", "You can still enter what you know, but Settle Smart should flag missing/unclear amount details and keep the case in review until the key info is confirmed."),
    ("What if someone was excluded from one item (like a cab)?", "Add that context in the case details. The app can flag the exclusion as a split issue to review so the final shares are adjusted before settlement."),
    ("Can I use it for trips, flatmates, dinners, or other group expenses?", "Yes. The demo is designed around common shared-expense cases like trips, dinners, rent/flat expenses, and mixed group spends."),
    ("What is the 7-day checklist?", "It’s a short, user-facing checklist of next steps to help close the expense within 7 days (review blockers, confirm records, and complete pending actions) - without auto-reminders."),
    ("Does “Settled” in the demo mean money was actually received?", "No. “Settled” in the demo reflects the case state you marked/reviewed based on available info. You should confirm real-world payment/records yourself."),
    ("How is this different from a calculator?", "A calculator only computes numbers. Settle Smart also highlights missing confirmations, disputes, unclear context, and next actions needed before settlement."),
    ("How is this different from Splitwise chat/comments?", "Chat/comments store conversation, but they don’t structure the case into a clear readiness status, blockers, checklist, and copy-ready next-step draft."),
    ("Can I clear demo data and start over?", "Yes. Use <strong>Reset demo data</strong> in the prototype to clear the current demo state and start fresh."),
    ("What if Gemini gives an unclear or wrong suggestion?", "Treat it as a draft aid, not truth. Review the output, verify against the actual case details, and use the manual status/checklist controls before taking action."),
    ("Can I share the output with someone?", "Yes. You can copy the summary/draft or export available case outputs and share them manually. The app itself does not auto-send anything."),
    ("Why are the prototype and Live Gemini form separate?", "The prototype is the main interactive demo flow. The Gemini section is an optional live-analysis aid. They are kept separate for simplicity and to avoid auto-syncing AI output into case state."),
    ("What are the S1–S10 scenario presets?", "They are simulated demo scenarios (like math mismatch, disputed split, missing receipt) used for testing and mentor walkthroughs. They are not real user-verified case evidence."),
    ("Does Settle Smart guess missing facts?", "It shouldn’t. When details are missing or unclear, it should flag them and ask for confirmation instead of inventing amounts, people, or payment proof."),
    ("What data should I avoid entering?", "Avoid sensitive personal/payment data such as UPI IDs, bank details, phone numbers, payment screenshots, or real names. Use anonymized/demo details."),
    ("How do I demo Settle Smart in 60 seconds?", "Open Settle Smart, load the mentor test task or a preset, review the dashboard status/blockers, open analysis/summary, then show the checklist and copy-ready draft."),
    ("What should a mentor/reviewer verify?", "Check that ambiguity is flagged, trust checks are visible, next actions are user-only, no money/messages are sent automatically, and the draft is copy-ready."),
    ("What counts as a successful demo outcome?", "The case becomes structured, blockers are explainable, the next action is clear, and the user can move toward settlement without unsafe auto-actions."),
    ("Can I download or export the result?", "Yes, in the prototype you can copy summary/draft text and export available outputs (such as JSON/CSV/XLSX depending on the flow) for demo/review purposes."),
    ("Does Settle Smart work on mobile?", "The Streamlit page and prototype can be opened on mobile, but the experience is primarily designed/demoed for desktop browser review."),
    ("What happens if the Gemini API key is missing?", "The app shows that live Gemini is unavailable and uses a cached sample plan fallback. The embedded prototype demo still works."),
    ("What happens if the Gemini call fails or times out?", "The app can fall back to the cached sample plan and show an error context. You can retry later or continue using the prototype demo."),
    ("Which AI model does it use?", "The live analysis uses the configured Gemini model (via app settings/environment). The exact model can vary by configuration."),
    ("Is the Gemini output guaranteed to be correct?", "No. AI output is assistive and should be reviewed. The app uses structured output and checks, but final judgment stays with the user."),
    ("Can Settle Smart handle partial repayments?", "Yes. It can represent partial settlement situations and keep the remaining amount/status visible so you know what is still pending."),
    ("Can it help when the bill was edited after someone paid?", "It can flag the case as needing review because the old payment may no longer match the updated amount. You should recheck records before settling."),
    ("Does it support multiple people in one expense?", "Yes. The demo supports multi-person split scenarios and can show who/what needs review based on the information entered."),
    ("Can I use this instead of talking to my group?", "No. It helps you prepare a clear, fair next step, but real confirmation may still require a human conversation outside the app."),
    ("Does Settle Smart provide legal/financial advice?", "No. It provides settlement-readiness guidance and workflow support for shared-expense tracking, not legal or financial advice."),
    ("Why is there no “send reminder” button?", "By design. The product constraint avoids nudges/reminders and auto-contact. It focuses on clarity and user-controlled next actions."),
    ("What’s the main metric this feature is trying to improve?", "The north-star metric is: <strong>increase % of shared expenses fully settled within 7 days of being added</strong>."),
    ("Can I use Settle Smart without internet?", "The embedded prototype UI can load in a browser context where the app is available, but optional <strong>Live AI analysis (Gemini)</strong> needs internet and a configured API key. The prototype demo itself does not require Gemini."),
    ("What happens when I refresh the page?", "Prototype demo state saved in browser <code>localStorage</code> may remain available on the same browser/device. Streamlit page state and unsaved form inputs may reset depending on the flow."),
    ("Does it support expenses with more than 4 people?", "Yes, for demo purposes you can enter different participant counts and splits. The UI is optimized for common small-group cases, but the logic can handle basic multi-person scenarios."),
    ("What if two people paid parts of the same bill?", "You can capture that in the notes/split details and review the case as partially settled/needs review. The demo helps flag what’s confirmed vs pending; it does not process payments."),
    ("What if the same person paid multiple times?", "Record the details in the case notes/amount breakdown and rerun analysis. Use the checklist/status to track what is still outstanding or needs confirmation."),
    ("Can it handle discounts, taxes, or tips?", "Yes, if you include them in the total and explain the split context. For unclear cases, Settle Smart should flag missing details so you can confirm the final amount before settling."),
    ("Does Settle Smart show an audit trail?", "The prototype includes a basic local activity/status history for demo actions (user-only). It is not a backend audit log."),
    ("Can I undo a status change?", "You can change the status again manually using the status controls. Since this is a demo workflow, changes are local and should be reviewed before final use."),
    ("What is “settlement readiness”?", "Settlement readiness means the expense has enough clarity to be considered settled: amounts match, confirmations are clear, and no major blocker/dispute is pending."),
    ("What does “blocked” mean in practice?", "It means something prevents safe settlement right now - for example a math mismatch, missing confirmation, disputed split, or unclear payment record."),
    ("Does Settle Smart replace Splitwise?", "No. It’s a companion demo concept focused on settlement clarity and follow-through. Splitwise remains the system for tracking shared expenses and balances."),
    ("Is Settle Smart only for India?", "The case study is designed for Splitwise India context, but the settlement-clarity workflow can apply to shared expenses in other places too."),
    ("Does it support currencies other than INR?", "The demo is primarily INR-focused for the India case study. The workflow concept can be adapted, but multi-currency support is not a full product feature in this prototype."),
    ("How does it help improve the 7-day settlement metric?", "It reduces confusion by surfacing blockers early, giving a clear next action/checklist, and making it easier for the user to close pending confirmations within 7 days."),
    ("Can I test it with my own expense?", "Yes. You can replace demo data with your own anonymized expense details and run the same flow. Avoid entering sensitive personal/payment information."),
    ("What happens if I enter incomplete information?", "The app should mark the case as needing review and show what’s missing. This is intentional to prevent false “settled” outcomes."),
    ("Can I print or save the summary for reference?", "You can copy/export available outputs and save or print them manually using your browser/device tools. There is no automatic sharing or sending."),
    ("Does the prototype work on desktop and mobile browsers?", "It can work on both, but desktop is recommended for the smoothest demo/review experience. Some layouts may feel tighter on small screens."),
    ("Can I use this for roommate or office team expenses?", "Yes. Any shared-expense scenario where people need clarity on splits and settlement status can fit the demo flow (trip, flat, dinner, team outing, etc.)."),
    ("What should I do before marking a case as settled?", "Confirm the totals/shares, verify any outside payments, resolve disputes/missing info, and make sure outstanding amount is actually zero in real life."),
    ("Can I delete a saved case?", "The prototype supports saving/reopening demo cases locally. If you need to remove saved demo data, you can clear/reset demo data in the prototype or clear browser storage for that site."),
    ("Does Settle Smart support receipt or screenshot uploads?", "No. The current demo does not support receipt/image uploads. Enter anonymized details manually and avoid uploading or sharing payment screenshots."),
    ("What happens if browser localStorage is cleared?", "Saved demo cases and local prototype state may be lost for that browser/device. This is expected because the prototype uses local browser storage only."),
    ("What does “simulated demo preset” mean?", "It means the scenario is a prefilled example for testing the workflow (not a real user case). It helps reviewers quickly see how the app handles common issues."),
    ("Why don’t prototype results and Gemini live results sync automatically?", "They are intentionally separate. The prototype is the interactive case workflow, while Gemini live analysis is an optional generated plan. Keeping them separate avoids accidental overwrites."),
    ("Can multiple people edit the same case together?", "Not in this prototype. There is no shared backend, real-time collaboration, or multi-device sync. Each browser/device keeps its own local demo state."),
    ("How can I run Settle Smart locally?", "Run the Streamlit app from the project folder (`streamlit run app.py`) and open the Settle Smart page. Live Gemini analysis is optional and needs a configured API key."),
    ("How is it deployed for demo use?", "The app is designed to run as a Streamlit multipage app (locally or on Streamlit Community Cloud). The prototype itself runs inside the app as an embedded HTML demo."),
    ("What should I do if the app shows an unexpected result?", "Recheck the entered inputs, rerun the analysis, and use the manual review/status controls. For live Gemini output, treat it as assistive and verify before acting."),
    ("Does Settle Smart collect analytics or track users?", "The prototype/demo does not include a custom user-tracking or analytics system. It focuses on local case workflow; avoid entering sensitive personal/payment information."),
]

def render_faq_item(i, q, a, open=False):
    open_attr = ' open' if open else ''
    return f'''<details class="ss-faq-item"{open_attr}>
  <summary class="ss-faq-summary">
    <span class="ss-faq-badge">Q{i}</span>
    <span class="ss-faq-question">{q}</span>
    <span class="ss-faq-chevron">▾</span>
  </summary>
  <div class="ss-faq-a"><strong>A:</strong> {a}</div>
</details>'''

top_n = 12
top_items = "\n".join([render_faq_item(i+1, q, a, open=(i==0)) for i, (q, a) in enumerate(faqs[:top_n])])
more_items = "\n".join([render_faq_item(i+1, q, a, open=False) for i, (q, a) in enumerate(faqs[top_n:], start=top_n)])

faq_html = f'''
<style>
.ss-faq-wrap{{display:grid;gap:10px;margin-bottom:12px;}}
.ss-faq-item{{background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;box-shadow:0 1px 2px rgba(17,24,39,.03);overflow:hidden;}}
.ss-faq-item[open]{{border-color:#BFE8DB;background:#FBFFFD;}}
.ss-faq-summary{{list-style:none;cursor:pointer;display:flex;align-items:flex-start;gap:10px;padding:14px 16px;}}
.ss-faq-summary::-webkit-details-marker{{display:none;}}
.ss-faq-badge{{min-width:30px;height:30px;border-radius:999px;background:#E8F8F2;color:#127A63;border:1px solid #CFEFE5;display:inline-flex;align-items:center;justify-content:center;font-size:12px;font-weight:700;flex:0 0 auto;}}
.ss-faq-question{{color:#127A63;font-size:14px;font-weight:700;line-height:1.6;flex:1;}}
.ss-faq-chevron{{color:#1CC29F;font-size:14px;line-height:1.6;flex:0 0 auto;margin-left:8px;transition:transform .15s ease;}}
.ss-faq-item[open] .ss-faq-chevron{{transform:rotate(180deg);}}
.ss-faq-a{{color:#2F5E57;font-size:13px;line-height:1.75;padding:0 16px 14px 56px;}}
.ss-faq-a strong{{color:#127A63;}}
.ss-faq-more{{background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;overflow:hidden;}}
.ss-faq-more > summary{{list-style:none;cursor:pointer;padding:14px 16px;color:#127A63;font-weight:700;font-size:14px;display:flex;align-items:center;justify-content:space-between;}}
.ss-faq-more > summary::-webkit-details-marker{{display:none;}}
.ss-faq-more-inner{{padding:0 12px 12px 12px;display:grid;gap:10px;}}
.ss-faq-note{{background:#FFFDF3;border:1px solid #F1E7B8;border-radius:12px;padding:12px 14px;color:#6A5A1F;font-size:13px;line-height:1.7;margin-top:4px;}}
.ss-faq-count{{font-size:12px;color:#2F5E57;font-weight:600;background:#E8F8F2;border:1px solid #CFEFE5;padding:4px 10px;border-radius:999px;}}
</style>
<div class="ss-faq-wrap">
  {top_items}
  <details class="ss-faq-more">
    <summary><span>Show more FAQs</span><span class="ss-faq-count">{len(faqs)-top_n} more</span></summary>
    <div class="ss-faq-more-inner">
      {more_items}
    </div>
  </details>
</div>
<div class="ss-faq-note"><strong>Safety note:</strong> Settle Smart is guidance-only. No automatic actions, no messages sent, no money moved, no reminders/nudges, and no UPI/payment changes.</div>
'''

st.markdown(faq_html, unsafe_allow_html=True)

