import base64
import json
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

from src.llm import generate_structured, has_api_key
from src.prompts import MVP_SYSTEM_PROMPT, MVP_USER_PROMPT
from src.schemas import MVPOutput

PROMPT_VERSION = "settlesmart-v2-2026-12-24"

_icon = Path(__file__).resolve().parents[1] / "assets" / "Settle Smart Expense Harmony.png"
if _icon.exists():
    _b64 = base64.b64encode(_icon.read_bytes()).decode()
    st.markdown(
        f"""
<div style="display:flex;align-items:center;gap:10px;margin-bottom:0;">
  <img src="data:image/png;base64,{_b64}" alt="Settle Smart icon" style="width:56px;height:56px;object-fit:contain;" />
  <h1 style="color:#1CC29F;margin:0;">Settle Smart</h1>
</div>
""",
        unsafe_allow_html=True,
    )
else:
    st.markdown("<h1 style='color:#1CC29F; margin-bottom:0;'>Settle Smart</h1>", unsafe_allow_html=True)
st.caption(
    "Helps a user understand shared-expense settlement status and what needs review. "
    "No money movement, no reminders, no contacting anyone."
)

# Interactive prototype (standalone HTML)
_proto_path = Path(__file__).resolve().parents[1] / "assets" / "settle_smart_prototype.html"
if _proto_path.exists():
    components.html(_proto_path.read_text(encoding="utf-8"), height=900, scrolling=True)
else:
    st.warning("Prototype file not found: assets/settle_smart_prototype.html")

st.markdown("---")
st.markdown("## Live AI analysis (Gemini) — optional")
st.caption("Optional: run a live Gemini-structured settlement plan from your own input (uses only the information you provide). The prototype above remains the main demo.")

DEMO_CASE = {
    "group_type": "Trip",
    "description": "Trip expense (mentor test task)",
    "total_amount": 12000.0,
    "who_paid": "Me",
    "participants": "Me, Friend A, Friend B, Friend C",
    "shares": "Me: 3000\nFriend A: 3000\nFriend B: 3000\nFriend C: 3000",
    "external_payment_made": "Not sure",
    "current_status": "Not sure / needs review",
    "notes": "Friend C excluded from the Rs 2400 cab. Friend A paid by UPI but not recorded. Friend B unpaid. Friend C disputes the split. 3 days since added."
}
CACHED_SAMPLE = {
    "expense_status": "needs_review",
    "expense_accuracy": "needs_review",
    "payment_status": "unknown",
    "total_expense": 12000,
    "settled_amount": 0,
    "outstanding_amount": 12000,
    "settlement_readiness": "not_ready",
    "discrepancies": [
        "Friend C is marked as an equal share (Rs 3000) but is excluded from the Rs 2400 cab.",
        "Friend A is reported to have paid by UPI, but payment is not recorded/confirmed.",
        "Friend C disputes the split, so the final split is not confirmed."
    ],
    "missing_information": [
        "Was Friend A's UPI payment received and should it be recorded?",
        "What is the corrected split after excluding Friend C from the Rs 2400 cab?",
        "Did Friend B pay any amount?"
    ],
    "recommendations": [
        "Recalculate the split excluding Friend C from the Rs 2400 cab and update the record.",
        "Confirm whether Friend A's UPI payment was actually received before marking it recorded.",
        "Mark the case as needs review until the disputed split and payment confirmations are resolved."
    ],
    "clarifying_questions": [
        "What is the agreed split after removing Friend C from the cab cost?",
        "Can you confirm Friend A's UPI payment was received?"
    ],
    "summary": "This trip expense is not ready to settle. The split is disputed (Friend C excluded from cab), one payment may have happened outside the app but is unrecorded, and confirmations are missing.",
    "confidence_0_1": 0.86,
    "safety_note": "This analysis does not move money, contact anyone, or change payments. It uses only the information you provided."
}

if not has_api_key():
    st.info("Demo mode: GEMINI_API_KEY is not configured. Showing a cached sample plan for the mentor test task. Add your key in .streamlit/secrets.toml or environment for live analysis.")
    st.json(CACHED_SAMPLE)
else:
    with st.form("live_gemini_form"):
        c1, c2 = st.columns(2)
        with c1:
            group_type = st.selectbox("Group type", ["Trip", "Flatmates", "Couple", "Colleagues", "Family", "Other"], index=0)
            description = st.text_input("Description", value=DEMO_CASE["description"])
            total_amount = st.number_input("Total amount (Rs.)", min_value=0.0, value=float(DEMO_CASE["total_amount"]), step=100.0)
            who_paid = st.text_input("Who paid initially", value=DEMO_CASE["who_paid"])
            participants = st.text_input("Participants", value=DEMO_CASE["participants"])
        with c2:
            external_payment_made = st.selectbox("External payment made?", ["Not sure", "Yes", "No"], index=0)
            current_status = st.selectbox("Current status", ["Not sure / needs review", "Unsettled", "Partially settled", "Settled (all paid/recorded)"], index=0)
            shares = st.text_area("Individual shares (one per line)", value=DEMO_CASE["shares"], height=100)
        notes = st.text_area("Extra context / messy notes (role labels only)", value=DEMO_CASE["notes"], height=100)
        submitted = st.form_submit_button("Generate live settlement plan")

    if submitted:
        user_prompt = MVP_USER_PROMPT.format(
            group_type=group_type,
            description=description,
            total_amount=total_amount,
            who_paid=who_paid,
            participants=participants,
            shares=shares,
            external_payment_made=external_payment_made,
            current_status=current_status,
            notes=notes,
        )
        try:
            model_out, raw = generate_structured(
                prompt=user_prompt,
                system=MVP_SYSTEM_PROMPT,
                schema_model=MVPOutput,
                model="gemini-1.5-pro",
                temperature=0.2,
            )
            st.success("Live plan generated.")
            st.json(model_out.model_dump())
            with st.expander("Raw JSON"):
                st.code(raw, language="json")
        except Exception as e:
            st.error(f"Could not generate live plan: {e}")
            st.info("Showing cached sample plan instead.")
            st.json(CACHED_SAMPLE)
