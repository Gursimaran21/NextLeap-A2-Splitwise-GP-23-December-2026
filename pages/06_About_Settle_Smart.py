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

st.markdown("""
## What is Settle Smart?

**Settle Smart** is an AI-native, user-side workflow inside Splitwise that helps a person understand a real shared expense and build a **personal plan to fully settle it within 7 days of being added**.

It does **not** replace Splitwise's ledger or payment flow. It works on the messy reality around the ledger: unclear splits, payments made outside the app that were never recorded, disputed items, and the social awkwardness of asking for clarity.
""")

st.subheader("Business metric this MVP targets")
st.info("**Increase % of shared expenses fully settled within 7 days of being added.**")
st.markdown("Settle Smart acts on the pre-settlement steps: understand the balance -> verify the split -> resolve ambiguity -> take a clear user-side action.")

st.subheader("Who this is for")
st.markdown("""
- **Splitwise users in India** managing shared expenses across trips, flats, food orders, events, or office groups.
- **Users stuck before settlement** because the split, payment record, or context is unclear.
- **People who want clarity** and a personal next-step plan without awkward group nudges or payment automation.
""")

st.subheader("How it works (input -> output)")
st.markdown("""
| Step | What happens |
|---|---|
| **1. User input** | One expense: group type, description, total, who paid, participants/shares, paid/recorded status, days since added, goal, and optional messy notes (role labels only - Me / Friend A). |
| **2. AI parsing & checks** | Gemini reads the messy context, checks arithmetic and consistency, flags ambiguity, and identifies what is unconfirmed. |
| **3. Structured plan** | Plain-language summary, balance table, ambiguity flags, trust checks, missing-info questions, labeled safe assumptions, user-only next actions, a 7-day personal checklist, and copy-ready message drafts. |
| **4. User decides** | The user verifies the facts, updates records, and chooses manually whether to copy any draft message. Nothing is sent automatically. |
""")

st.subheader("What the MVP gives you")
st.markdown("""
- **Plain-language summary:** what the expense is, what is settled, and what is still unclear.
- **Balance & split view:** who owes what based on the user-provided split.
- **Ambiguity flags:** math mismatches, missing confirmations, disputed items, or unrecorded outside payments.
- **Trust checks:** what the user should verify before treating the expense as settled.
- **User-only next actions:** concrete steps the user can take (check receipt, update record, confirm split, etc.).
- **7-day personal checklist:** a practical plan to move the expense toward full settlement within 7 days.
- **Manual-copy drafts:** optional clarification/record-update message drafts the user can copy and send themselves.
""")

st.subheader("Example scenarios")
st.markdown("""
- **Trip expense:** a cab included someone who didn't travel; Settle Smart flags the split and suggests a user-side correction.
- **Outside UPI payment:** someone paid but it wasn't recorded in Splitwise; Settle Smart flags the trust gap and suggests recording verification.
- **Math mismatch:** shares don't add up to the total; Settle Smart blocks "settled now" and shows the difference.
- **Messy note:** user pastes informal notes; Settle Smart extracts structured details and highlights missing info.
""")

st.subheader("Why AI? (non-AI baseline)")
st.markdown("""
- **Non-AI baseline:** a static split calculator / FAQ can divide a total, but cannot parse unstructured notes, detect that one person was excluded from a cab, notice an unrecorded outside-UPI payment, or generate a contextual checklist and clarification drafts.
- **AI version:** handles messy real-world input, surfaces trust gaps explicitly, refuses to guess missing facts, and produces a structured, schema-validated personal plan (`MVPOutput` in `src/schemas.py`).
""")

st.subheader("How it supports the 7-day settlement metric")
st.markdown("""
Settle Smart targets the **pre-settlement friction** that delays closure: confusion about the amount, uncertainty about who paid, missing records, and unresolved disputes. By making the next step explicit, it helps users move expenses from **"unclear"** to **"ready to settle"** faster - supporting the goal of increasing the % of shared expenses fully settled within 7 days of being added.
""")

st.subheader("Product constraints (hard rules)")
st.markdown("""
- Does **not** move money, hold payment credentials, or contact anyone in a group on the user's behalf.
- Does **not** send automated reminders or nudges to people who owe money.
- No monetary incentives, rewards, or gamification.
- No changes to payments or UPI.
- Uses only user-provided / publicly accessible information. **Do not enter** UPI IDs, bank details, payment screenshots, phone numbers, or real names of people in respondents' groups.
- Draft messages are manual-copy only; the user chooses whether to send them.
""")

st.subheader("Where to try it")
st.markdown("""
Open the **Settle Smart** page from the top navigation to run the interactive workflow.

**Mentor test task:** Trip, total `12000`, paid by `Me`, 3 days since added; four equal shares of `3000` with Friend C excluded from the `2400` cab; Friend A paid by UPI but not recorded; Friend B unpaid; Friend C disputes the split. Verify that the plan flags the ambiguity, lists trust checks, gives user-only actions, and offers manual-copy drafts.
""")

st.info("Demo mode: if `GEMINI_API_KEY` is not configured, the page shows a cached sample plan for the mentor test task.")
