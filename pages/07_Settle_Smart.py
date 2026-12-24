import json
from pathlib import Path

import pandas as pd
import streamlit as st

from src.llm import generate_structured, has_api_key
from src.prompts import MVP_SYSTEM_PROMPT, MVP_USER_PROMPT
from src.schemas import MVPOutput

st.title("SettleSmart AI")
st.caption(
    "An AI-native MVP that helps a user understand shared-expense settlement status and what needs review. "
    "No money movement, no reminders, no contacting anyone."
)

# -----------------------------
# Session state
# -----------------------------
if "ss_expenses" not in st.session_state:
    st.session_state["ss_expenses"] = []  # saved analyzed expenses
if "ss_last_analysis" not in st.session_state:
    st.session_state["ss_last_analysis"] = None
if "ss_last_input" not in st.session_state:
    st.session_state["ss_last_input"] = None

# -----------------------------
# Helpers
# -----------------------------
def money(v):
    try:
        return f"Rs.{float(v):,.0f}"
    except Exception:
        return f"Rs.{v}"


def demo_output(payload: dict) -> dict:
    total = float(payload.get("total_amount") or 5000)
    external = payload.get("external_payment") == "Yes"
    status = str(payload.get("payment_status") or "")
    # Illustrative, deterministic demo aligned to the spec
    if "Partially" in status or external:
        settled = round(total * 0.7)
        outstanding = round(total - settled)
        return {
            "expense_status": "partially_settled",
            "expense_accuracy": "needs_review",
            "payment_status": "partially_settled",
            "total_expense": total,
            "settled_amount": settled,
            "outstanding_amount": outstanding,
            "settlement_readiness": "needs_review",
            "discrepancies": [
                "One external payment is reported but not confirmed/recorded.",
                "Individual shares should be confirmed against the total before marking settled."
            ],
            "missing_information": [
                "Confirmation of the external payment (amount and who it was for).",
                "Payment status of the remaining participant share(s)."
            ],
            "recommendations": [
                "Review the expense split and confirm the total matches all participant shares.",
                "Confirm whether the external payment actually happened, then record it yourself.",
                "Check your own share and settle/record it if pending.",
                "Mark the expense settled only after every participant share is paid or recorded."
            ],
            "clarifying_questions": [
                "Which participant's external payment needs confirmation, and for how much?",
                "Do the individual shares add up exactly to the total amount?",
                "Has every participant's share been paid or recorded as paid?"
            ],
            "summary": (
                f"{payload.get('description','This expense')} totals {money(total)}. "
                f"Based on the information provided, about {money(settled)} appears settled and {money(outstanding)} is still outstanding. "
                "Because an external payment needs confirmation, this expense needs review before it can be considered fully settled."
            ),
            "confidence_0_1": 0.74,
            "safety_note": "This analysis does not move money, contact anyone, or change payments. It uses only the information you provided."
        }
    return {
        "expense_status": "needs_review",
        "expense_accuracy": "unclear",
        "payment_status": "unknown",
        "total_expense": total,
        "settled_amount": 0,
        "outstanding_amount": total,
        "settlement_readiness": "needs_review",
        "discrepancies": [
            "Payment/settlement evidence is incomplete."
        ],
        "missing_information": [
            "Which participants have paid their shares.",
            "Whether any payment happened outside the app and was recorded."
        ],
        "recommendations": [
            "Confirm each participant's share against the total.",
            "Record any payment you have already made/received.",
            "Review missing information before treating this expense as settled."
        ],
        "clarifying_questions": [
            "Do the individual shares add up to the total?",
            "Which shares are already paid or recorded as paid?"
        ],
        "summary": (
            f"{payload.get('description','This expense')} totals {money(total)}. "
            "The provided information is not enough to confirm settlement, so the expense needs review."
        ),
        "confidence_0_1": 0.55,
        "safety_note": "This analysis does not move money, contact anyone, or change payments. It uses only the information you provided."
    }


def compute_dashboard(expenses: list[dict]) -> dict:
    total_shared = len(expenses)
    settled = [e for e in expenses if e.get("expense_status") == "settled"]
    unresolved = [e for e in expenses if e.get("expense_status") != "settled"]
    outstanding = sum(float(e.get("outstanding_amount") or 0) for e in expenses)
    total_amount = sum(float(e.get("total_expense") or 0) for e in expenses)
    settled_amount = sum(float(e.get("settled_amount") or 0) for e in expenses)
    if total_shared == 0:
        status = "No expenses analyzed yet"
    elif not unresolved:
        status = "All analyzed expenses reconciled"
    else:
        status = f"{len(unresolved)} of {total_shared} expense(s) need review/reconciliation"
    return {
        "total_shared": total_shared,
        "total_outstanding": outstanding,
        "settled_count": len(settled),
        "unresolved_count": len(unresolved),
        "reconciliation_status": status,
        "total_amount": total_amount,
        "settled_amount": settled_amount,
    }

# -----------------------------
# AI-native evidence (required)
# -----------------------------
with st.expander("What makes this AI-native? (required)"):
    st.markdown(
        """
**1. System Prompt** - instructions telling the AI how to analyse expense information (accuracy, status, discrepancies, missing info) and what it must never do.
**2. Context Engineering** - the user's expense details, participant shares, payment status, and settlement rules are passed as structured context.
**3. Structured Output** - the model returns predictable JSON validated against a schema (`expense_status`, amounts, discrepancies, missing info, recommendations, etc.).
**4. Ambiguous Input Handling** - when information is missing or contradictory, the AI flags it, sets status to `needs_review`, and asks clarifying questions instead of inventing an answer.
"""
    )
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("**System prompt (actual)**")
        st.code(MVP_SYSTEM_PROMPT, language="text")
    with c2:
        st.markdown("**Structured output schema (example)**")
        st.code(
            json.dumps(
                {
                    "expense_status": "partially_settled",
                    "expense_accuracy": "needs_review",
                    "payment_status": "partially_settled",
                    "total_expense": 5000,
                    "settled_amount": 3500,
                    "outstanding_amount": 1500,
                    "settlement_readiness": "needs_review",
                    "discrepancies": ["External payment requires confirmation"],
                    "missing_information": ["Payment status of participant 3"],
                    "recommendations": ["Action the current user can review"],
                    "clarifying_questions": ["Question to resolve ambiguity"],
                    "summary": "...",
                    "confidence_0_1": 0.0,
                    "safety_note": "..."
                },
                indent=2,
            ),
            language="json",
        )

with st.expander("Safety & constraints (must hold)"):
    st.markdown(
        """
- Does **not** move money, hold payment credentials, or contact anyone on your behalf.
- Does **not** send reminders/nudges to people who owe money.
- No monetary incentives, rewards, or gamification. No payment/UPI changes.
- Works only from information you provide. Do not enter UPI IDs, bank details, payment screenshots, phone numbers, or names of people in your group.
"""
    )

# -----------------------------
# MVP pages (tabs)
# -----------------------------
tab1, tab2, tab3, tab4 = st.tabs(
    ["1) Home Dashboard", "2) Add Expense Information", "3) AI Expense Analysis", "4) Settlement Summary"]
)

# =============================
# Page 1: Home Dashboard
# =============================
with tab1:
    st.subheader("Home Dashboard")
    metrics = compute_dashboard(st.session_state["ss_expenses"])
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Total shared expenses", metrics["total_shared"])
    m2.metric("Total outstanding balance", money(metrics["total_outstanding"]))
    m3.metric("Settled expenses", metrics["settled_count"])
    m4.metric("Unresolved expenses", metrics["unresolved_count"])
    st.info(f"**Expense reconciliation status:** {metrics['reconciliation_status']}")

    if st.session_state["ss_expenses"]:
        st.markdown("### Analyzed expenses")
        rows = []
        for i, e in enumerate(st.session_state["ss_expenses"], start=1):
            rows.append(
                {
                    "#": i,
                    "Description": e.get("description", ""),
                    "Total": money(e.get("total_expense", 0)),
                    "Settled": money(e.get("settled_amount", 0)),
                    "Outstanding": money(e.get("outstanding_amount", 0)),
                    "Status": e.get("expense_status", ""),
                    "Readiness": e.get("settlement_readiness", ""),
                }
            )
        st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)
        if st.button("Clear dashboard data"):
            st.session_state["ss_expenses"] = []
            st.session_state["ss_last_analysis"] = None
            st.session_state["ss_last_input"] = None
            st.rerun()
    else:
        st.caption("No expenses yet. Add one in **Add Expense Information** and run AI analysis.")

# =============================
# Page 2: Add Expense Information
# =============================
with tab2:
    st.subheader("Add Expense Information")
    st.caption("Enter details. Use role labels (Me, Participant 2) - no real names, phone numbers, UPI IDs, or bank details.")

    with st.form("expense_form"):
        c1, c2 = st.columns(2)
        with c1:
            group_type = st.selectbox("Group type", ["Trip", "Flatmates", "Couple", "Colleagues", "Family", "Other"])
            description = st.text_input("Expense description", value="Dinner at restaurant")
            total_amount = st.number_input("Total amount (INR)", min_value=0.0, value=5000.0, step=100.0)
            participant_count = st.number_input("Number of participants", min_value=1, max_value=50, value=4, step=1)
        with c2:
            who_paid = st.selectbox("Who paid initially", ["Me", "Participant 2", "Participant 3", "Participant 4", "Another participant", "Multiple people"])
            external_payment = st.selectbox("Was an external payment made? (cash/UPI outside app)", ["No", "Yes", "Not sure"])
            payment_status = st.selectbox(
                "Current payment status",
                ["Unsettled", "Partially settled", "Settled (all paid/recorded)", "Not sure / needs review"],
            )
            individual_shares = st.text_area(
                "Individual shares (one per line)",
                value="Me: Rs.1250\nParticipant 2: Rs.1250\nParticipant 3: Rs.1250\nParticipant 4: Rs.1250",
                height=120,
            )
        extra_context = st.text_area(
            "Extra context / notes (optional, messy is OK)",
            value="Participant 3 said they paid Rs.1250 by UPI outside the app, but I have not confirmed it.",
            height=90,
        )
        model_name = st.text_input("Gemini model", value="gemini-1.5-pro")
        submitted = st.form_submit_button("Analyze expense with AI", type="primary")

    if submitted:
        if not description.strip() or total_amount <= 0:
            st.error("Please enter an expense description and a total amount greater than 0.")
        else:
            payload = {
                "group_type": group_type,
                "description": description.strip(),
                "total_amount": float(total_amount),
                "participant_count": int(participant_count),
                "who_paid": who_paid,
                "individual_shares": individual_shares.strip(),
                "external_payment": external_payment,
                "payment_status": payment_status,
                "extra_context": extra_context.strip(),
            }

            if not has_api_key():
                st.warning("No GEMINI_API_KEY found. Showing demo AI output (illustrative).")
                out = demo_output(payload)
                raw = json.dumps(out, indent=2)
            else:
                prompt = MVP_USER_PROMPT.format(**payload)
                try:
                    with st.spinner("Analyzing expense..."):
                        parsed, raw = generate_structured(
                            prompt=prompt,
                            system=MVP_SYSTEM_PROMPT,
                            schema_model=MVPOutput,
                            model_name=model_name,
                        )
                    out = parsed.model_dump()
                except Exception as e:
                    st.error(f"LLM error: {e}. Check GEMINI_API_KEY/model, or remove the key to use demo mode.")
                    st.stop()

            # persist
            record = {**out, "description": payload["description"], "group_type": payload["group_type"], "input": payload}
            st.session_state["ss_last_analysis"] = out
            st.session_state["ss_last_input"] = payload
            st.session_state["ss_last_raw"] = raw
            # replace same-description entry or append
            replaced = False
            for idx, ex in enumerate(st.session_state["ss_expenses"]):
                if ex.get("description") == payload["description"] and ex.get("total_expense") == out.get("total_expense"):
                    st.session_state["ss_expenses"][idx] = record
                    replaced = True
                    break
            if not replaced:
                st.session_state["ss_expenses"].append(record)
            Path("data/last_mvp_output.json").write_text(
                json.dumps({"input": payload, "output": out, "raw": raw}, ensure_ascii=False, indent=2),
                encoding="utf-8",
            )
            st.success("Analysis complete. Open **AI Expense Analysis** and **Settlement Summary** tabs.")

    # show the context that will be/was sent (context engineering)
    st.markdown("### Context engineering (what the AI receives)")
    ctx_preview = {
        "group_type": locals().get("group_type", "Trip"),
        "description": locals().get("description", ""),
        "total_amount_inr": locals().get("total_amount", 0),
        "participant_count": locals().get("participant_count", 0),
        "who_paid_initially": locals().get("who_paid", ""),
        "individual_shares": locals().get("individual_shares", ""),
        "external_payment_made": locals().get("external_payment", ""),
        "current_payment_status": locals().get("payment_status", ""),
        "extra_context": locals().get("extra_context", ""),
        "settlement_rules": [
            "Expense is fully settled only when every participant's share is paid or recorded as paid.",
            "External payments count only when confirmed and recorded by the user.",
            "If shares don't add up or payment is unconfirmed, treat as needs review.",
            "Target: settle/confirm within 7 days of being added."
        ],
    }
    st.json(ctx_preview)

# =============================
# Page 3: AI Expense Analysis
# =============================
with tab3:
    st.subheader("AI Expense Analysis")
    out = st.session_state.get("ss_last_analysis")
    inp = st.session_state.get("ss_last_input")
    if not out:
        st.info("Run an analysis from **Add Expense Information** first. Showing illustrative example below.")
        out = demo_output({"total_amount": 5000, "external_payment": "Yes", "payment_status": "Partially settled", "description": "Dinner at restaurant"})
        inp = {"description": "Dinner at restaurant (illustrative)"}

    st.markdown(f"**Expense:** {inp.get('description','') if inp else ''}")
    # Result table as requested
    analysis_rows = [
        {"Analysis": "Expense accuracy", "Result": out.get("expense_accuracy", "-")},
        {"Analysis": "Payment status", "Result": out.get("payment_status", "-")},
        {"Analysis": "Missing information", "Result": "; ".join(out.get("missing_information", [])) or "None"},
        {"Analysis": "Outstanding amount", "Result": money(out.get("outstanding_amount", 0))},
        {"Analysis": "Settlement readiness", "Result": out.get("settlement_readiness", "-")},
    ]
    st.table(pd.DataFrame(analysis_rows))

    c1, c2 = st.columns(2)
    with c1:
        st.markdown("### Discrepancies")
        discs = out.get("discrepancies", [])
        if discs:
            for d in discs:
                st.warning(d)
        else:
            st.success("No discrepancies flagged.")
    with c2:
        st.markdown("### Missing information / clarifying questions")
        missing = out.get("missing_information", [])
        questions = out.get("clarifying_questions", [])
        if missing:
            for m in missing:
                st.write(f"- {m}")
        if questions:
            st.markdown("**Clarifying questions (asked because input is ambiguous):**")
            for q in questions:
                st.write(f"- {q}")
        if not missing and not questions:
            st.success("No missing information.")

    st.markdown("### Plain-language summary")
    st.write(out.get("summary", ""))

    st.markdown("### Structured JSON output (predictable)")
    st.json(out)

# =============================
# Page 4: Settlement Summary
# =============================
with tab4:
    st.subheader("Settlement Summary")
    out = st.session_state.get("ss_last_analysis")
    inp = st.session_state.get("ss_last_input")
    if not out:
        st.info("Run an analysis from **Add Expense Information** first. Showing illustrative example below.")
        out = demo_output({"total_amount": 5000, "external_payment": "Yes", "payment_status": "Partially settled", "description": "Dinner at restaurant"})

    s1, s2, s3 = st.columns(3)
    s1.metric("Total expenses", money(out.get("total_expense", 0)))
    s2.metric("Amount already settled", money(out.get("settled_amount", 0)))
    s3.metric("Outstanding amount", money(out.get("outstanding_amount", 0)))

    c1, c2 = st.columns(2)
    with c1:
        st.markdown("### Potential discrepancies")
        discs = out.get("discrepancies", [])
        if discs:
            for d in discs:
                st.write(f"- {d}")
        else:
            st.write("- None flagged")

        st.markdown("### Missing information")
        missing = out.get("missing_information", [])
        if missing:
            for m in missing:
                st.write(f"- {m}")
        else:
            st.write("- None")
    with c2:
        st.markdown("### Actions the user can review")
        recs = out.get("recommendations", [])
        if recs:
            for r in recs:
                st.write(f"- {r}")
        else:
            st.write("- No actions suggested.")

        st.markdown("### Settlement readiness")
        readiness = out.get("settlement_readiness", "needs_review")
        if readiness == "ready":
            st.success("Ready - all shares appear paid/recorded based on provided info.")
        elif readiness == "not_ready":
            st.error("Not ready - outstanding amount or unresolved items remain.")
        else:
            st.warning("Needs review - confirm missing/ambiguous information before treating as settled.")

    st.caption(out.get("safety_note", ""))
    st.caption(f"Confidence: {out.get('confidence_0_1', 0)}")

    st.download_button(
        "Download structured JSON output",
        data=json.dumps(out, ensure_ascii=False, indent=2),
        file_name="settlesmart_ai_output.json",
        mime="application/json",
    )

    raw = st.session_state.get("ss_last_raw")
    if raw:
        with st.expander("Raw model response (evidence)"):
            st.code(raw, language="json")
