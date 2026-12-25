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
  <div style="font-weight:700;color:#1CC29F;margin-bottom:10px;font-size:16px;">What it does</div>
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
  <div style="font-weight:700;color:#8A1F1F;margin-bottom:10px;font-size:16px;">What it does not do</div>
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
  <div style="font-size:12px;font-weight:700;letter-spacing:0.04em;opacity:0.95;margin-bottom:6px;">NORTH STAR METRIC</div>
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
  <div style="font-weight:700;color:#127A63;margin-bottom:8px;">Why this metric</div>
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
  <div style="font-weight:700;color:#127A63;margin-bottom:8px;">What "fully settled" means</div>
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
  <div style="font-weight:700;color:#127A63;margin-bottom:8px;">How Settle Smart influences it</div>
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
    ("Splitwise users in India", "Managing shared expenses across trips, flats, food orders, events, or office groups."),
    ("The person who paid or tracks it", "Wants to know whether an expense can actually be marked settled - with clear reasons."),
    ("Users stuck before settlement", "Split, payment record, or context is unclear (missing confirmation, dispute, or outside UPI paid but not recorded)."),
    ("Flatmates / roommates", "Handling recurring shared bills where small mismatches and missed records pile up over time."),
    ("Trip / event organizers", "Dealing with messy group expenses, exclusions (e.g., someone did not take a cab), and partial payments."),
    ("People who want clarity without awkwardness", "Need a personal next-step plan and manual-copy drafts - without nudges, reminders, or payment automation."),
]
rows = [who[:3], who[3:]]
for row in rows:
    cols = st.columns(3)
    for col, (title, desc) in zip(cols, row):
        with col:
            st.markdown(
                f'''
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:16px;min-height:150px;margin-bottom:12px;">
  <div style="display:inline-block;background:#E8F8F2;color:#127A63;border:1px solid #CFEFE5;border-radius:999px;padding:4px 10px;font-size:11px;font-weight:700;margin-bottom:10px;">FOR</div>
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
        "app_does": "Gemini reads the expense and notes, checks arithmetic/consistency (shares vs total, participant count), detects missing confirmations/unrecorded outside payments/disputed items, separates facts from assumptions, and flags contradictions without guessing.",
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
        "app_does": "Generates a plain-language summary, balance/split view, ambiguity flags, trust checks, missing-info questions, labeled safe assumptions, user-only next actions, a 7-day personal checklist, and optional copy-ready drafts.",
        "output": "A practical user-side settlement plan (what is clear now, what blocks settlement, and what to do next).",
        "body": "The plan is designed for action: what is clear now, what is blocking settlement, what you should verify, and what you can do next (without contacting anyone automatically).",
        "tip": "<strong>Example output:</strong> \"Cannot mark settled yet - Rs. 200 mismatch\" + a checklist to verify receipt, fix split, and confirm records within 7 days.",
        "why": "<strong>Why this matters:</strong> A clear plan reduces decision fatigue and makes the next step obvious, which helps close expenses within 7 days.",
        "out": "A practical, user-side plan to move the expense from unclear to ready to settle within 7 days.",
    },
    {
        "n": "4",
        "title": "You review, decide, and take action",
        "you_do": "Verify facts (receipt/split/records), update details, choose next actions, and manually copy a draft only if you want to.",
        "app_does": "Keeps actions user-only: no money movement, no reminders/nudges, no contacting anyone, no UPI/payment changes. Supports status tracking (needs review / clarified / record updated / settled).",
        "output": "A user-confirmed closure path (or a clear blocked/needs-review status) with next steps.",
        "body": "You stay in control: no money is moved, no one is contacted, and no payment/UPI flow is changed by the app. You can mark the status as needs review, clarified, record updated, or settled based on your own confirmation.",
        "tip": "<strong>Example action:</strong> correct the split, mark \"record updated\" after checking the outside UPI payment, then manually copy a clarification draft if needed.",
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
    <div style="background:#FFFFFF;border:1px solid #E3F2EE;border-radius:10px;padding:12px;"><div style="font-weight:700;color:#1CC29F;font-size:12px;margin-bottom:4px;">OUTPUT</div><div style="color:#2F5E57;font-size:13px;line-height:1.6;">A personal settlement plan (summary, checks, next actions, 7-day checklist, drafts).</div></div>
    <div style="background:#FFFFFF;border:1px solid #E3F2EE;border-radius:10px;padding:12px;"><div style="font-weight:700;color:#1CC29F;font-size:12px;margin-bottom:4px;">USER CONTROL</div><div style="color:#2F5E57;font-size:13px;line-height:1.6;">You review and decide; no money movement or auto-contact.</div></div>
  </div>
</div>
''',
    unsafe_allow_html=True,
)

st.markdown('<h3 style="color:#127A63;margin-top:18px;margin-bottom:8px;">How Settle Smart works end-to-end</h3>', unsafe_allow_html=True)
st.markdown(
    '''
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:16px;margin-bottom:6px;color:#2F5E57;font-size:14px;line-height:1.7;">
  <div style="margin-bottom:12px;">
    <strong>1. User adds one expense</strong>
    <ul style="margin:6px 0 0 18px;padding:0;">
      <li>Enters structured fields (group type, description, total, who paid, participants/shares, paid/recorded status, days since added, goal).</li>
      <li>Optionally pastes messy notes using role labels only (Me / Friend A / Friend B).</li>
    </ul>
  </div>
  <div style="margin-bottom:12px;">
    <strong>2. App prepares and validates the input</strong>
    <ul style="margin:6px 0 0 18px;padding:0;">
      <li>Checks share-total math and participant-count consistency.</li>
      <li>Detects missing confirmations, disputed items, and unrecorded outside payments.</li>
      <li>Separates confirmed facts from assumptions and flags contradictions (no guessing).</li>
    </ul>
  </div>
  <div style="margin-bottom:12px;">
    <strong>3. AI generates a structured settlement plan</strong>
    <ul style="margin:6px 0 0 18px;padding:0;">
      <li>Plain-language summary of what is settled vs unclear.</li>
      <li>Balance/split view, ambiguity flags, trust checks, and missing-info questions.</li>
      <li>User-only next actions, a 7-day personal checklist, and optional manual-copy drafts.</li>
    </ul>
  </div>
  <div style="margin-bottom:12px;">
    <strong>4. User reviews and takes action (user-only)</strong>
    <ul style="margin:6px 0 0 18px;padding:0;">
      <li>Verifies receipt/split/records and corrects details if needed.</li>
      <li>Updates status (needs review / clarified / record updated / settled) based on confirmation.</li>
      <li>Manually copies a draft message only if they choose to (nothing is auto-sent).</li>
    </ul>
  </div>
  <div>
    <strong>5. Outcome and metric impact</strong>
    <ul style="margin:6px 0 0 18px;padding:0;">
      <li>Expense moves from <strong>unclear</strong> to <strong>ready to settle</strong> (or <strong>settled</strong> when confirmed).</li>
      <li>Blockers are resolved faster through clear next steps, supporting the 7-day settlement metric.</li>
      <li>Guardrails hold throughout: no money movement, no payment credentials, no nudges, no contacting others, no UPI/payment changes.</li>
    </ul>
  </div>
</div>
''',
    unsafe_allow_html=True,
)

st.markdown('<h2 style="color:#1CC29F;margin-bottom:10px;">What the MVP gives you</h2>', unsafe_allow_html=True)
items = [
    ("Plain-language summary", "What the expense is, what is settled, and what is still unclear - in simple, user-facing language."),
    ("Balance & split view", "Who owes what based on the user-provided split, including payer/share context."),
    ("Ambiguity flags", "Math mismatches, missing confirmations, disputed items, or unrecorded outside payments that block settlement."),
    ("Trust checks", "What the user should verify before treating the expense as settled (receipt, record, split, confirmation)."),
    ("Missing-info questions", "Clear prompts for details the user still needs to confirm (without guessing)."),
    ("Safe assumptions (labeled)", "Any assumptions are explicitly marked so the user can accept or correct them."),
    ("User-only next actions", "Concrete steps the user can take (check receipt, update record, confirm split, mark clarified, etc.)."),
    ("7-day personal checklist", "A practical day-by-day plan to move the expense toward full settlement within 7 days."),
    ("Manual-copy drafts", "Optional clarification/record-update drafts the user can copy and send themselves (no auto-send)."),
    ("Status visibility", "Shows whether the case is ready to settle, needs review, or blocked."),
]
for i in range(0, len(items), 2):
    cols = st.columns(2)
    for col, (title, desc) in zip(cols, items[i:i+2]):
        with col:
            st.markdown(
                f'''
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px;margin-bottom:12px;min-height:112px;">
  <div style="font-weight:700;color:#127A63;font-size:15px;margin-bottom:6px;">{title}</div>
  <div style="color:#2F5E57;font-size:13px;line-height:1.7;">{desc}</div>
</div>
''',
                unsafe_allow_html=True,
            )

st.markdown('<h2 style="color:#1CC29F;margin-bottom:10px;">Example scenarios</h2>', unsafe_allow_html=True)
scenarios = [
    ("Trip expense (exclusion issue)", "A cab was included for someone who didn't travel. Settle Smart flags the split mismatch, explains the impact, and suggests a user-side correction before settlement.", "#E8F8F2", "#127A63"),
    ("Outside UPI payment not recorded", "Someone paid outside the app but the record wasn't updated. Settle Smart flags the trust gap, asks for confirmation, and suggests updating the record (no payment action).", "#F7FAFF", "#3A6EA5"),
    ("Math mismatch", "Shares don't add up to the total (e.g., Rs. 4,800 vs Rs. 5,000). Settle Smart blocks \"settled now\" and shows the exact difference.", "#FFF8F7", "#8A1F1F"),
    ("Messy note / incomplete context", "User pastes informal notes. Settle Smart extracts structured details, highlights missing info, and labels assumptions instead of guessing.", "#FFFDF3", "#6A5A1F"),
    ("Disputed split", "One participant disagrees with an item in the split. Settle Smart marks the case as needs review and gives user-only next steps to clarify and confirm.", "#FFF8F7", "#8A1F1F"),
    ("Partial confirmation", "Some people confirmed, others didn't. Settle Smart shows what's confirmed vs pending and creates a 7-day checklist to close the remaining blockers.", "#F7FCFA", "#127A63"),
]
for i in range(0, len(scenarios), 2):
    cols = st.columns(2)
    for col, (title, desc, bg, accent) in zip(cols, scenarios[i:i+2]):
        with col:
            st.markdown(
                f'''
<div style="background:{bg};border:1px solid #D7EFE7;border-radius:14px;padding:16px;margin-bottom:12px;min-height:140px;">
  <div style="font-weight:700;color:{accent};font-size:15px;margin-bottom:8px;">{title}</div>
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
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:16px;min-height:280px;">
  <div style="font-weight:700;color:#6B7280;margin-bottom:8px;">Non-AI baseline</div>
  <div style="color:#2F5E57;font-size:14px;line-height:1.7;">
    <ul style="margin:0 0 0 18px;padding:0;">
      <li>Static split calculator works only when input is already clean and structured.</li>
      <li>FAQs/rules explain concepts, but cannot interpret a specific messy expense case.</li>
      <li>Fixed forms/checklists cannot adapt to exclusions, partial confirmations, disputes, or unrecorded outside payments.</li>
    </ul>
  </div>
</div>
''',
        unsafe_allow_html=True,
    )
with c2:
    st.markdown(
        '''
<div style="background:#FFF8F7;border:1px solid #F2D7D5;border-radius:14px;padding:16px;min-height:280px;">
  <div style="font-weight:700;color:#8A1F1F;margin-bottom:8px;">Where the baseline fails</div>
  <div style="color:#6B3A3A;font-size:14px;line-height:1.7;">
    <ul style="margin:0 0 0 18px;padding:0;">
      <li>Cannot parse unstructured notes ("Friend C didn't take cab", "A paid outside app").</li>
      <li>Cannot detect contradictions (shares don't add up, settled status but confirmation missing).</li>
      <li>Cannot produce case-specific next steps, 7-day checklist, and clarification drafts.</li>
      <li>Forces manual reasoning through ambiguity, delaying settlement.</li>
    </ul>
  </div>
</div>
''',
        unsafe_allow_html=True,
    )
with c3:
    st.markdown(
        '''
<div style="background:#F3FBF8;border:1px solid #D7EFE7;border-radius:14px;padding:16px;min-height:280px;">
  <div style="font-weight:700;color:#127A63;margin-bottom:8px;">Why AI is needed in Settle Smart</div>
  <div style="color:#2F5E57;font-size:14px;line-height:1.7;">
    <ul style="margin:0 0 0 18px;padding:0;">
      <li>Converts messy real-world input into structured, checkable fields.</li>
      <li>Surfaces trust gaps explicitly (missing confirmation, unrecorded payment, disputed split).</li>
      <li>Refuses to guess missing facts; labels assumptions and asks for verification.</li>
      <li>Produces a contextual, schema-validated personal plan (<code>MVPOutput</code>) with user-only next actions and manual-copy drafts.</li>
    </ul>
  </div>
</div>
''',
        unsafe_allow_html=True,
    )

st.markdown('<h2 style="color:#1CC29F;margin-bottom:10px;">How it supports the 7-day settlement metric</h2>', unsafe_allow_html=True)
st.markdown(
    '''
<div style="background:#F3FBF8;border:1px solid #D7EFE7;border-radius:14px;padding:16px;margin-bottom:14px;color:#2F5E57;line-height:1.7;">
  Settle Smart targets <strong>pre-settlement friction</strong> (confusion about amount, who paid, missing records, unresolved disputes) and helps users move expenses from <strong>"unclear"</strong> to <strong>"ready to settle"</strong> faster.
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
  <div style="display:inline-block;background:#E8F8F2;color:#127A63;border:1px solid #CFEFE5;border-radius:999px;padding:4px 10px;font-size:11px;font-weight:700;margin-bottom:8px;">{day}</div>
  <div style="font-weight:700;color:#127A63;margin-bottom:6px;font-size:15px;">{title}</div>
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
  <div style="font-weight:700;color:#8A1F1F;margin-bottom:8px;">Before</div>
  <div style="color:#6B3A3A;font-size:14px;line-height:1.7;">"I think this is settled, but I'm not sure." <br><strong>Result:</strong> expense stays pending.</div>
</div>
''',
        unsafe_allow_html=True,
    )
with b2:
    st.markdown(
        '''
<div style="background:#F3FBF8;border:1px solid #D7EFE7;border-radius:14px;padding:16px;min-height:150px;">
  <div style="font-weight:700;color:#127A63;margin-bottom:8px;">After</div>
  <div style="color:#2F5E57;font-size:14px;line-height:1.7;">"I know exactly what's missing and what to do next." <br><strong>Result:</strong> faster path to confirmed settlement.</div>
</div>
''',
        unsafe_allow_html=True,
    )

st.markdown(
    '''
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:16px;margin-top:12px;">
  <div style="font-weight:700;color:#127A63;margin-bottom:10px;">Blocker-to-action examples (how delay is reduced)</div>
  <div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;">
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
    ("1", "No money movement / no payment actions", ["Does not move money, collect payments, or trigger UPI/payment flows.", "Does not hold payment credentials or access bank/UPI accounts.", "No changes to payments or UPI."]),
    ("2", "No contacting others / no nudges", ["Does not contact anyone in a group on the user's behalf.", "Does not send automated reminders or nudges to people who owe money.", "Draft messages are manual-copy only; the user chooses whether to send them."]),
    ("3", "No incentives / gamification", ["No monetary incentives, rewards, cashback, discounts, or gamification."]),
    ("4", "Data & privacy boundaries", ["Uses only user-provided / publicly accessible information.", "Do not enter: UPI IDs, bank details, payment screenshots, phone numbers, or real names of people in respondents' groups.", "Use role labels only (Me / Friend A / Friend B) when sharing examples or notes."]),
    ("5", "AI behavior guardrails", ["AI can summarize, validate, flag ambiguity, and suggest user-only next steps.", "AI must not guess missing facts; it should label assumptions and ask for verification.", "Final decisions (edit record, mark clarified, mark settled) remain with the user."]),
]
row1 = st.columns(3)
for col, (n, title, items) in zip(row1, constraints[:3]):
    with col:
        lis = "".join([f"<li>{it}</li>" for it in items])
        st.markdown(f'''
<div style="background:#FFF8F7;border:1px solid #F2D7D5;border-radius:14px;padding:16px;min-height:220px;margin-bottom:12px;">
  <div style="display:flex;align-items:center;gap:8px;margin-bottom:8px;"><span style="background:#8A1F1F;color:#fff;border-radius:999px;width:24px;height:24px;display:inline-flex;align-items:center;justify-content:center;font-size:12px;font-weight:700;">{n}</span><div style="font-weight:700;color:#8A1F1F;font-size:15px;">{title}</div></div>
  <ul style="margin:0 0 0 18px;padding:0;color:#6B3A3A;font-size:13px;line-height:1.7;">{lis}</ul>
</div>''', unsafe_allow_html=True)
row2 = st.columns(2)
for col, (n, title, items) in zip(row2, constraints[3:]):
    with col:
        lis = "".join([f"<li>{it}</li>" for it in items])
        st.markdown(f'''
<div style="background:#FFF8F7;border:1px solid #F2D7D5;border-radius:14px;padding:16px;min-height:180px;margin-bottom:12px;">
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
    <li>Open <strong>Settlement Summary</strong> to see the 7-day checklist and manual-copy drafts.</li>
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
    <strong>Verify:</strong> the plan flags ambiguity, lists trust checks, gives user-only actions, and offers manual-copy drafts.
  </div>
</div>
<div style="background:#E8F8F2;border:1px solid #CFEFE5;border-radius:14px;padding:14px 16px;margin-top:12px;color:#127A63;font-size:14px;line-height:1.7;">
  <strong>Demo mode:</strong> if <code>GEMINI_API_KEY</code> is not configured, the page shows a cached sample plan for the mentor test task. In live mode, use your own API key in environment/secrets.
</div>
''',
    unsafe_allow_html=True,
)

