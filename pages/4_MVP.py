import json
from pathlib import Path

import pandas as pd
import streamlit as st

from src.llm import generate_structured, has_api_key
from src.prompts import MVP_SYSTEM_PROMPT, MVP_USER_PROMPT
from src.schemas import MVPOutput

st.title("4) MVP — Settle Clarity")
st.caption("AI-native workflow to help a user move a real shared expense toward settlement within 7 days. No nudges. No payments. No contact.")

with st.expander("Safety & constraints (must hold)"):
    st.markdown(
        """
- Does **not** move money, hold payment credentials, or contact anyone on your behalf.
- Does **not** send reminders/nudges to people who owe money.
- No monetary incentives, rewards, or gamification. No payment/UPI changes.
- Works only from information you provide. Do not enter UPI IDs, bank details, payment screenshots, phone numbers, or names of people in your group.
- Draft messages are for you to copy/send manually **only if you choose**.
"""
    )

with st.expander("Why AI? (non-AI baseline)"):
    st.markdown(
        """
**Non-AI version:** a static split calculator / FAQ can compute totals but cannot parse messy real-world input, detect inconsistencies, explain trust gaps, or generate a personalized personal-action plan.
**AI version:** parses messy expense context, produces structured outputs (balances, ambiguity flags, trust checks, user-only next actions, 7-day checklist), and asks clarifying questions when input is incomplete.
"""
    )

with st.expander("Mentor test script (sample task)"):
    st.markdown(
        """
1. Select **Trip**, total `12000`, who paid `Me`, days since added `3`.
2. Participants: `Me 3000, Friend A 3000, Friend B 3000, Friend C 3000` (Friend C not in cab).
3. Paid/recorded: `Friend A paid UPI to me (not recorded), Friend B not paid, Friend C says split is wrong`.
4. Goal: `I want to understand what's pending and settle my side`.
5. Click **Generate plan** and verify: ambiguity flags, trust checks, user-only actions, manual-copy drafts, 7-day checklist.
"""
    )

# Inputs
col1, col2 = st.columns(2)
with col1:
    group_type = st.selectbox("Group type", ["trip", "flatmates", "couple", "colleagues", "family", "other"])
    description = st.text_input("Expense description", "Goa Airbnb booking")
    total_amount = st.text_input("Total amount (INR)", "12000")
    who_paid = st.text_input("Who paid (use role labels like Me/Friend A)", "Me")
    days_since_added = st.number_input("Days since added", min_value=0, max_value=365, value=3)
with col2:
    participants = st.text_area("Participants and shares (messy is OK)", "Me - 3000\nFriend A - 3000\nFriend B - 3000\nFriend C - 3000")
    paid_status = st.text_area("What has been paid/recorded so far", "Friend A paid me by UPI but I didn't record it. Friend B hasn't paid. Friend C disputes cab split.")
    user_goal = st.selectbox("Your goal", ["I want to understand what's pending", "I want to settle my share", "I want to record/confirm settlements", "I want to check if the split is fair"])
    extra_context = st.text_area("Extra context (optional, messy notes)", "Cab was 2400 and Friend C didn't take cab. Some people may have paid cash.")

opportunity_focus = st.text_input("Chosen opportunity focus (from discovery)", value=st.session_state.get("metric_focus", {}).get("step", "Pre-settlement clarity & trust check"))
pain_points = st.text_input("Relevant pain points (from discovery)", "Split confusion, trust in balance, outside-UPI not recorded, social awkwardness")

model_name = st.text_input("Gemini model", value="gemini-1.5-pro")
generate = st.button("Generate plan", type="primary")

def demo_output() -> dict:
    return {
        "plain_language_summary": "You paid INR 12000 for Goa Airbnb (added 3 days ago). The intended split is INR 3000 each for 4 people, but Friend C disputes the cab-related part and one payment may have happened outside the app but is not recorded. The expense is not fully settled yet.",
        "balance_table": [
            {"person":"Me","role":"payer","amount":"paid 12000 / share 3000","status":"owed 9000 net"},
            {"person":"Friend A","role":"participant","amount":"owes 3000","status":"says paid by UPI; not recorded"},
            {"person":"Friend B","role":"participant","amount":"owes 3000","status":"not paid"},
            {"person":"Friend C","role":"participant","amount":"owes 3000 (disputed)","status":"disputed split"}
        ],
        "ambiguity_flags": ["Total shares equal 12000 but cab exclusion for Friend C is mentioned and not reflected in split.","Friend A payment is reported as done outside app but not recorded.","Cash payments may exist but are unspecified."],
        "trust_checks": ["Confirm whether cab (INR 2400) should exclude Friend C and recalculate shares.","Confirm with Friend A whether UPI payment was completed and for which expense.","Check if any cash payments were made and by whom before updating records."],
        "user_next_actions": ["Recalculate split with cab exclusion and confirm the final numbers yourself.","Record Friend A's payment only after you confirm you received it.","Decide if you want to settle/adjust your own share based on corrected split.","Use a copy-ready message below if you choose to ask for clarification manually."],
        "copy_ready_message_drafts": ["[Manual copy] Hi all — quick check so we settle the Goa Airbnb correctly: total is INR 12000. Friend C mentioned not taking the cab (INR 2400). Can we confirm the final split before settling? I'll update the record once confirmed.","[Manual copy] Hey Friend A — I think you sent UPI for the Goa Airbnb. Can you confirm the amount/date so I can mark it as recorded?"],
        "settle_plan_7_day": ["Day 1: Verify receipt/split and fix ambiguity.", "Day 2: Confirm your own share and record any confirmed payment you received.", "Day 3: If you choose, share the clarified split manually.", "Day 4-6: Record confirmed settlements as they happen.", "Day 7: Check whether all shares are paid/recorded; note remaining blockers."],
        "missing_info_questions": ["Was Friend C included in the cab cost?", "Did Friend A pay INR 3000 by UPI and was it received?", "Are there any other expenses in this trip that should be netted?"],
        "safe_assumptions": ["Assumed total INR 12000 and 4 equal shares of INR 3000 unless cab exclusion is confirmed.","Assumed Friend A's UPI payment is unconfirmed/unrecorded until you verify receipt."],
        "confidence_0_1": 0.62,
        "safety_note": "This plan does not move money, contact anyone, or change payments. It uses only the information you provided."
    }

if generate:
    if not description.strip() or not total_amount.strip() or not participants.strip():
        st.error("Please enter at least expense description, total amount, and participants/shares.")
        st.stop()
    payload = dict(
        opportunity_focus=opportunity_focus,
        pain_points=pain_points,
        group_type=group_type,
        description=description,
        total_amount=total_amount,
        who_paid=who_paid,
        participants=participants,
        paid_status=paid_status,
        days_since_added=days_since_added,
        user_goal=user_goal,
        extra_context=extra_context,
    )
    if not has_api_key():
        st.warning("No GEMINI_API_KEY found. Showing demo output (sample cached plan).")
        out = demo_output()
        raw = json.dumps(out, indent=2)
    else:
        prompt = MVP_USER_PROMPT.format(**payload)
        try:
            parsed, raw = generate_structured(prompt=prompt, system=MVP_SYSTEM_PROMPT, schema_model=MVPOutput, model_name=model_name)
            out = parsed.model_dump()
        except Exception as e:
            st.error(f"LLM error: {e}. Check your GEMINI_API_KEY/model, or use demo mode by removing the key.")
            st.stop()
    st.session_state["mvp_output"] = out
    st.session_state["mvp_raw"] = raw
    st.session_state["mvp_input"] = payload
    Path("data/last_mvp_output.json").write_text(json.dumps({"input": payload, "output": out, "raw": raw}, ensure_ascii=False, indent=2), encoding="utf-8")

out = st.session_state.get("mvp_output")
if out:
    st.divider()
    st.subheader("Plan")
    st.markdown(f"**Summary:** {out.get('plain_language_summary','')}")
    st.markdown("### Balance table")
    st.dataframe(pd.DataFrame(out.get("balance_table", [])), use_container_width=True)

    c1, c2 = st.columns(2)
    with c1:
        st.markdown("### Ambiguity flags")
        for x in out.get("ambiguity_flags", []): st.write(f"- {x}")
        st.markdown("### Trust checks")
        for x in out.get("trust_checks", []): st.write(f"- {x}")
    with c2:
        st.markdown("### Your next actions (user only)")
        for x in out.get("user_next_actions", []): st.write(f"- {x}")
        st.markdown("### Missing info questions")
        for x in out.get("missing_info_questions", []): st.write(f"- {x}")
        st.markdown("### Safe assumptions (if any)")
        for x in out.get("safe_assumptions", []): st.write(f"- {x}")

    st.markdown("### 7-day personal checklist")
    for x in out.get("settle_plan_7_day", []): st.write(f"- {x}")

    st.markdown("### Copy-ready drafts (manual — you choose whether to send)")
    for i, msg in enumerate(out.get("copy_ready_message_drafts", []), start=1):
        st.text_area(f"Draft {i}", msg, height=100)

    st.info(out.get("safety_note", ""))
    st.caption(f"Confidence: {out.get('confidence_0_1', 0)}")
    st.download_button("Download MVP JSON", data=json.dumps(out, ensure_ascii=False, indent=2), file_name="mvp_output.json", mime="application/json")
