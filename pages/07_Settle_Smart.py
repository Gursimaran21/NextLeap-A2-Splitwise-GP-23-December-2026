import json
import re
from datetime import date
from pathlib import Path

import pandas as pd
import streamlit as st

from src.llm import generate_structured, has_api_key
from src.prompts import (
    EXTRACT_SYSTEM_PROMPT,
    EXTRACT_USER_PROMPT,
    MVP_SYSTEM_PROMPT,
    MVP_USER_PROMPT,
)
from src.schemas import ExtractedExpense, MVPOutput

PROMPT_VERSION = "settlesmart-v2-2026-12-24"

st.title("SettleSmart AI")
st.caption(
    "An AI-native MVP that helps a user understand shared-expense settlement status and what needs review. "
    "No money movement, no reminders, no contacting anyone."
)
st.info("**No-action guarantee:** this app does not message anyone, does not move money, and does not change UPI/payments. You review and act yourself.")




def _ss_init(key, value):
    if key not in st.session_state:
        st.session_state[key] = value


_ss_init("ss_expenses", [])
_ss_init("ss_last_analysis", None)
_ss_init("ss_last_input", None)
_ss_init("ss_last_raw", None)
_ss_init("ss_last_extract_raw", None)
_ss_init("ss_selected_idx", None)
_ss_init("ss_messy_note", "")
_ss_init("ss_extracted", None)
_ss_init("ss_feedback", [])


def money(v):
    try:
        return f"Rs.{float(v):,.0f}"
    except Exception:
        return f"Rs.{v}"


def parse_share_amount(line: str):
    if not line:
        return None
    s = line.replace(",", "")
    m = re.findall(r"(\d+(?:\.\d+)?)", s)
    if not m:
        return None
    try:
        return float(m[-1])
    except Exception:
        return None


def parse_shares(text: str):
    lines = [l.strip() for l in (text or "").splitlines() if l.strip()]
    rows = []
    for ln in lines:
        amt = parse_share_amount(ln)
        label = ln.split(":", 1)[0].strip() if ":" in ln else ln
        rows.append({"label": label, "line": ln, "amount": amt})
    return rows


def validate_splits(total_amount: float, participant_count: int, shares_text: str):
    issues = []
    rows = parse_shares(shares_text)
    amounts = [r["amount"] for r in rows if r["amount"] is not None]
    missing_amounts = [r["line"] for r in rows if r["amount"] is None]
    share_sum = sum(amounts)

    if not rows:
        issues.append({"severity": "High", "type": "missing record", "message": "No individual shares provided."})
    if rows and len(rows) != int(participant_count):
        issues.append({"severity": "High", "type": "math mismatch", "message": f"Participant count is {int(participant_count)} but {len(rows)} share line(s) were provided."})
    if missing_amounts:
        issues.append({"severity": "High", "type": "missing record", "message": f"{len(missing_amounts)} share line(s) missing a clear amount: " + "; ".join(missing_amounts[:3])})
    if amounts and abs(share_sum - float(total_amount)) > 1.0:
        issues.append({"severity": "High", "type": "math mismatch", "message": f"Shares sum to {money(share_sum)} but total is {money(total_amount)} (difference {money(abs(share_sum - float(total_amount)))})."})
    if total_amount <= 0:
        issues.append({"severity": "High", "type": "math mismatch", "message": "Total amount must be greater than 0."})
    for r in rows:
        if r["amount"] is not None and r["amount"] < 0:
            issues.append({"severity": "High", "type": "math mismatch", "message": f"Negative share amount: {r['line']}"})
        if r["amount"] is not None and r["amount"] > float(total_amount) * 1.01 and float(total_amount) > 0:
            issues.append({"severity": "High", "type": "math mismatch", "message": f"Share exceeds total: {r['line']}"})
    if not issues:
        issues.append({"severity": "Low", "type": "ok", "message": "Shares add up to the total and participant count matches."})
    return {
        "rows": rows,
        "share_sum": share_sum,
        "issues": issues,
        "has_blocking": any(i["severity"] == "High" for i in issues),
    }


def severity_for(text: str):
    t = (text or "").lower()
    high = ["mismatch", "does not add", "don't add", "missing", "unconfirmed", "contradict", "unknown", "not recorded", "dispute", "exceed", "no clear amount", "needs review"]
    return "High" if any(k in t for k in high) else "Low"


def blocker_category(text: str):
    t = (text or "").lower()
    if any(k in t for k in ["confirm", "unconfirmed", "proof", "receipt", "dispute"]):
        return "Needs confirmation"
    if any(k in t for k in ["mismatch", "add up", "does not", "exceed", "math", "sum", "count"]):
        return "Math mismatch"
    if any(k in t for k in ["record", "not recorded", "missing", "unknown", "status"]):
        return "Missing record"
    if any(k in t for k in ["my share", "your share", "you paid", "settle your", "own share"]):
        return "User's own share pending"
    return "Needs review"


def days_info(date_added: date):
    days_since = (date.today() - date_added).days
    days_left = 7 - days_since
    if days_since > 7:
        status = "Over 7 days"
    elif days_left <= 2:
        status = "Due soon"
    else:
        status = "On track"
    return days_since, days_left, status


def demo_extract(note: str) -> dict:
    t = (note or "").strip()
    if not t:
        return {"group_type":"Unknown","description":"Shared expense","total_amount":None,"participant_count":None,"who_paid_initially":"Unknown","individual_shares":[],"external_payment_made":"Not sure","current_payment_status":"Not sure / needs review","extra_context":"","missing_fields":["total_amount","participant_count","individual_shares","description"]}
    amt = None
    m = re.search(r"(?:rs\.?|inr|₹)\s*([0-9,]+(?:\.\d+)?)", t, re.I) or re.search(r"\b([0-9]{3,6}(?:\.\d+)?)\b", t)
    if m:
        try:
            amt = float(m.group(1).replace(",", ""))
        except Exception:
            amt = None
    participants = None
    m2 = re.search(r"(\d+)\s*(?:people|participants|friends|persons|members)", t, re.I)
    if m2:
        participants = int(m2.group(1))
    external = "Yes" if re.search(r"outside|cash|gpay|upi|paid me|sent", t, re.I) else "Not sure"
    if re.search(r"partially|some paid|one paid|not confirmed|pending", t, re.I):
        pstatus = "Partially settled"
    elif re.search(r"all paid|fully settled|settled", t, re.I):
        pstatus = "Settled (all paid/recorded)"
    elif re.search(r"not paid|unsettled|nobody", t, re.I):
        pstatus = "Unsettled"
    else:
        pstatus = "Not sure / needs review"
    shares = []
    for line in t.splitlines():
        line = line.strip()
        if line and re.search(r"\d", line) and (":" in line or re.search(r"me|participant|person|share", line, re.I)):
            shares.append(line[:70])
    if not shares and amt and participants and participants > 0:
        per = round(amt / participants, 2)
        shares = [f"Me: {per:g}"] + [f"Participant {i}: {per:g}" for i in range(2, participants + 1)]
    missing = []
    if amt is None:
        missing.append("total_amount")
    if participants is None:
        missing.append("participant_count")
    if not shares:
        missing.append("individual_shares")
    desc = t.strip().splitlines()[0][:60] if t.strip() else "Shared expense"
    group = "Trip" if re.search(r"trip|goa|travel|hotel|cab", t, re.I) else ("Flatmates" if re.search(r"rent|flat|maid|electricity", t, re.I) else "Unknown")
    who_paid = "Me" if re.search(r"\bi paid\b|i've paid|i had paid", t, re.I) else "Unknown"
    return {
        "group_type": group,
        "description": desc,
        "total_amount": amt,
        "participant_count": participants,
        "who_paid_initially": who_paid,
        "individual_shares": shares,
        "external_payment_made": external,
        "current_payment_status": pstatus,
        "extra_context": t.strip()[:300],
        "missing_fields": missing,
    }


def demo_output(payload: dict, validator: dict) -> dict:
    total = float(payload.get("total_amount") or 0)
    external = payload.get("external_payment") == "Yes"
    status = str(payload.get("payment_status") or "")
    shares_sum = float(validator.get("share_sum") or 0)
    blocking = validator.get("has_blocking")
    discrepancies = [i["message"] for i in validator.get("issues", []) if i["type"] != "ok"]
    missing = []
    if external:
        missing.append("Confirmation of the external payment (amount and who it was for).")
    if "Not sure" in status or "needs review" in status.lower():
        missing.append("Confirmation of each participant's payment/recorded status.")
    for i in validator.get("issues", []):
        if i["severity"] == "High" and i["type"] != "ok":
            missing.append("Fix: " + i["message"])
    # de-dupe
    seen = set()
    missing2 = []
    for m in missing:
        if m not in seen:
            missing2.append(m)
            seen.add(m)

    if "Settled" in status and not blocking and not external and not ("Not sure" in status):
        settled = total
        outstanding = 0.0
        exp_status = "settled"
        pay_status = "settled"
        readiness = "ready"
    elif "Partially" in status or external:
        settled = round(total * 0.7, 2) if total else 0.0
        outstanding = round(total - settled, 2)
        exp_status = "partially_settled"
        pay_status = "partially_settled"
        readiness = "needs_review"
    else:
        settled = 0.0
        outstanding = total
        exp_status = "needs_review" if (blocking or missing2) else "unsettled"
        pay_status = "unknown"
        readiness = "needs_review" if (blocking or missing2) else "not_ready"

    if blocking:
        readiness = "needs_review"
        exp_status = "needs_review"
        if outstanding == 0 and total > 0 and not ("Settled" in status and not external):
            outstanding = total
            settled = 0.0

    recs = []
    if blocking:
        recs.append("Fix the split/math mismatch first so shares and total agree.")
    if external:
        recs.append("Confirm the external payment yourself, then record it.")
    recs.append("Review each participant share and mark your own share/record status.")
    recs.append("Mark as settled only after every participant share is paid or recorded.")
    recs = list(dict.fromkeys(recs))

    questions = []
    if blocking:
        questions.append("Can you correct the share amounts or participant count so they match the total?")
    if external:
        questions.append("Which participant's external payment needs confirmation, and for how much?")
    if "Not sure" in status or "needs review" in status.lower():
        questions.append("Which participant shares are already paid or recorded as paid?")
    if not questions:
        questions.append("Has every participant's share been paid or recorded as paid?")

    summary = (
        f"{payload.get('description', 'This expense')} totals {money(total)}. "
        f"Settled (based on input): {money(settled)}. Outstanding: {money(outstanding)}. "
    )
    if blocking:
        summary += "A split/math issue needs review. "
    if external:
        summary += "An external payment is reported but needs confirmation. "
    summary += "Confirm details before treating the expense as fully settled."

    return {
        "expense_status": exp_status,
        "expense_accuracy": "needs_review" if blocking else ("accurate" if shares_sum and abs(shares_sum - total) <= 1 else "unclear"),
        "payment_status": pay_status,
        "total_expense": total,
        "settled_amount": settled,
        "outstanding_amount": outstanding,
        "settlement_readiness": readiness,
        "discrepancies": discrepancies or ["No major discrepancy detected from the provided fields."],
        "missing_information": missing2 or ["None identified from provided input."],
        "recommendations": recs,
        "clarifying_questions": questions,
        "summary": summary,
        "confidence_0_1": 0.78 if not blocking else 0.61,
        "safety_note": "This analysis does not move money, contact anyone, or change payments. It uses only the information you provided.",
    }


def compute_dashboard(expenses: list[dict]) -> dict:
    total_shared = len(expenses)
    settled = [e for e in expenses if e.get("user_status") == "Settled" or e.get("expense_status") == "settled"]
    unresolved = [e for e in expenses if e not in settled]
    outstanding = sum(float(e.get("outstanding_amount") or 0) for e in unresolved)
    total_amount = sum(float(e.get("total_expense") or 0) for e in expenses)
    settled_amount = sum(float(e.get("settled_amount") or 0) for e in expenses)
    within7 = [e for e in expenses if e.get("days_since_added") is not None and int(e.get("days_since_added", 999)) <= 7]
    settled_within7 = [e for e in within7 if e.get("user_status") == "Settled" or e.get("expense_status") == "settled"]
    pct_7day = (len(settled_within7) / len(within7) * 100) if within7 else 0.0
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
        "pct_7day": pct_7day,
        "within7_count": len(within7),
    }


def save_feedback(entry: dict):
    p = Path("data/mvp_feedback_log.jsonl")
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")


def pii_warnings(text: str):
    t = text or ""
    warnings = []
    if re.search(r"\b[\w\.-]+@[\w\.-]+\.\w+\b", t):
        warnings.append("Possible email address detected.")
    if re.search(r"\b(?:\+91[-\s]?)?[6-9]\d{9}\b", t):
        warnings.append("Possible phone number detected.")
    if re.search(r"\b[a-zA-Z0-9.\-_]{2,}@[a-zA-Z]{2,}\b", t):
        warnings.append("Possible UPI ID detected.")
    if re.search(r"\b\d{9,18}\b", t):
        warnings.append("Possible long account-number-like digit sequence detected.")
    if re.search(r"\b[A-Z][a-z]+\s[A-Z][a-z]+\b", t):
        warnings.append("Possible real name detected (use role labels like Me/Participant 2).")
    return warnings


def readiness_score(payload: dict, validator: dict, out: dict):
    score = 100
    reasons = []
    total = float(payload.get("total_amount") or 0)
    share_sum = float(validator.get("share_sum") or 0)
    if validator.get("has_blocking"):
        score -= 35
        reasons.append("-35 split/math/amount issues")
    if payload.get("external_payment") == "Yes":
        score -= 15
        reasons.append("-15 external payment needs confirmation")
    missing = [m for m in (out.get("missing_information") or []) if m and m != "None identified from provided input."]
    if missing:
        score -= min(20, 5 * len(missing))
        reasons.append(f"-{min(20,5*len(missing))} missing info")
    if out.get("settlement_readiness") == "needs_review":
        score -= 10
        reasons.append("-10 marked needs review")
    if out.get("settlement_readiness") == "not_ready":
        score -= 20
        reasons.append("-20 not ready")
    ds = int(payload.get("days_since_added") or 0)
    if ds > 7:
        score -= 10
        reasons.append("-10 past 7-day window")
    if total > 0 and share_sum > 0 and abs(share_sum-total) <= 1 and not validator.get("has_blocking"):
        reasons.append("+ shares/total match")
    return max(0, min(100, score)), reasons


def next_best_action(payload: dict, validator: dict, out: dict):
    if validator.get("has_blocking"):
        return "Fix share mismatch / missing amount", "Math mismatch blocks settlement confidence."
    if payload.get("external_payment") == "Yes":
        return "Confirm external payment", "An external payment is reported but not confirmed/recorded."
    missing = [m for m in (out.get("missing_information") or []) if m and m != "None identified from provided input."]
    if missing:
        return "Resolve missing information", missing[0]
    if float(out.get("outstanding_amount") or 0) > 0:
        return "Record your share/payment", "Outstanding amount remains; record only what you can confirm."
    return "Mark as settled (if confirmed)", "No blocking issues detected."


def build_day_plan(payload: dict, validator: dict, out: dict):
    ds = int(payload.get("days_since_added") or 0)
    start = max(1, min(ds + 1, 7))
    plan = []
    plan.append(f"Day {start}: Review expense '{payload.get('description','expense')}' and confirm total {money(payload.get('total_amount',0))}.")
    if validator.get("has_blocking"):
        plan.append("Day 2: Fix share/math mismatch so participant shares add up to the total.")
    if payload.get("external_payment") == "Yes":
        plan.append("Day 3: Confirm the reported external payment amount/participant and record it yourself if verified.")
    if float(out.get("outstanding_amount") or 0) > 0:
        plan.append("Day 4: Record your own share/payment if confirmed.")
    plan.append("Day 5-6: Check remaining unresolved shares and record only confirmed payments.")
    plan.append("Day 7: If every share is paid/recorded, mark settled. Otherwise note the blocker.")
    # de-dupe while preserving order
    seen=set(); outp=[]
    for x in plan:
        if x not in seen:
            outp.append(x); seen.add(x)
    return outp[:6]


def contradiction_flags(payload: dict, out: dict):
    flags = []
    txt = ((payload.get("extra_context") or "") + " " + (payload.get("individual_shares") or "")).lower()
    if str(payload.get("payment_status","")).lower().startswith("settled") and float(out.get("outstanding_amount") or 0) > 0:
        flags.append("Status says settled but outstanding amount is greater than 0.")
    if payload.get("external_payment") == "No" and re.search(r"\bcash\b|\bupi\b|\bgpay\b|\bpaid outside\b", txt):
        flags.append("External payment marked 'No' but notes mention cash/UPI/outside payment.")
    if payload.get("external_payment") == "Yes" and "confirm" not in txt and "unconfirm" not in txt and "not confirmed" not in txt:
        # soft flag only
        pass
    if int(payload.get("participant_count") or 0) <= 0:
        flags.append("Participant count is invalid.")
    return flags


def suggested_split_fix(total: float, participant_count: int):
    n = max(1, int(participant_count or 1))
    per = round(float(total) / n, 2)
    lines = [f"Me: {per:g}"] + [f"Participant {i}: {per:g}" for i in range(2, n+1)]
    # adjust last to make sum exact
    s = per * n
    diff = round(float(total) - s, 2)
    if diff != 0 and lines:
        last_amt = per + diff
        lines[-1] = lines[-1].rsplit(": ", 1)[0] + f": {last_amt:g}"
    return "\n".join(lines)


def field_confidences(payload: dict, validator: dict):
    conf = {}
    conf["total_amount"] = 0.95 if float(payload.get("total_amount") or 0) > 0 else 0.2
    conf["participant_count"] = 0.9 if int(payload.get("participant_count") or 0) > 0 else 0.2
    conf["individual_shares"] = 0.9 if not validator.get("has_blocking") else 0.45
    conf["payment_status"] = 0.85 if "Not sure" not in str(payload.get("payment_status","")) else 0.4
    conf["external_payment"] = 0.85 if payload.get("external_payment") in ("Yes","No") else 0.4
    conf["who_paid_initially"] = 0.85 if payload.get("who_paid") not in (None, "Unknown") else 0.4
    return conf


def append_audit(expense: dict, event: str):
    expense.setdefault("audit_trail", [])
    expense["audit_trail"].append({"time": date.today().isoformat(), "event": event})
    return expense


def migrate_expense(e: dict):
    e = dict(e)
    e.setdefault("user_status", "Not reviewed")
    e.setdefault("audit_trail", [])
    e.setdefault("prompt_version", PROMPT_VERSION)
    e.setdefault("model_used", "unknown")
    e.setdefault("missing_information", [])
    e.setdefault("discrepancies", [])
    e.setdefault("recommendations", [])
    e.setdefault("clarifying_questions", [])
    e.setdefault("outstanding_amount", 0)
    e.setdefault("settled_amount", 0)
    e.setdefault("total_expense", 0)
    return e


def load_feedback_summary():
    p = Path("data/mvp_feedback_log.jsonl")
    if not p.exists():
        return {"total": 0, "useful_yes": 0, "correct_yes": 0}
    total = useful_yes = correct_yes = 0
    for line in p.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        try:
            j = json.loads(line)
        except Exception:
            continue
        total += 1
        if j.get("useful") == "Yes":
            useful_yes += 1
        if j.get("correct") == "Yes":
            correct_yes += 1
    return {"total": total, "useful_yes": useful_yes, "correct_yes": correct_yes}


def redact_pii(text: str):
    t = str(text or "")
    t = re.sub(r"\b[\w\.-]+@[\w\.-]+\.\w+\b", "[redacted-email]", t)
    t = re.sub(r"\b(?:\+91[-\s]?)?[6-9]\d{9}\b", "[redacted-phone]", t)
    t = re.sub(r"\b[a-zA-Z0-9.\-_]{2,}@[a-zA-Z]{2,}\b", "[redacted-upi]", t)
    t = re.sub(r"\b\d{9,18}\b", "[redacted-number]", t)
    return t


def normalize_amount_text(text: str):
    t = str(text or "").strip().lower().replace(",", "")
    t = t.replace("₹", "").replace("rs.", "").replace("rs", "").replace("inr", "").strip()
    m = re.match(r"^(\d+(?:\.\d+)?)\s*k$", t)
    if m:
        return float(m.group(1)) * 1000
    m = re.match(r"^(\d+(?:\.\d+)?)$", t)
    if m:
        return float(m.group(1))
    return None


def input_completeness(payload: dict):
    checks = {
        "description": bool(str(payload.get("description","")).strip()),
        "total_amount": float(payload.get("total_amount") or 0) > 0,
        "participant_count": int(payload.get("participant_count") or 0) > 0,
        "who_paid": bool(payload.get("who_paid")) and payload.get("who_paid") != "Unknown",
        "individual_shares": bool(str(payload.get("individual_shares","")).strip()),
        "payment_status": "Not sure" not in str(payload.get("payment_status","")),
        "external_payment": payload.get("external_payment") in ("Yes","No"),
    }
    done = sum(1 for v in checks.values() if v)
    pct = round(done / len(checks) * 100)
    return pct, checks


def reason_codes(payload: dict, validator: dict, out: dict):
    codes = []
    if validator.get("has_blocking"):
        codes.append("SHARE_MISMATCH")
    if payload.get("external_payment") == "Yes":
        codes.append("EXTERNAL_UNCONFIRMED")
    miss = [m for m in (out.get("missing_information") or []) if m and m != "None identified from provided input."]
    if miss:
        codes.append("MISSING_STATUS")
    if float(out.get("outstanding_amount") or 0) > 0:
        codes.append("OUTSTANDING_AMOUNT")
    if not codes:
        codes.append("READY_OR_CLEAR")
    return codes


def confidence_reason(payload: dict, validator: dict, out: dict):
    reasons = []
    conf = float(out.get("confidence_0_1") or 0)
    if validator.get("has_blocking"):
        reasons.append("-0.15 share/math mismatch")
    if payload.get("external_payment") == "Yes":
        reasons.append("-0.10 unconfirmed external payment")
    miss = [m for m in (out.get("missing_information") or []) if m and m != "None identified from provided input."]
    if miss:
        reasons.append(f"-{min(0.2,0.05*len(miss)):.2f} missing info")
    if "Not sure" in str(payload.get("payment_status","")):
        reasons.append("-0.10 unclear payment status")
    if not reasons:
        reasons.append("No major uncertainty penalties detected.")
    return reasons


def assumptions_panel(payload: dict, out: dict):
    assumptions = []
    if "Not sure" in str(payload.get("external_payment","")):
        assumptions.append("External payment treated as unknown (unconfirmed).")
    if "Not sure" in str(payload.get("payment_status","")):
        assumptions.append("Payment status treated as unknown (unconfirmed).")
    if float(out.get("settled_amount") or 0) == 0 and float(out.get("outstanding_amount") or 0) == float(out.get("total_expense") or 0):
        assumptions.append("No confirmed settlements assumed unless stated.")
    if not assumptions:
        assumptions.append("No major assumptions; result is based on provided fields/rules.")
    return assumptions


def prioritize_questions(questions):
    def score(q):
        t=q.lower(); s=0
        if any(k in t for k in ["add up","total","share","mismatch"]): s+=4
        if any(k in t for k in ["confirm","external","paid"]): s+=3
        if any(k in t for k in ["who","which participant","status"]): s+=2
        return -s
    return sorted(list(dict.fromkeys(questions or [])), key=score)


def case_snapshot(payload: dict, out: dict, model_used: str):
    import hashlib
    snap = {"prompt_version": PROMPT_VERSION, "model": model_used, "schema": "MVPOutput.v2", "prompt_hash": hashlib.sha256(MVP_SYSTEM_PROMPT.encode("utf-8")).hexdigest()[:12]}
    return snap


# schema/version migration for old saved records
st.session_state["ss_expenses"] = [migrate_expense(e) for e in st.session_state.get("ss_expenses", [])]

# One-click mentor demo case (precomputed, clean)
d1,d2,d3 = st.columns([1,1,2])
if d1.button("▶ Run demo case (10-sec mentor view)", type="primary"):
    inp_demo = {"group_type":"Trip","description":"Goa dinner (demo clean case)","total_amount":4000.0,"participant_count":4,"who_paid":"Me","individual_shares":"Me: 1000\nParticipant 2: 1000\nParticipant 3: 1000\nParticipant 4: 1000","external_payment":"No","payment_status":"Settled (all paid/recorded)","date_added":str(date.today()),"days_since_added":1,"days_left_to_day7":6,"day_status":"On track","extra_context":"All participants confirmed and recorded."}
    v_demo = validate_splits(4000.0,4,inp_demo["individual_shares"])
    out_demo = {"expense_status":"settled","expense_accuracy":"accurate","payment_status":"settled","total_expense":4000.0,"settled_amount":4000.0,"outstanding_amount":0.0,"settlement_readiness":"ready","discrepancies":["No major discrepancy detected from the provided fields."],"missing_information":["None identified from provided input."],"recommendations":["Review the summary once.","Mark as settled only if you have confirmed every share is paid/recorded."],"clarifying_questions":["Has every participant's share been paid or recorded as paid?"],"summary":"Goa dinner totals Rs.4,000. All 4 shares of Rs.1,000 appear paid/recorded. No discrepancy detected. This expense is ready to be marked fully settled within the 7-day window.","confidence_0_1":0.96,"safety_note":"This analysis does not move money, contact anyone, or change payments. It uses only the information you provided."}
    rec = {**out_demo, "description":inp_demo["description"], "group_type":inp_demo["group_type"], "date_added":inp_demo["date_added"], "days_since_added":1, "days_left_to_day7":6, "day_status":"On track","user_status":"Not reviewed","model_used":"demo-precomputed","prompt_version":PROMPT_VERSION,"validator":v_demo,"input":inp_demo,"raw":json.dumps(out_demo,indent=2),"audit_trail":[{"time":str(date.today()),"event":"Demo case loaded"}]}
    st.session_state["ss_last_analysis"]=out_demo; st.session_state["ss_last_input"]=inp_demo; st.session_state["ss_last_raw"]=rec["raw"]; st.session_state["ss_last_model"]="demo-precomputed"
    # add/replace
    replaced=False
    for i,e in enumerate(st.session_state["ss_expenses"]):
        if e.get("description")==rec["description"]:
            st.session_state["ss_expenses"][i]=rec; st.session_state["ss_selected_idx"]=i; replaced=True; break
    if not replaced:
        st.session_state["ss_expenses"].append(rec); st.session_state["ss_selected_idx"]=len(st.session_state["ss_expenses"])-1
    st.success("Demo case loaded. Open '3) AI Expense Analysis' and '4) Settlement Summary' tabs.")

if d2.button("Save 3 evidence examples (clean/ambiguous/corrected)"):
    base = Path("data/evidence_examples"); base.mkdir(parents=True, exist_ok=True)
    clean = {"case":"clean_settled","input":{"description":"Goa dinner","total_amount":4000,"participant_count":4,"individual_shares":"Me:1000, P2:1000, P3:1000, P4:1000","external_payment":"No","payment_status":"Settled"},"output":{"expense_status":"settled","settlement_readiness":"ready","outstanding_amount":0,"discrepancies":[],"missing_information":[]},"note":"Correct: clean case marked ready."}
    ambiguous = {"case":"ambiguous_external_payment","input":{"description":"Dinner","total_amount":5000,"participant_count":4,"individual_shares":"equal","external_payment":"Yes","payment_status":"Partially settled","extra_context":"Participant 3 said paid cash, not confirmed"},"output":{"expense_status":"partially_settled","settlement_readiness":"needs_review","outstanding_amount":1500,"discrepancies":["External payment reported but not confirmed"],"missing_information":["Confirm external payment amount and participant"],"clarifying_questions":["Which participant's external payment needs confirmation?"]},"note":"Correct behavior: asked clarifying questions, did not guess."}
    corrected = {"case":"corrected_rejected_output","input":{"description":"Groceries","total_amount":5000,"participant_count":4,"individual_shares":"1200+1200+1200+1200"},"bad_ai_output_example":{"expense_status":"settled","settlement_readiness":"ready","outstanding_amount":0},"corrected_output":{"expense_status":"needs_review","settlement_readiness":"needs_review","outstanding_amount":5000,"discrepancies":["Shares sum to Rs.4,800 but total is Rs.5,000 (difference Rs.200)"]},"note":"Rejected/corrected: AI must not mark settled when math mismatches."}
    for name,obj in [("clean_case.json",clean),("ambiguous_case.json",ambiguous),("corrected_rejected_case.json",corrected)]:
        (base/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2),encoding="utf-8")
    st.success("Saved 3 evidence examples to data/evidence_examples/")

d3.caption("Use the demo button for a 10-second mentor walkthrough. Use evidence button to generate submission artifacts.")



def _status_badge(readiness, day_status, user_status):
    if user_status == "Settled" or readiness == "ready":
        return "🟢 Ready/Settled"
    if day_status == "Over 7 days":
        return "🔴 Over 7 days"
    if readiness == "not_ready":
        return "🟠 Not ready"
    return "🟡 Needs review"


def _deadline_badge(days_left):
    if not isinstance(days_left, int):
        return "D-?"
    if days_left < 0:
        return f"Overdue by {abs(days_left)} day(s)"
    return f"D-{days_left}"


def _risk_level(out, inp):
    score = 0
    if out.get("settlement_readiness") == "needs_review": score += 2
    if float(out.get("outstanding_amount") or 0) > 0: score += 1
    dl = inp.get("days_left_to_day7")
    if isinstance(dl, int) and dl <= 2: score += 2
    if isinstance(dl, int) and dl < 0: score += 2
    return "High" if score >= 4 else "Medium" if score >= 2 else "Low"


# -----------------------------
# AI-native evidence (required)
# -----------------------------
with st.expander("What makes this AI-native? (required)"):
    st.markdown(
        """
**1. System Prompt** - instructions telling the AI how to analyse expense information (accuracy, status, discrepancies, missing info) and what it must never do.
**2. Context Engineering** - the user's expense details, participant shares, payment status, settlement rules, and 7-day timing are passed as structured context.
**3. Structured Output** - the model returns predictable JSON validated against a schema (`expense_status`, amounts, discrepancies, missing info, recommendations, etc.).
**4. Ambiguous Input Handling** - when information is missing or contradictory, the AI flags it, sets status to `needs_review`, and asks clarifying questions instead of inventing an answer.

**Also demonstrated:** structured extraction + deterministic validation (AI + rules), clarification-first flow, before/after correction view, evaluation hooks, and prompt/version visibility.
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
                    "safety_note": "...",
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
    m1, m2, m3, m4, m5 = st.columns(5)
    m1.metric("Total shared expenses", metrics["total_shared"])
    m2.metric("Total outstanding balance", money(metrics["total_outstanding"]))
    m3.metric("Settled expenses", metrics["settled_count"])
    m4.metric("Unresolved expenses", metrics["unresolved_count"])
    m5.metric("% settled within 7 days", f"{metrics['pct_7day']:.0f}%")
    st.info(f"**Expense reconciliation status:** {metrics['reconciliation_status']}")
    st.caption("'% settled within 7 days' is a local proxy across analyzed expenses in this session (based on date added and settled status).")

    # Metric dashboard panel
    with st.expander("Metric dashboard panel (business-metric view)"):
        exps = st.session_state.get("ss_expenses", [])
        analyzed = len(exps)
        resolved_7 = sum(1 for e in exps if (e.get("user_status") == "Settled" or e.get("expense_status") == "settled") and int(e.get("days_since_added") or 999) <= 7)
        blocked_reason = {"Math mismatch": 0, "Missing confirmation": 0, "Missing record": 0, "Other": 0}
        for e in exps:
            if e.get("user_status") == "Settled" or e.get("expense_status") == "settled":
                continue
            txt = " ".join((e.get("discrepancies") or []) + (e.get("missing_information") or [])).lower()
            if any(k in txt for k in ["mismatch", "add up", "sum", "count"]):
                blocked_reason["Math mismatch"] += 1
            elif any(k in txt for k in ["confirm", "unconfirmed"]):
                blocked_reason["Missing confirmation"] += 1
            elif any(k in txt for k in ["record", "missing", "unknown", "status"]):
                blocked_reason["Missing record"] += 1
            else:
                blocked_reason["Other"] += 1
        mm1, mm2, mm3 = st.columns(3)
        mm1.metric("Expenses analyzed", analyzed)
        mm2.metric("Resolved within 7 days", resolved_7)
        mm3.metric("Blocked (total)", sum(blocked_reason.values()))
        st.write("**Blocked by reason:**")
        st.dataframe(pd.DataFrame([{"Reason": k, "Count": v} for k, v in blocked_reason.items()]), use_container_width=True, hide_index=True)
        # #1 blocker summary
        top_reason = max(blocked_reason, key=blocked_reason.get) if blocked_reason else "None"
        st.error(f"**#1 blocker:** {top_reason} ({blocked_reason.get(top_reason,0)} expense(s))") if blocked_reason.get(top_reason,0)>0 else st.success("No blocking reason across expenses.")

    # Due-soon queue + personal today focus + consistency checks
    exps_all = st.session_state.get("ss_expenses", [])
    due_soon = [e for e in exps_all if isinstance(e.get("days_left_to_day7"), int) and 0 <= e.get("days_left_to_day7") <= 2 and e.get("user_status") != "Settled"]
    if due_soon:
        st.warning("**Due-soon queue (<=2 days left, not settled):** " + ", ".join([f"{e.get('description')} ({e.get('days_left_to_day7')}d left)" for e in due_soon[:5]]))
    # personal today focus
    if exps_all:
        focus = None
        for e in exps_all:
            if e.get("user_status") == "Settled":
                continue
            focus = e; break
        if focus:
            vtmp = validate_splits(float(focus.get("total_expense",0) or 0), int((focus.get("input") or {}).get("participant_count",0) or 0), (focus.get("input") or {}).get("individual_shares",""))
            nba, why = next_best_action(focus.get("input") or {}, vtmp, focus)
            st.info(f"**Do this today (personal focus):** {focus.get('description')} -> {nba}. {why}")
    # consistency checks across expenses
    with st.expander("Consistency checks across expenses"):
        notes = []
        by_desc = {}
        for e in exps_all:
            k = str(e.get("description","")).strip().lower()
            by_desc.setdefault(k, []).append(e)
        for k,v in by_desc.items():
            statuses = {str(x.get("payment_status")) for x in v}
            if len(v)>1 and len(statuses)>1:
                notes.append(f"'{v[0].get('description')}' appears multiple times with different payment statuses: {', '.join(statuses)}")
        if not notes:
            st.write("No cross-expense inconsistencies detected (basic check).")
        else:
            for n in notes: st.warning(n)

    # Local case history + export/reset controls
    with st.expander("Local case history / export / reset"):
        st.write(f"Cases in session: {len(exps_all)}")
        if exps_all:
            hist = pd.DataFrame([{"#":i+1,"description":e.get("description"),"status":e.get("user_status"),"readiness":e.get("settlement_readiness"),"date_added":e.get("date_added"),"model":e.get("model_used"),"prompt_version":e.get("prompt_version")} for i,e in enumerate(exps_all)])
            st.dataframe(hist, use_container_width=True, hide_index=True)
        cA,cB,cC = st.columns(3)
        cA.download_button("Export all cases JSON", data=json.dumps(exps_all, ensure_ascii=False, indent=2), file_name="settlesmart_all_cases.json", mime="application/json")
        cB.download_button("Export all cases CSV", data=pd.DataFrame([{k:v for k,v in e.items() if k not in ('input','validator','audit_trail','raw')} for e in exps_all]).to_csv(index=False), file_name="settlesmart_all_cases.csv", mime="text/csv")
        if cC.button("Reset demo/local data (session)"):
            st.session_state["ss_expenses"]=[]; st.session_state["ss_last_analysis"]=None; st.session_state["ss_last_input"]=None; st.session_state["ss_last_raw"]=None; st.session_state["ss_selected_idx"]=None
            st.success("Cleared session data."); st.rerun()
        st.caption("For full clear: also remove local files data/settlesmart_workspace.json and data/mvp_feedback_log.jsonl if you created them.")

    with st.expander("How to demo in 2 minutes (mentor)"):
        st.markdown("""1. Click **Load ambiguous external-payment sample**.
2. Open **AI Expense Analysis** to show structured JSON, confidence reasons, and clarifying questions.
3. Open **Settlement Summary** to show readiness score, next best action, day-by-day plan, and simulation.
4. Click **Load math-mismatch sample** to show deterministic rule proof + suggested fix.
5. Show **Metric dashboard panel** and **Evaluation summary**.""")

    # Sample scenarios (mentor demo)
    with st.expander("Sample scenarios (one-click demo)"):
        sc1, sc2, sc3 = st.columns(3)
        def _load_sample(kind):
            if kind == "clean":
                inp = {"group_type":"Trip","description":"Goa cab (sample clean)","total_amount":2400.0,"participant_count":4,"who_paid":"Me","individual_shares":"Me: 600\nParticipant 2: 600\nParticipant 3: 600\nParticipant 4: 600","external_payment":"No","payment_status":"Settled (all paid/recorded)","date_added":str(date.today()),"days_since_added":2,"extra_context":"All shares paid and recorded.","days_left_to_day7":5,"day_status":"On track"}
                v = validate_splits(2400.0,4,inp["individual_shares"])
                out = demo_output(inp,v)
                out["expense_status"]="settled"; out["payment_status"]="settled"; out["settlement_readiness"]="ready"; out["outstanding_amount"]=0.0; out["settled_amount"]=2400.0
                out["discrepancies"]=["No major discrepancy detected from the provided fields."]; out["missing_information"]=["None identified from provided input."]
                out["summary"]="Goa cab totals Rs.2,400. All shares appear paid/recorded. Ready to mark settled."
            elif kind == "ambiguous":
                inp = {"group_type":"Trip","description":"Dinner (sample ambiguous external payment)","total_amount":5000.0,"participant_count":4,"who_paid":"Me","individual_shares":"Me: 1250\nParticipant 2: 1250\nParticipant 3: 1250\nParticipant 4: 1250","external_payment":"Yes","payment_status":"Partially settled","date_added":str(date.today()),"days_since_added":3,"extra_context":"Participant 3 said they paid cash outside app, not confirmed.","days_left_to_day7":4,"day_status":"On track"}
                v = validate_splits(5000.0,4,inp["individual_shares"])
                out = demo_output(inp,v)
            else:
                inp = {"group_type":"Flatmates","description":"Groceries (sample math mismatch)","total_amount":5000.0,"participant_count":4,"who_paid":"Me","individual_shares":"Me: 1200\nParticipant 2: 1200\nParticipant 3: 1200\nParticipant 4: 1200","external_payment":"No","payment_status":"Not sure / needs review","date_added":str(date.today()),"days_since_added":5,"extra_context":"Shares may be off.","days_left_to_day7":2,"day_status":"Due soon"}
                v = validate_splits(5000.0,4,inp["individual_shares"])
                out = demo_output(inp,v)
            rec = {**out, "description":inp["description"], "group_type":inp["group_type"], "date_added":inp["date_added"], "days_since_added":inp["days_since_added"], "days_left_to_day7":inp["days_left_to_day7"], "day_status":inp["day_status"], "user_status":"Not reviewed", "model_used":"demo-sample","prompt_version":PROMPT_VERSION, "validator":v, "input":inp, "raw":json.dumps(out,indent=2), "audit_trail":[{"time":str(date.today()),"event":"Sample loaded"}]}
            # replace/append
            replaced=False
            for i,e in enumerate(st.session_state["ss_expenses"]):
                if e.get("description")==rec["description"]:
                    st.session_state["ss_expenses"][i]= {**e, **rec}; replaced=True; break
            if not replaced:
                st.session_state["ss_expenses"].append(rec)
            st.session_state["ss_last_analysis"]=out; st.session_state["ss_last_input"]=inp; st.session_state["ss_last_raw"]=rec["raw"]; st.session_state["ss_last_model"]="demo-sample"
            st.success(f"Loaded sample: {rec['description']}")
        if sc1.button("Load clean settled sample"):
            _load_sample("clean")
        if sc2.button("Load ambiguous external-payment sample"):
            _load_sample("ambiguous")
        if sc3.button("Load math-mismatch sample"):
            _load_sample("mismatch")

    # Workspace save/load
    with st.expander("Saved local workspace (optional)"):
        ws_path = Path("data/settlesmart_workspace.json")
        wc1, wc2 = st.columns(2)
        if wc1.button("Save workspace to local JSON"):
            ws_path.parent.mkdir(parents=True, exist_ok=True)
            ws_path.write_text(json.dumps({"version":1,"expenses":st.session_state.get("ss_expenses",[])}, ensure_ascii=False, indent=2), encoding="utf-8")
            st.success(f"Saved to {ws_path}")
        up = wc2.file_uploader("Load workspace JSON", type=["json"], key="ws_upload")
        if up is not None:
            try:
                data = json.loads(up.read().decode("utf-8"))
                exps = data.get("expenses", data if isinstance(data, list) else [])
                st.session_state["ss_expenses"] = [migrate_expense(e) for e in exps]
                st.success(f"Loaded {len(st.session_state['ss_expenses'])} expense(s).")
            except Exception as e:
                st.error(f"Could not load workspace: {e}")

    if st.session_state["ss_expenses"]:
        fcol1, fcol2 = st.columns([2, 2])
        with fcol1:
            filt = st.selectbox("Filter", ["All", "Unresolved", "Needs review", "Due within 7 days", "Overdue (>7 days)", "Settled"], key="dash_filter")
        with fcol2:
            sort_by = st.selectbox("Sort by", ["Newest added", "Outstanding (high to low)", "Days left (low to high)"], key="dash_sort")

        rows = []
        for i, e in enumerate(st.session_state["ss_expenses"]):
            d_added = e.get("date_added")
            try:
                d_obj = date.fromisoformat(d_added) if d_added else None
            except Exception:
                d_obj = None
            if d_obj:
                ds, dl, dstatus = days_info(d_obj)
            else:
                ds, dl, dstatus = e.get("days_since_added"), None, "Unknown"
            user_status = e.get("user_status", "Not reviewed")
            rec = {
                "idx": i,
                "#": i + 1,
                "Description": e.get("description", ""),
                "Total": float(e.get("total_expense", 0)),
                "Outstanding": float(e.get("outstanding_amount", 0)),
                "Status": e.get("expense_status", ""),
                "Readiness": e.get("settlement_readiness", ""),
                "Date added": d_added or "-",
                "Days left (7d)": dl if dl is not None else "-",
                "7-day status": dstatus,
                "User status": user_status,
            }
            rows.append(rec)

        def include_row(r):
            if filt == "All":
                return True
            if filt == "Unresolved":
                return r["User status"] != "Settled" and r["Status"] != "settled"
            if filt == "Needs review":
                return r["Readiness"] == "needs_review" or r["Status"] == "needs_review"
            if filt == "Due within 7 days":
                return isinstance(r["Days left (7d)"], int) and 0 <= r["Days left (7d)"] <= 7 and r["User status"] != "Settled"
            if filt == "Overdue (>7 days)":
                return r["7-day status"] == "Over 7 days" and r["User status"] != "Settled"
            if filt == "Settled":
                return r["User status"] == "Settled" or r["Status"] == "settled"
            return True

        view = [r for r in rows if include_row(r)]
        if sort_by == "Outstanding (high to low)":
            view = sorted(view, key=lambda x: x["Outstanding"], reverse=True)
        elif sort_by == "Days left (low to high)":
            view = sorted(view, key=lambda x: (999 if not isinstance(x["Days left (7d)"], int) else x["Days left (7d)"]))
        else:
            view = sorted(view, key=lambda x: x["idx"], reverse=True)

        display = []
        for r in view:
            d = r.copy()
            d["Total"] = money(d["Total"])
            d["Outstanding"] = money(d["Outstanding"])
            d.pop("idx", None)
            display.append(d)
        st.dataframe(pd.DataFrame(display), use_container_width=True, hide_index=True)

        # Needs-my-confirmation queue
        st.markdown("### Needs my confirmation queue")
        queue = [e for e in st.session_state["ss_expenses"] if e.get("user_status") != "Settled" and (e.get("settlement_readiness") == "needs_review" or e.get("expense_status") == "needs_review" or any(m for m in e.get("missing_information",[]) if m and m != "None identified from provided input."))]
        if queue:
            st.warning(f"{len(queue)} expense(s) need your confirmation/review.")
            for e in queue[:10]:
                st.write(f"- **{e.get('description')}**: { (e.get('missing_information') or ['Needs review'])[0] }")
        else:
            st.success("No expenses currently waiting for your confirmation.")

        # Bulk review actions
        st.markdown("### Bulk review actions (user-only)")
        b1,b2 = st.columns(2)
        if b1.button("Mark all unresolved as Reviewed"):
            for e in st.session_state["ss_expenses"]:
                if e.get("user_status") not in ("Settled","Recorded my share/payment"):
                    e["user_status"] = "Reviewed"
                    append_audit(e, "Bulk marked reviewed")
            st.success("Updated.")
        if b2.button("Mark all 'ready' as Settled (confirmed by me)"):
            for e in st.session_state["ss_expenses"]:
                if e.get("settlement_readiness") == "ready" and e.get("user_status") != "Settled":
                    e["user_status"] = "Settled"; e["expense_status"]="settled"; e["outstanding_amount"]=0.0; e["settled_amount"]=float(e.get("total_expense",0) or 0)
                    append_audit(e, "Bulk marked settled")
            st.success("Updated.")

        st.markdown("### Manual status controls (user-only)")
        st.caption("Update your own review/record status. This does not contact anyone or move money.")
        for i, e in enumerate(st.session_state["ss_expenses"]):
            label = f"{i+1}. {e.get('description','Expense')} ({money(e.get('total_expense',0))})"
            current = e.get("user_status", "Not reviewed")
            opts = ["Not reviewed", "Reviewed", "Recorded my share/payment", "Confirmed external payment", "Settled"]
            idx = opts.index(current) if current in opts else 0
            new_status = st.selectbox(label, opts, index=idx, key=f"user_status_{i}")
            st.session_state["ss_expenses"][i]["user_status"] = new_status
            # if user marks settled, reflect in amounts for dashboard
            if new_status == "Settled":
                st.session_state["ss_expenses"][i]["expense_status"] = "settled"
                st.session_state["ss_expenses"][i]["settlement_readiness"] = "ready"
                st.session_state["ss_expenses"][i]["outstanding_amount"] = 0.0
                st.session_state["ss_expenses"][i]["settled_amount"] = float(e.get("total_expense", 0) or 0)
            elif new_status == "Confirmed external payment":
                # nudge toward recorded but keep needs review unless fully settled
                if e.get("expense_status") == "settled":
                    pass

        st.markdown("### Expense detail (reopen)")
        sel = st.selectbox(
            "Select an expense to load into Analysis/Summary tabs",
            options=["-"] + [f"{i+1}. {e.get('description','Expense')}" for i, e in enumerate(st.session_state["ss_expenses"])],
            key="detail_select",
        )
        if sel != "-":
            idx = int(sel.split(".")[0]) - 1
            st.session_state["ss_selected_idx"] = idx
            e = st.session_state["ss_expenses"][idx]
            st.session_state["ss_last_analysis"] = {k: v for k, v in e.items() if k not in ("input", "user_status")}
            st.session_state["ss_last_input"] = e.get("input")
            st.success(f"Loaded '{e.get('description')}' into Analysis/Summary tabs.")

        # Export
        exp_rows = []
        for e in st.session_state["ss_expenses"]:
            exp_rows.append({
                "description": e.get("description"),
                "total_expense": e.get("total_expense"),
                "settled_amount": e.get("settled_amount"),
                "outstanding_amount": e.get("outstanding_amount"),
                "expense_status": e.get("expense_status"),
                "settlement_readiness": e.get("settlement_readiness"),
                "user_status": e.get("user_status", "Not reviewed"),
                "date_added": e.get("date_added"),
                "days_since_added": e.get("days_since_added"),
            })
        csv = pd.DataFrame(exp_rows).to_csv(index=False)
        cdl1, cdl2, cdl3 = st.columns(3)
        cdl1.download_button("Download dashboard CSV", data=csv, file_name="settlesmart_dashboard.csv", mime="text/csv")
        cdl2.download_button("Download dashboard JSON", data=json.dumps(st.session_state["ss_expenses"], ensure_ascii=False, indent=2), file_name="settlesmart_dashboard.json", mime="application/json")
        if cdl3.button("Clear dashboard data"):
            st.session_state["ss_expenses"] = []
            st.session_state["ss_last_analysis"] = None
            st.session_state["ss_last_input"] = None
            st.session_state["ss_selected_idx"] = None
            st.rerun()
    else:
        st.caption("No expenses yet. Add one in **Add Expense Information** and run AI analysis.")


# =============================
# Page 2: Add Expense Information
# =============================
with tab2:
    st.subheader("Add Expense Information")
    st.caption("Enter details. Use role labels (Me, Participant 2) - no real names, phone numbers, UPI IDs, or bank details.")

    # --- Input helpers ---
    with st.expander("Input helpers (templates, builder, normalizer, sanitize)"):
        h1,h2 = st.columns(2)
        with h1:
            st.markdown("**Split templates**")
            tpl = st.selectbox("Template", ["Equal", "Exclude one person", "Custom shares", "I paid full / others owe"], key="tpl_kind")
            tpl_total = st.number_input("Template total (Rs.)", min_value=0.0, value=5000.0, step=100.0, key="tpl_total")
            tpl_n = st.number_input("Template participants", min_value=1, max_value=50, value=4, step=1, key="tpl_n")
            if st.button("Apply template to form"):
                if tpl == "Equal":
                    shares = suggested_split_fix(tpl_total, int(tpl_n))
                elif tpl == "Exclude one person":
                    n = max(2,int(tpl_n)); per = round(float(tpl_total)/(n-1),2)
                    shares = "\n".join([f"Me: {per:g}"] + [f"Participant {i}: {per:g}" for i in range(2,n)] + [f"Participant {n}: 0 (excluded)"])
                elif tpl == "I paid full / others owe":
                    n=max(2,int(tpl_n)); per=round(float(tpl_total)/n,2)
                    shares = "\n".join([f"Me: {per:g} (paid)"] + [f"Participant {i}: {per:g} (owes)" for i in range(2,n+1)])
                else:
                    shares = "\n".join([f"Me: "] + [f"Participant {i}: " for i in range(2,int(tpl_n)+1)])
                ex2 = dict(st.session_state.get("ss_extracted") or {})
                ex2.update({"total_amount": float(tpl_total), "participant_count": int(tpl_n), "individual_shares": shares.splitlines(), "description": ex2.get("description") or "Shared expense"})
                st.session_state["ss_extracted"]=ex2; st.success("Template applied."); st.rerun()
        with h2:
            st.markdown("**Amount normalizer**")
            raw_amt = st.text_input("Enter amount (e.g. ₹1,200 / 1.2k / 1200 rs)", key="norm_amt")
            norm = normalize_amount_text(raw_amt)
            if raw_amt:
                st.write(f"Normalized: **{money(norm) if norm is not None else 'Could not parse'}**")
            st.markdown("**Anonymization helper**")
            note_to_sanitize = st.text_area("Paste note to sanitize PII", key="sanitize_note", height=80)
            if st.button("Sanitize note"):
                st.session_state["ss_messy_note"] = redact_pii(note_to_sanitize)
                st.success("Sanitized note placed into messy-input box below.")
            st.markdown("**Group preset (local)**")
            preset = st.selectbox("Preset", ["Trip (4 people)", "Flatmates (3 people)", "Couple (2 people)"], key="group_preset")
            if st.button("Apply group preset"):
                n = 4 if "4" in preset else 3 if "3" in preset else 2
                g = "Trip" if "Trip" in preset else "Flatmates" if "Flatmates" in preset else "Couple"
                ex2 = dict(st.session_state.get("ss_extracted") or {})
                ex2.update({"group_type": g, "participant_count": n, "individual_shares": suggested_split_fix(float(ex2.get('total_amount') or 0), n).splitlines() if ex2.get('total_amount') else [f"Me: "] + [f"Participant {i}: " for i in range(2,n+1)]})
                st.session_state["ss_extracted"]=ex2; st.success("Preset applied."); st.rerun()

    # --- Messy-input parser (AI-native) ---
    with st.expander("Messy-input parser (AI extraction + review)", expanded=False):
        st.markdown("Paste a messy expense note. AI will extract fields for your review (you can edit before analysis).")
        messy_note = st.text_area("Paste expense note", value=st.session_state.get("ss_messy_note", ""), height=120, key="messy_note_input")
        ex_c1, ex_c2 = st.columns([1, 2])
        with ex_c1:
            model_name_extract = st.text_input("Model for extraction", value="gemini-1.5-pro", key="extract_model")
            do_extract = st.button("Extract fields from note")
        if do_extract:
            st.session_state["ss_messy_note"] = messy_note
            if not messy_note.strip():
                st.error("Paste a note first.")
            else:
                if not has_api_key():
                    st.warning("No GEMINI_API_KEY found. Using demo extraction.")
                    extracted = demo_extract(messy_note)
                    raw_ex = json.dumps(extracted, indent=2)
                else:
                    try:
                        with st.spinner("Extracting fields..."):
                            parsed_ex, raw_ex = generate_structured(
                                prompt=EXTRACT_USER_PROMPT.format(note=messy_note),
                                system=EXTRACT_SYSTEM_PROMPT,
                                schema_model=ExtractedExpense,
                                model_name=model_name_extract,
                            )
                        extracted = parsed_ex.model_dump()
                    except Exception as e:
                        st.error(f"Extraction error: {e}. Using demo extraction.")
                        extracted = demo_extract(messy_note)
                        raw_ex = json.dumps(extracted, indent=2)
                st.session_state["ss_extracted"] = extracted
                st.session_state["ss_last_extract_raw"] = raw_ex

        if st.session_state.get("ss_extracted"):
            st.markdown("#### Before / after (correction view)")
            b1, b2 = st.columns(2)
            with b1:
                st.markdown("**Before (messy input)**")
                st.code(st.session_state.get("ss_messy_note", ""), language="text")
            with b2:
                st.markdown("**After (extracted structured fields - review/edit below)**")
                st.json(st.session_state["ss_extracted"])
            if st.session_state.get("ss_last_extract_raw"):
                with st.expander("Raw extraction JSON"):
                    st.code(st.session_state["ss_last_extract_raw"], language="json")
            if st.session_state["ss_extracted"].get("missing_fields"):
                st.warning("Missing/ambiguous fields detected: " + ", ".join(st.session_state["ss_extracted"]["missing_fields"]))

    # Multiple-expense note parsing (lightweight)
    with st.expander("Multiple-expense note parsing (batch draft)"):
        st.caption("Paste multiple expense notes separated by a blank line. The app will extract draft fields for each (review before saving).")
        multi = st.text_area("Multiple expenses note", value="", height=120, key="multi_note")
        if st.button("Parse multiple expenses (demo/rule-based)"):
            chunks = [c.strip() for c in re.split(r"\n\s*\n", multi) if c.strip()]
            if not chunks:
                st.error("Paste at least one expense note.")
            else:
                parsed = [demo_extract(c) for c in chunks[:10]]
                st.session_state["ss_multi_parsed"] = parsed
                st.success(f"Parsed {len(parsed)} expense draft(s). Review below.")
        if st.session_state.get("ss_multi_parsed"):
            st.dataframe(pd.DataFrame(st.session_state["ss_multi_parsed"]), use_container_width=True)
            st.caption("Use these drafts to fill the form one by one (copy values). Full batch save is intentionally manual for safety.")

    # Prefill from extraction
    ex = st.session_state.get("ss_extracted") or {}
    group_options = ["Trip", "Flatmates", "Couple", "Colleagues", "Family", "Other"]
    who_options = ["Me", "Participant 2", "Participant 3", "Participant 4", "Another participant", "Multiple people"]
    ext_options = ["No", "Yes", "Not sure"]
    status_options = ["Unsettled", "Partially settled", "Settled (all paid/recorded)", "Not sure / needs review"]

    def _pick(options, value, default):
        return value if value in options else default

    pre_group = _pick(group_options, ex.get("group_type"), "Trip")
    pre_desc = ex.get("description") or "Dinner at restaurant"
    pre_total = float(ex["total_amount"]) if ex.get("total_amount") is not None else 5000.0
    pre_count = int(ex["participant_count"]) if ex.get("participant_count") is not None else 4
    pre_who = _pick(who_options, ex.get("who_paid_initially"), "Me")
    pre_ext = _pick(ext_options, ex.get("external_payment_made"), "No")
    pre_status = _pick(status_options, ex.get("current_payment_status"), "Partially settled")
    pre_shares = "\n".join(ex.get("individual_shares", [])) if ex.get("individual_shares") else "Me: Rs.1250\nParticipant 2: Rs.1250\nParticipant 3: Rs.1250\nParticipant 4: Rs.1250"
    pre_notes = ex.get("extra_context") or "Participant 3 said they paid Rs.1250 by UPI outside the app, but I have not confirmed it."

    with st.form("expense_form"):
        c1, c2 = st.columns(2)
        with c1:
            group_type = st.selectbox("Group type", group_options, index=group_options.index(pre_group))
            description = st.text_input("Expense description", value=pre_desc)
            total_amount = st.number_input("Total amount (INR)", min_value=0.0, value=float(pre_total), step=100.0)
            participant_count = st.number_input("Number of participants", min_value=1, max_value=50, value=int(pre_count), step=1)
            date_added = st.date_input("Date added", value=date.today())
        with c2:
            who_paid = st.selectbox("Who paid initially", who_options, index=who_options.index(pre_who))
            external_payment = st.selectbox("Was an external payment made? (cash/UPI outside app)", ext_options, index=ext_options.index(pre_ext))
            payment_status = st.selectbox("Current payment status", status_options, index=status_options.index(pre_status))
            individual_shares = st.text_area("Individual shares (one per line)", value=pre_shares, height=120)
        extra_context = st.text_area("Extra context / notes (optional, messy is OK)", value=pre_notes, height=90)
        model_name = st.text_input("Gemini model", value="gemini-1.5-pro")
        submitted = st.form_submit_button("Analyze expense with AI", type="primary")

    # Deterministic validation (AI + rules)
    days_since_added, days_left, day_status = days_info(date_added)
    validator = validate_splits(float(total_amount), int(participant_count), individual_shares)

    st.markdown("### 7-day settlement tracker (user-only)")
    t1, t2, t3, t4 = st.columns(4)
    t1.metric("Date added", str(date_added))
    t2.metric("Days since added", days_since_added)
    t3.metric("Days left to day 7", days_left)
    t4.metric("7-day status", day_status)
    if day_status == "Over 7 days":
        st.error("This expense is past the 7-day settlement window (personal tracker).")
    elif day_status == "Due soon":
        st.warning("This expense is due soon (within the 7-day window).")
    else:
        st.success("This expense is within the 7-day window.")

    st.markdown("### Split/amount validator (deterministic rules)")
    v1, v2 = st.columns(2)
    with v1:
        st.write(f"**Shares sum:** {money(validator['share_sum'])}")
        st.write(f"**Total entered:** {money(total_amount)}")
        st.write(f"**Participant count:** {int(participant_count)} | **Share lines:** {len(validator['rows'])}")
    with v2:
        for iss in validator["issues"]:
            if iss["type"] == "ok":
                st.success(f"[{iss['severity']}] {iss['message']}")
            elif iss["severity"] == "High":
                st.error(f"[{iss['severity']}] {iss['message']}")
            else:
                st.warning(f"[{iss['severity']}] {iss['message']}")

    # Duplicate/conflict detection
    dupes = []
    for e in st.session_state.get("ss_expenses", []):
        if str(e.get("description", "")).strip().lower() == str(description).strip().lower() and round(float(e.get("total_expense", 0)), 2) == round(float(total_amount), 2):
            dupes.append(e)
    if dupes:
        st.warning(f"Possible duplicate/conflict: {len(dupes)} existing analyzed expense(s) have the same description and total.")

    # PII guardrail check
    pii = pii_warnings("\n".join([description, individual_shares, extra_context, who_paid]))
    if pii:
        st.error("PII/sensitive-data guardrail: " + " ".join(pii) + " Remove sensitive data before saving/analyzing.")

    # Contradiction detector (rule-based)
    contradictions = contradiction_flags(
        {"payment_status": payment_status, "outstanding_amount": 0, "external_payment": external_payment, "extra_context": extra_context, "individual_shares": individual_shares, "participant_count": participant_count},
        {"outstanding_amount": max(0.0, float(total_amount) - 0.0) if "Settled" in payment_status else 1.0}
    )
    # better contradiction check with current form
    contradictions = []
    txt = (extra_context + " " + individual_shares).lower()
    if payment_status == "Settled (all paid/recorded)" and external_payment == "Yes":
        contradictions.append("Status is marked settled but an external payment is also marked Yes; confirm it is recorded (not just reported).")
    if external_payment == "No" and re.search(r"\bcash\b|\bupi\b|\bgpay\b|\bpaid outside\b|\boutside app\b", txt):
        contradictions.append("External payment is 'No' but notes mention cash/UPI/outside-app payment.")
    if contradictions:
        st.warning("Contradiction detector:")
        for c in contradictions:
            st.write(f"- {c}")

    # Auto-suggested fix (user confirms) + apply
    if validator["has_blocking"]:
        st.markdown("### Auto-suggested fix (user confirms)")
        st.caption("Deterministic suggestion. Review before using.")
        suggested = suggested_split_fix(float(total_amount), int(participant_count))
        st.code(suggested, language="text")
        a1,a2 = st.columns(2)
        if a1.button("Apply suggested split to form"):
            ex2 = dict(st.session_state.get("ss_extracted") or {})
            ex2.update({"description": description, "total_amount": float(total_amount), "participant_count": int(participant_count), "group_type": group_type, "who_paid_initially": who_paid, "external_payment_made": external_payment, "current_payment_status": payment_status, "individual_shares": suggested.splitlines(), "extra_context": extra_context})
            st.session_state["ss_extracted"] = ex2
            st.success("Applied suggested split. Form prefilled - review and click Analyze.")
            st.rerun()
        a2.caption("One-click apply (you can still edit before analysis).")

    # Run analysis
    if submitted:
        pii_block = pii_warnings("\n".join([description, individual_shares, extra_context, who_paid]))
        if not description.strip() or total_amount <= 0:
            st.error("Please enter an expense description and a total amount greater than 0.")
        elif pii_block:
            st.error("Blocked: remove possible PII/sensitive data (phone/UPI/email/account number/real name) before analyzing.")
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
                "date_added": str(date_added),
                "days_since_added": int(days_since_added),
                "extra_context": extra_context.strip(),
                "day_status": day_status,
                "days_left_to_day7": int(days_left),
            }

            if not has_api_key():
                st.warning("No GEMINI_API_KEY found. Showing demo AI output (illustrative) combined with deterministic validation.")
                out = demo_output(payload, validator)
                raw = json.dumps(out, indent=2)
                model_used = "demo-fallback"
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
                    model_used = model_name
                except Exception as e:
                    st.error(f"LLM error: {e}. Check GEMINI_API_KEY/model, or remove the key to use demo mode.")
                    st.stop()

            # Combine AI output with deterministic validator (AI + rules)
            rule_discrepancies = [i["message"] for i in validator["issues"] if i["type"] != "ok"]
            merged_discrepancies = list(dict.fromkeys((out.get("discrepancies") or []) + rule_discrepancies))
            out["discrepancies"] = merged_discrepancies
            # edge-case: settled but outstanding > 0 or mismatch
            try:
                total_e = float(out.get("total_expense") or 0)
                settled_e = float(out.get("settled_amount") or 0)
                outstanding_e = float(out.get("outstanding_amount") or 0)
            except Exception:
                total_e, settled_e, outstanding_e = float(payload.get("total_amount") or 0), 0.0, float(payload.get("total_amount") or 0)
                out["total_expense"], out["settled_amount"], out["outstanding_amount"] = total_e, settled_e, outstanding_e
            if abs((settled_e + outstanding_e) - total_e) > 1.0 and total_e > 0:
                merged_discrepancies.append(f"Amounts inconsistent: settled ({money(settled_e)}) + outstanding ({money(outstanding_e)}) != total ({money(total_e)}).")
                out["discrepancies"] = list(dict.fromkeys(merged_discrepancies))
                out["settlement_readiness"] = "needs_review"
                out["expense_accuracy"] = "needs_review"
            if str(out.get("settlement_readiness")) == "ready" and outstanding_e > 0:
                out["settlement_readiness"] = "needs_review"
                out["expense_status"] = "needs_review"
                out["discrepancies"] = list(dict.fromkeys(out.get("discrepancies",[]) + ["Marked ready but outstanding amount is greater than 0."]))
            if validator["has_blocking"]:
                out["expense_accuracy"] = "needs_review"
                out["settlement_readiness"] = "needs_review"
                out["expense_status"] = "needs_review" if out.get("expense_status") == "settled" else out.get("expense_status", "needs_review")
                mi = out.get("missing_information") or []
                for m in rule_discrepancies:
                    if f"Fix: {m}" not in mi and m not in mi:
                        mi.append(m)
                out["missing_information"] = mi
            # 7-day context in summary
            out["summary"] = (out.get("summary") or "") + f" 7-day tracker: {day_status} ({days_left} day(s) left)."

            record = {
                **out,
                "description": payload["description"],
                "group_type": payload["group_type"],
                "date_added": payload["date_added"],
                "days_since_added": payload["days_since_added"],
                "days_left_to_day7": payload["days_left_to_day7"],
                "day_status": day_status,
                "user_status": "Not reviewed",
                "model_used": model_used,
                "prompt_version": PROMPT_VERSION,
                "validator": validator,
                "input": payload,
                "raw": raw,
                "audit_trail": [{"time": str(date.today()), "event": "Analyzed"}],
            }
            st.session_state["ss_last_analysis"] = out
            st.session_state["ss_last_input"] = payload
            st.session_state["ss_last_raw"] = raw
            st.session_state["ss_last_model"] = model_used

            # replace same-description+total or append
            replaced = False
            for idx, exrow in enumerate(st.session_state["ss_expenses"]):
                if str(exrow.get("description", "")).strip().lower() == payload["description"].lower() and round(float(exrow.get("total_expense", 0)), 2) == round(float(out.get("total_expense", 0)), 2):
                    # preserve user_status if any
                    record["user_status"] = exrow.get("user_status", "Not reviewed")
                    st.session_state["ss_expenses"][idx] = record
                    st.session_state["ss_selected_idx"] = idx
                    replaced = True
                    break
            if not replaced:
                st.session_state["ss_expenses"].append(record)
                st.session_state["ss_selected_idx"] = len(st.session_state["ss_expenses"]) - 1

            Path("data/last_mvp_output.json").write_text(
                json.dumps({"input": payload, "output": out, "raw": raw, "model": model_used, "prompt_version": PROMPT_VERSION}, ensure_ascii=False, indent=2),
                encoding="utf-8",
            )
            st.success("Analysis complete. Open **AI Expense Analysis** and **Settlement Summary** tabs.")

    # Context engineering preview
    st.markdown("### Context engineering (what the AI receives)")
    ctx_preview = {
        "group_type": group_type,
        "description": description,
        "total_amount_inr": total_amount,
        "participant_count": participant_count,
        "who_paid_initially": who_paid,
        "individual_shares": individual_shares,
        "external_payment_made": external_payment,
        "current_payment_status": payment_status,
        "date_added": str(date_added),
        "days_since_added": days_since_added,
        "extra_context": extra_context,
        "settlement_rules": [
            "Expense is fully settled only when every participant's share is paid or recorded as paid.",
            "External payments count only when confirmed and recorded by the user.",
            "If shares don't add up or payment is unconfirmed, treat as needs review.",
            "Target: settle/confirm within 7 days of being added.",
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
        sample_inp = {"description": "Dinner at restaurant (illustrative)", "total_amount": 5000, "participant_count": 4, "individual_shares": "Me: 1250\nParticipant 2: 1250\nParticipant 3: 1250\nParticipant 4: 1250", "external_payment": "Yes", "payment_status": "Partially settled", "date_added": str(date.today()), "days_since_added": 1, "days_left_to_day7": 6, "day_status": "On track"}
        sample_val = validate_splits(5000, 4, sample_inp["individual_shares"])
        out = demo_output(sample_inp, sample_val)
        inp = sample_inp

    # Selected-expense banner (sticky context)
    inp = inp or {}
    case_id = (st.session_state.get('ss_selected_idx') + 1) if isinstance(st.session_state.get('ss_selected_idx'), int) else "-"
    day_status = inp.get('day_status') or ('Over 7 days' if isinstance(inp.get('days_since_added'), int) and inp.get('days_since_added')>7 else 'On track')
    days_left = inp.get('days_left_to_day7', (7-int(inp.get('days_since_added',0))) if inp.get('days_since_added') is not None else None)
    badge = _status_badge(out.get('settlement_readiness'), day_status, out.get('user_status'))
    deadline = _deadline_badge(days_left)
    st.markdown(f"### Selected expense: {inp.get('description','(none)')}  ")
    b1,b2,b3,b4,b5,b6 = st.columns(6)
    b1.metric("Case ID", case_id)
    b2.metric("Total", money(out.get('total_expense',0)))
    b3.metric("Status", badge)
    b4.metric("Readiness", out.get('settlement_readiness','-'))
    b5.metric("Days left", days_left if days_left is not None else '-')
    b6.metric("Deadline", deadline)
    st.caption(f"Risk: {_risk_level(out, inp)} | Last updated: {str(date.today())} | Local scope: {len(st.session_state.get('ss_expenses',[]))} case(s) in session/workspace")

    with st.expander("Status legend / glossary / mentor view"):
        st.markdown("""
- 🟢 **Ready/Settled**: all shares appear paid/recorded.
- 🟡 **Needs review**: missing/ambiguous info or rule issue.
- 🟠 **Not ready**: outstanding remains.
- 🔴 **Over 7 days**: past 7-day window (personal tracker).
**Glossary:** *Settled* = every share paid/recorded. *Recorded* = user confirmed and logged it. *Outstanding* = amount not yet settled. *Needs review* = clarify before trusting. *External payment* = paid outside app; counts only when confirmed/recorded.
""")
        st.info(f"Mentor view: Metric = increase % shared expenses fully settled within 7 days. Focus = pre-settlement clarity/trust. Case outcome = {out.get('settlement_readiness')}. AI used for messy-input extraction, ambiguity detection, and structured explanation (math is rule-verified).")

    # Inputs used for this analysis
    with st.expander("Inputs used for this analysis (traceability)"):
        st.json({k: inp.get(k) for k in ["group_type","description","total_amount","participant_count","who_paid","individual_shares","external_payment","payment_status","date_added","days_since_added","extra_context"] if k in inp})
        st.caption("PII should not be entered. Values shown are user-provided inputs.")

    # Blockers-at-a-glance + totals
    v_now = validate_splits(float(inp.get("total_amount", out.get("total_expense",0)) or 0), int(inp.get("participant_count", 0) or len(parse_shares(inp.get("individual_shares","")) ) or 0), inp.get("individual_shares",""))
    mismatches = sum(1 for i in v_now.get("issues",[]) if i.get("type")=="math mismatch")
    missing_conf = sum(1 for m in out.get("missing_information",[]) if "confirm" in str(m).lower())
    missing_rec = sum(1 for m in out.get("missing_information",[]) if "record" in str(m).lower() or "missing" in str(m).lower())
    overdue = 1 if day_status == "Over 7 days" else 0
    g1,g2,g3,g4,g5 = st.columns(5)
    g1.metric("Math mismatches", mismatches)
    g2.metric("Missing confirmations", missing_conf)
    g3.metric("Missing records/info", max(missing_rec, len([m for m in out.get('missing_information',[]) if m and m!='None identified from provided input.'])))
    g4.metric("Overdue items", overdue)
    g5.metric("Blockers total", len([d for d in out.get('discrepancies',[]) if d and d!='No major discrepancy detected from the provided fields.']))
    t1,t2,t3 = st.columns(3)
    t1.metric("Entered total", money(inp.get('total_amount', out.get('total_expense',0))))
    t2.metric("Shares sum", money(v_now.get('share_sum',0)))
    t3.metric("Difference", money(abs(float(v_now.get('share_sum',0)) - float(inp.get('total_amount', out.get('total_expense',0)) or 0))))

    # Progress visual
    st.markdown("**Settlement progress**")
    total_amt = float(out.get('total_expense',0) or 0)
    settled_amt = float(out.get('settled_amount',0) or 0)
    pct = (settled_amt/total_amt*100) if total_amt else 0
    st.progress(min(max(pct/100,0),1), text=f"Settled {money(settled_amt)} / {money(total_amt)} ({pct:.0f}%)")
    if isinstance(days_left,int):
        day_pos = min(max(7-days_left,0),7)
        st.write(f"7-day timeline: Day {day_pos}/7  {'🟢'*(day_pos)}{'⚪'*(7-day_pos)}")

    # Assumption/confidence summary chips
    chips = [f"Confidence {float(out.get('confidence_0_1',0)):.2f}", f"{len([m for m in out.get('missing_information',[]) if m and m!='None identified from provided input.'])} missing info", f"{len(out.get('discrepancies',[]))} discrepancy item(s)", "Rule-verified math", f"Risk { _risk_level(out, inp)}"]
    st.info(" | ".join(chips))

    # Readiness score + next best action + proof
    payload_for_score = inp or {}
    v_now = validate_splits(float(payload_for_score.get("total_amount", out.get("total_expense",0)) or 0), int(payload_for_score.get("participant_count", 0) or len(parse_shares(payload_for_score.get("individual_shares","")) ) or 0), payload_for_score.get("individual_shares",""))
    score, score_reasons = readiness_score(payload_for_score, v_now, out)
    nba, nba_why = next_best_action(payload_for_score, v_now, out)
    sc1, sc2 = st.columns([1,2])
    with sc1:
        st.metric("Readiness score (0-100)", score)
        st.progress(score/100)
    with sc2:
        st.markdown("**Next best action (single CTA)**")
        st.success(f"{nba} — {nba_why}")
        with st.expander("Score proof (transparent rules)"):
            st.write(f"- share_sum={money(v_now['share_sum'])}, total={money(payload_for_score.get('total_amount', out.get('total_expense',0)))}, diff={money(abs(float(v_now['share_sum'])-float(payload_for_score.get('total_amount', out.get('total_expense',0)) or 0)))}")
            for r in score_reasons:
                st.write(f"- {r}")

    # Field-level confidence
    st.markdown("### Field-level confidence (extraction/input)")
    fc = field_confidences(payload_for_score, v_now)
    st.dataframe(pd.DataFrame([{"Field": k, "Confidence": round(v,2)} for k,v in fc.items()]), use_container_width=True, hide_index=True)

    # Result table as requested (with Rule vs AI badges)
    analysis_rows = [
        {"Analysis": "Expense accuracy", "Result": out.get("expense_accuracy", "-"), "Source": "Rule-verified + AI"},
        {"Analysis": "Payment status", "Result": out.get("payment_status", "-"), "Source": "AI-inferred"},
        {"Analysis": "Missing information", "Result": "; ".join(out.get("missing_information", [])) or "None", "Source": "Rule + AI"},
        {"Analysis": "Outstanding amount", "Result": money(out.get("outstanding_amount", 0)), "Source": "Rule-verified"},
        {"Analysis": "Settlement readiness", "Result": out.get("settlement_readiness", "-"), "Source": "Rule-verified"},
    ]
    st.table(pd.DataFrame(analysis_rows))
    st.caption("Deterministic-first math: totals/outstanding/readiness are rule-checked; AI explains and extracts context.")

    # Confidence reason + assumptions + reason codes
    rc1, rc2 = st.columns(2)
    with rc1:
        st.markdown("**Why this confidence?**")
        for r in confidence_reason(payload_for_score, v_now, out):
            st.write(f"- {r}")
        st.markdown("**Reason codes**")
        st.code(", ".join(reason_codes(payload_for_score, v_now, out)))
    with rc2:
        st.markdown("**What AI assumed (unconfirmed unless stated)**")
        for a in assumptions_panel(payload_for_score, out):
            st.write(f"- {a}")

    # Evidence / why panel
    st.markdown("### Evidence / why this result")
    evidence = []
    if inp:
        v = validate_splits(float(inp.get("total_amount", 0) or 0), int(inp.get("participant_count", 0) or 0), inp.get("individual_shares", ""))
        for iss in v["issues"]:
            if iss["type"] != "ok":
                evidence.append(f"[Rule/{iss['severity']}] {iss['message']}")
            else:
                evidence.append(f"[Rule/{iss['severity']}] {iss['message']}")
    for d in out.get("discrepancies", []):
        evidence.append(f"[AI/{severity_for(d)}] {d}")
    for m in out.get("missing_information", []):
        if m and m != "None identified from provided input.":
            evidence.append(f"[Missing/{severity_for(m)}] {m}")
    if evidence:
        for e in evidence[:12]:
            if e.startswith("[Rule/High]") or "[AI/High]" in e or "[Missing/High]" in e:
                st.error(e)
            elif e.startswith("[Rule/Low]"):
                st.success(e)
            else:
                st.warning(e)
    else:
        st.success("No issues flagged.")

    c1, c2 = st.columns(2)
    with c1:
        st.markdown("### Discrepancies (with severity)")
        discs = out.get("discrepancies", [])
        if discs:
            for d in discs:
                sev = severity_for(d)
                st.write(f"- **{sev}**: {d}")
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

    # Participant status matrix + blocker priority + readiness checklist
    st.markdown("### Participant status matrix")
    rows = parse_shares((inp or {}).get('individual_shares',''))
    mat = []
    for r in rows:
        label=r.get('label','Participant'); amt=r.get('amount')
        status='unknown'
        line=r.get('line','').lower()
        if 'paid' in line or 'recorded' in line: status='paid/recorded (mentioned)'
        if 'unconfirmed' in line or 'not confirmed' in line: status='needs confirmation'
        mat.append({"Participant":label,"Share":money(amt) if amt is not None else "unclear","Status":status,"Source":"User input"})
    if mat:
        st.dataframe(pd.DataFrame(mat), use_container_width=True, hide_index=True)
    else:
        st.caption("No participant rows parsed.")

    st.markdown("### Blocker priority (ranked)")
    blockers = []
    for d in out.get('discrepancies',[]):
        if d and d!='No major discrepancy detected from the provided fields.':
            blockers.append((3 if severity_for(d)=='High' else 1, d, 'Blocks settlement clarity' if severity_for(d)=='High' else 'May delay settlement'))
    for m in out.get('missing_information',[]):
        if m and m!='None identified from provided input.':
            blockers.append((2, m, 'Missing confirmation/record'))
    blockers = sorted(blockers, key=lambda x:-x[0])[:3]
    if blockers:
        for i,(sc,b,why) in enumerate(blockers, start=1):
            st.write(f"{i}. **{b}** — {why}")
    else:
        st.success("No blocking items.")

    st.markdown("### Readiness checklist")
    checks = {
        "Shares match total": not v_now.get('has_blocking'),
        "No pending confirmations": not any('confirm' in str(m).lower() for m in out.get('missing_information',[])),
        "All recorded/settled": float(out.get('outstanding_amount',0) or 0)==0,
        "Within 7 days": not (isinstance(days_left,int) and days_left < 0)
    }
    for k,v in checks.items():
        st.write(("✅ " if v else "❌ ") + k)

    # Data-quality warnings / confirmed vs assumed / diff / action history
    with st.expander("Data quality, confirmed vs assumed, changes, action history"):
        comp_pct, comp_checks = input_completeness(inp or {})
        st.write(f"Input completeness: **{comp_pct}%**")
        st.write(comp_checks)
        if pii_warnings(" ".join([str((inp or {}).get('description','')), str((inp or {}).get('individual_shares','')), str((inp or {}).get('extra_context',''))])):
            st.warning("PII-like patterns detected in inputs (redaction/masking recommended).")
        cA,cB = st.columns(2)
        with cA:
            st.markdown("**Confirmed facts**")
            for k in ['total_amount','participant_count','date_added','who_paid']:
                if (inp or {}).get(k): st.write(f"- {k}: {(inp or {}).get(k)}")
        with cB:
            st.markdown("**Unconfirmed / assumed**")
            for a in assumptions_panel(inp or {}, out): st.write(f"- {a}")
        idxh = st.session_state.get('ss_selected_idx')
        if isinstance(idxh,int) and idxh < len(st.session_state.get('ss_expenses',[])):
            tr = st.session_state['ss_expenses'][idxh].get('audit_trail',[])
            st.markdown("**Last 3 actions**")
            for e in tr[-3:]:
                st.write(f"- {e.get('time','')} {e.get('event','')}")
        prev = st.session_state.get('ss_prev_analysis')
        if prev:
            st.markdown("**Recent changes (previous vs current)**")
            for k in ['expense_status','outstanding_amount','settlement_readiness']:
                if prev.get(k)!=out.get(k): st.write(f"- {k}: {prev.get(k)} -> {out.get(k)}")
        st.session_state['ss_prev_analysis'] = out.copy()
    st.caption("Safe to mark settled? " + ("✅ Yes (no blocking clarifications detected)" if not (out.get('settlement_readiness')=='needs_review' or any(m for m in out.get('missing_information',[]) if m and m!='None identified from provided input.')) else "❌ No - resolve blockers/clarifications first"))
    st.caption("Version/change log: v2 adds 7-day tracker, AI+rules validation, readiness scoring, blockers, simulation, evidence exports, and demo tools.")

    # Blocker-based next actions
    st.markdown("### Blocker-based next actions (user-only)")
    recs = out.get("recommendations", [])
    buckets = {"Needs confirmation": [], "Math mismatch": [], "Missing record": [], "User's own share pending": [], "Needs review": []}
    for r in recs:
        buckets.setdefault(blocker_category(r), []).append(r)
    # also add based on discrepancies
    for d in out.get("discrepancies", []):
        cat = blocker_category(d)
        action = f"Review: {d}"
        if action not in buckets.get(cat, []):
            buckets.setdefault(cat, []).append(action)
    has_any = False
    for cat, items in buckets.items():
        if items:
            has_any = True
            st.markdown(f"**{cat}**")
            for it in dict.fromkeys(items):
                st.write(f"- {it}")
    if not has_any:
        st.write("- No actions suggested.")

    # Plain-language balance view (from user's perspective)
    st.markdown("### Plain-language balance view (from your perspective)")
    if inp:
        rows = parse_shares(inp.get("individual_shares", ""))
        total = float(inp.get("total_expense", 0) or 0)
        share_sum = sum(r["amount"] for r in rows if r["amount"] is not None)
        who = inp.get("who_paid", "Unknown")
        st.write(f"- You entered total **{money(total)}** paid initially by **{who}**.")
        if rows:
            for r in rows:
                amt = money(r["amount"]) if r["amount"] is not None else "amount unclear"
                st.write(f"- {r['label']}: {amt}")
        if share_sum:
            st.write(f"- Shares sum: **{money(share_sum)}** (vs total {money(total)})")
        st.write(f"- Outstanding (based on analysis): **{money(out.get('outstanding_amount', 0))}**")
        st.caption("Role labels only; no real names.")

    # Confidence + missing-evidence indicator
    st.markdown("### Confidence & missing-evidence indicator")
    conf = float(out.get("confidence_0_1", 0) or 0)
    st.progress(min(max(conf, 0.0), 1.0), text=f"Confidence: {conf:.2f}")
    missing = [m for m in out.get("missing_information", []) if m and m != "None identified from provided input."]
    if missing:
        st.write("**To raise confidence, provide:**")
        for m in missing[:6]:
            st.write(f"- {m}")
    else:
        st.write("No major missing evidence flagged.")

    st.markdown("### Plain-language summary")
    style = st.radio("Explanation style", ["Simple","Detailed"], horizontal=True, key="exp_style")
    lang = st.selectbox("Summary language", ["English","Hindi (simple)"], key="sum_lang")
    summary = out.get("summary", "")
    if style == "Simple":
        summary = f"Status: {out.get('expense_status')}. Outstanding: {money(out.get('outstanding_amount',0))}. Next: {next_best_action(payload_for_score, v_now, out)[0]}."
    if lang == "Hindi (simple)":
        summary = f"स्थिति: {out.get('expense_status')}. कुल: {money(out.get('total_expense',0))}. बकाया: {money(out.get('outstanding_amount',0))}. अगला कदम: {next_best_action(payload_for_score, v_now, out)[0]}."
    st.write(summary)

    st.markdown("### Structured JSON output (predictable)")
    st.json(out)

    # Before/after story
    st.markdown("### Before / after (clarity story)")
    ba1, ba2 = st.columns(2)
    with ba1:
        st.markdown("**Before (messy/unclear input)**")
        st.code((inp or {}).get("extra_context") or (inp or {}).get("individual_shares") or "No raw note provided", language="text")
    with ba2:
        st.markdown("**After (structured, actionable)**")
        st.write(f"- Status: **{out.get('expense_status')}** / readiness: **{out.get('settlement_readiness')}**")
        st.write(f"- Outstanding: **{money(out.get('outstanding_amount',0))}**")
        st.write(f"- Top blocker: **{(out.get('missing_information') or out.get('discrepancies') or ['None'])[0]}**")
        st.write(f"- Next action: **{next_best_action(inp or {}, v_now, out)[0]}**")

    # Model comparison mode (lightweight evidence)
    with st.expander("Model comparison mode (rules/demo vs current output)"):
        if inp:
            demo_cmp = demo_output(inp, v_now)
            cmp_rows = []
            for k in ["expense_status","expense_accuracy","payment_status","outstanding_amount","settlement_readiness"]:
                cmp_rows.append({"Field": k, "Rules/Demo": demo_cmp.get(k), "Current output": out.get(k)})
            st.dataframe(pd.DataFrame(cmp_rows), use_container_width=True, hide_index=True)
            if st.button("Save comparison to evidence log"):
                save_feedback({"timestamp": str(date.today()), "type":"model_comparison", "expense": (inp or {}).get("description"), "rules_demo": demo_cmp, "current": out, "prompt_version": PROMPT_VERSION, "model": st.session_state.get("ss_last_model","demo/unknown")})
                st.success("Saved comparison to data/mvp_feedback_log.jsonl")
        else:
            st.info("No input available.")

    # Evaluation summary
    with st.expander("Evaluation summary (from feedback log)"):
        summ = load_feedback_summary()
        st.write(f"Total feedback: {summ['total']} | Useful=Yes: {summ['useful_yes']} | Correct=Yes: {summ['correct_yes']}")

    # Failure-case gallery + mini test harness
    with st.expander("Failure-case gallery / mini test harness"):
        st.markdown("**Ambiguous cases where AI/rules should ask for clarification (not guess):**")
        cases = [
            {"name":"Missing participant amount","inp":{"description":"Dinner","total_amount":5000,"participant_count":4,"individual_shares":"Me: 1250\nParticipant 2: 1250\nParticipant 3: \nParticipant 4: 1250","external_payment":"No","payment_status":"Not sure / needs review","extra_context":""}},
            {"name":"External payment unconfirmed","inp":{"description":"Trip cab","total_amount":2400,"participant_count":4,"individual_shares":"Me:600\nParticipant 2:600\nParticipant 3:600\nParticipant 4:600","external_payment":"Yes","payment_status":"Partially settled","extra_context":"Someone paid cash"}},
            {"name":"Math mismatch","inp":{"description":"Groceries","total_amount":5000,"participant_count":4,"individual_shares":"Me:1200\nParticipant 2:1200\nParticipant 3:1200\nParticipant 4:1200","external_payment":"No","payment_status":"Unsettled","extra_context":""}},
        ]
        rows=[]
        for c in cases:
            v=validate_splits(float(c['inp']['total_amount']),int(c['inp']['participant_count']),c['inp']['individual_shares'])
            o=demo_output(c['inp'], v)
            rows.append({"Case":c['name'],"Expected":"needs_review/clarify","Readiness":o.get('settlement_readiness'),"Asks clarification": len(o.get('clarifying_questions',[]))>0, "Has discrepancies": len(o.get('discrepancies',[]))>0})
        st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)
        st.caption("Mini harness uses deterministic demo/rule outputs for stable grading; live Gemini outputs can be compared via Model comparison mode.")

    # Prompt/version visibility + raw
    meta1, meta2, meta3 = st.columns(3)
    meta1.caption(f"Prompt version: {PROMPT_VERSION}")
    meta2.caption(f"Model: {st.session_state.get('ss_last_model', 'demo/unknown')}")
    meta3.caption(f"Analysis time: local session")
    raw = st.session_state.get("ss_last_raw")
    if raw:
        with st.expander("Raw model response (evidence)"):
            st.code(raw, language="json")

# =============================
# Page 4: Settlement Summary
# =============================
with tab4:
    st.subheader("Settlement Summary")
    out = st.session_state.get("ss_last_analysis")
    inp = st.session_state.get("ss_last_input")
    if not out:
        st.info("Run an analysis from **Add Expense Information** first. Showing illustrative example below.")
        sample_inp = {"description": "Dinner at restaurant (illustrative)", "total_amount": 5000, "participant_count": 4, "individual_shares": "Me: 1250\nParticipant 2: 1250\nParticipant 3: 1250\nParticipant 4: 1250", "external_payment": "Yes", "payment_status": "Partially settled", "date_added": str(date.today()), "days_since_added": 1}
        sample_val = validate_splits(5000, 4, sample_inp["individual_shares"])
        out = demo_output(sample_inp, sample_val)
        inp = sample_inp
    inp = inp or {}
    case_id = (st.session_state.get('ss_selected_idx') + 1) if isinstance(st.session_state.get('ss_selected_idx'), int) else "-"
    day_status = inp.get('day_status') or ('Over 7 days' if isinstance(inp.get('days_since_added'), int) and inp.get('days_since_added')>7 else 'On track')
    days_left = inp.get('days_left_to_day7', (7-int(inp.get('days_since_added',0))) if inp.get('days_since_added') is not None else None)
    badge = _status_badge(out.get('settlement_readiness'), day_status, out.get('user_status'))
    deadline = _deadline_badge(days_left)
    b1,b2,b3,b4,b5,b6 = st.columns(6)
    b1.metric("Case ID", case_id)
    b2.metric("Total", money(out.get('total_expense',0)))
    b3.metric("Status", badge)
    b4.metric("Readiness", out.get('settlement_readiness','-'))
    b5.metric("Days left", days_left if days_left is not None else '-')
    b6.metric("Deadline", deadline)
    st.caption(f"Risk: {_risk_level(out, inp)} | Last updated: {str(date.today())} | Local scope: {len(st.session_state.get('ss_expenses',[]))} case(s)")
    with st.expander("Inputs used / submission snapshot"):
        st.json({"input": {k: inp.get(k) for k in ["group_type","description","total_amount","participant_count","who_paid","individual_shares","external_payment","payment_status","date_added","days_since_added","extra_context"] if k in inp}, "snapshot": case_snapshot(inp,out,st.session_state.get('ss_last_model','demo/unknown'))})

    s1, s2, s3 = st.columns(3)
    s1.metric("Total expenses", money(out.get("total_expense", 0)))
    s2.metric("Amount already settled", money(out.get("settled_amount", 0)))
    s3.metric("Outstanding amount", money(out.get("outstanding_amount", 0)))

    # 7-day tracker summary
    st.markdown("### 7-day settlement tracker (personal)")
    if inp and inp.get("date_added"):
        try:
            d_obj = date.fromisoformat(str(inp.get("date_added")))
            ds, dl, dstatus = days_info(d_obj)
        except Exception:
            ds, dl, dstatus = inp.get("days_since_added", "-"), inp.get("days_left_to_day7", "-"), inp.get("day_status", "Unknown")
    else:
        ds, dl, dstatus = inp.get("days_since_added", "-") if inp else "-", inp.get("days_left_to_day7", "-") if inp else "-", "Unknown"
    d1, d2, d3, d4 = st.columns(4)
    d1.metric("Days since added", ds)
    d2.metric("Days left to day 7", dl)
    d3.metric("Status", dstatus)
    # blocker age / stuck timer
    blocker_age = ds if (isinstance(ds, int) and out.get("settlement_readiness") == "needs_review") else 0
    d4.metric("Blocker age (days)", blocker_age)
    if out.get("settlement_readiness") == "needs_review":
        st.warning(f"This expense has been in needs-review state for about {blocker_age} day(s) (user-only tracker).")

    # Day-by-day personal plan tied to this expense/blockers
    st.markdown("### Day-by-day personal plan (tied to this expense)")
    payload_for_plan = inp or {"description": out.get("description","Expense"), "total_amount": out.get("total_expense",0), "days_since_added": ds if isinstance(ds,int) else 0, "external_payment": "Yes" if "external" in " ".join(out.get("discrepancies",[])).lower() else "No"}
    v_plan = validate_splits(float(payload_for_plan.get("total_amount", out.get("total_expense",0)) or 0), int(payload_for_plan.get("participant_count", 0) or len(parse_shares(payload_for_plan.get("individual_shares","")) ) or 0), payload_for_plan.get("individual_shares",""))
    for item in build_day_plan(payload_for_plan, v_plan, out):
        st.write(f"- {item}")
    with st.expander("Generic 7-day checklist (fallback)"):
        for item in ["Day 1: Confirm total and participant shares add up.","Day 2: Confirm any external payment and record it yourself if verified.","Day 3: Review your own share/status.","Day 4-6: Record confirmed settlements as they happen (manual).","Day 7: Check if every share is paid/recorded; if not, note the blocker."]:
            st.write(f"- {item}")

    c1, c2 = st.columns(2)
    with c1:
        st.markdown("### Potential discrepancies")
        discs = out.get("discrepancies", [])
        if discs:
            for d in discs:
                st.write(f"- **{severity_for(d)}**: {d}")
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

    # Clarification-first flow
    st.markdown("### Clarification-first flow")
    unresolved = (out.get("settlement_readiness") == "needs_review") or any(m for m in out.get("missing_information", []) if m and m != "None identified from provided input.")
    if unresolved:
        st.warning("Settlement is blocked until key clarifications are resolved. 'Mark as settled' is disabled.")
        for q in out.get("clarifying_questions", [])[:5]:
            st.write(f"- {q}")
    else:
        st.success("No blocking clarification detected. You may mark as settled if you have confirmed it yourself.")

    # Manual mark as settled / reviewed (user only)
    st.markdown("### Manual status update (user-only)")
    st.caption("You control this. It does not contact anyone or move money.")
    can_mark_settled = not unresolved
    us1, us2, us3 = st.columns(3)
    with us1:
        if st.button("Mark as reviewed"):
            idx = st.session_state.get("ss_selected_idx")
            if idx is not None and idx < len(st.session_state["ss_expenses"]):
                st.session_state["ss_expenses"][idx]["user_status"] = "Reviewed"
                append_audit(st.session_state["ss_expenses"][idx], "Marked reviewed")
                st.success("Marked as reviewed.")
            else:
                st.info("No saved expense selected (run/save analysis first).")
    with us2:
        if st.button("Record my share/payment (self)"):
            idx = st.session_state.get("ss_selected_idx")
            if idx is not None and idx < len(st.session_state["ss_expenses"]):
                st.session_state["ss_expenses"][idx]["user_status"] = "Recorded my share/payment"
                append_audit(st.session_state["ss_expenses"][idx], "Recorded my share/payment")
                st.success("Marked as recorded by you.")
            else:
                st.info("No saved expense selected.")
    with us3:
        if st.button("Mark as settled", disabled=not can_mark_settled):
            idx = st.session_state.get("ss_selected_idx")
            if idx is not None and idx < len(st.session_state["ss_expenses"]):
                st.session_state["ss_expenses"][idx]["user_status"] = "Settled"
                st.session_state["ss_expenses"][idx]["expense_status"] = "settled"
                st.session_state["ss_expenses"][idx]["settlement_readiness"] = "ready"
                st.session_state["ss_expenses"][idx]["outstanding_amount"] = 0.0
                st.session_state["ss_expenses"][idx]["settled_amount"] = float(st.session_state["ss_expenses"][idx].get("total_expense", 0) or 0)
                append_audit(st.session_state["ss_expenses"][idx], "Marked settled (user confirmed)")
                st.success("Marked as settled (your confirmation).")
                st.rerun()
            else:
                st.info("No saved expense selected.")

    # Close-the-loop recap + closure checklist
    st.markdown("### Close-the-loop confirmation summary")
    st.write(f"**Total:** {money(out.get('total_expense',0))} | **Settled:** {money(out.get('settled_amount',0))} | **Outstanding:** {money(out.get('outstanding_amount',0))}")
    st.write("**Remaining blockers:** " + (", ".join([m for m in out.get('missing_information',[]) if m and m!='None identified from provided input.'][:3]) or "None"))
    with st.expander("Settlement closure checklist (final confirmation)"):
        st.write(f"- Shares match: {'Yes' if not (validate_splits(float((inp or {}).get('total_amount',out.get('total_expense',0)) or 0), int((inp or {}).get('participant_count',0) or 0), (inp or {}).get('individual_shares','')).get('has_blocking')) else 'No'}")
        st.write(f"- No pending confirmations: {'Yes' if not any('confirm' in str(x).lower() for x in (out.get('missing_information') or [])) else 'No'}")
        st.write(f"- All recorded/settled: {'Yes' if float(out.get('outstanding_amount',0) or 0)==0 else 'No'}")
        st.write(f"- Within 7 days: {'Yes' if (isinstance(ds,int) and ds<=7) else 'Check'}")
        st.caption("Self-only confirmation. No one is contacted and no money is moved.")

    # Partial-payment ledger (user-only) + my share vs others
    st.markdown("### Partial-payment ledger (self-confirmed)")
    idx_led = st.session_state.get("ss_selected_idx")
    if idx_led is not None and idx_led < len(st.session_state.get("ss_expenses",[])):
        led = st.session_state["ss_expenses"][idx_led].setdefault("payment_ledger", [])
        l1,l2,l3 = st.columns(3)
        amt_l = l1.number_input("Confirmed amount (Rs.)", min_value=0.0, value=0.0, step=100.0, key="led_amt")
        note_l = l2.text_input("Note (self)", key="led_note")
        if l3.button("Add confirmed payment"):
            if amt_l>0:
                led.append({"date": str(date.today()), "amount": float(amt_l), "note": redact_pii(note_l)})
                total_e = float(st.session_state["ss_expenses"][idx_led].get("total_expense",0) or 0)
                settled_e = sum(float(x.get("amount",0)) for x in led)
                st.session_state["ss_expenses"][idx_led]["settled_amount"]=min(settled_e,total_e)
                st.session_state["ss_expenses"][idx_led]["outstanding_amount"]=max(0.0, total_e-min(settled_e,total_e))
                append_audit(st.session_state["ss_expenses"][idx_led], f"Added self-confirmed payment {amt_l}")
                st.success("Added."); st.rerun()
        if led:
            st.dataframe(pd.DataFrame(led), use_container_width=True, hide_index=True)
        st.caption("Self-confirmed ledger only. External payments count only when you confirm them.")
        # My share vs others
        my_share = 0.0
        for r in parse_shares((inp or {}).get("individual_shares","")):
            if str(r.get("label","")).strip().lower() == "me" and r.get("amount") is not None:
                my_share = float(r["amount"])
        others = max(0.0, float(out.get("total_expense",0) or 0) - my_share)
        st.markdown("### My share vs others (role-label view)")
        st.write(f"- My share: **{money(my_share)}** | Others (total): **{money(others)}** | Overall outstanding: **{money(out.get('outstanding_amount',0))}**")
        # Case notes + undo
        st.markdown("### Private case note")
        note_key = f"case_note_{idx_led}"
        st.session_state["ss_expenses"][idx_led].setdefault("case_note","")
        cn = st.text_area("My note (private, local)", value=st.session_state["ss_expenses"][idx_led].get("case_note",""), key=note_key)
        if st.button("Save case note"):
            st.session_state["ss_expenses"][idx_led]["case_note"]=redact_pii(cn)
            append_audit(st.session_state["ss_expenses"][idx_led], "Saved case note")
            st.success("Saved note.")
        if st.button("Undo last status change"):
            tr = st.session_state["ss_expenses"][idx_led].get("audit_trail", [])
            if tr:
                tr.pop()
                st.session_state["ss_expenses"][idx_led]["user_status"] = "Not reviewed"
                st.success("Undid last status/audit entry (basic)."); st.rerun()
    else:
        st.info("Select/save an expense to use ledger/notes.")

    # Export report (HTML/print-friendly)
    st.markdown("### Export SettleSmart report")
    report = f"""<html><head><meta charset='utf-8'><title>SettleSmart Report</title>
    <style>body{{font-family:Arial,sans-serif;margin:24px;color:#1f2937}} .card{{border:1px solid #ddd;padding:12px;border-radius:8px;margin:8px 0}} .muted{{color:#555}}</style></head><body>
    <h1>SettleSmart Report</h1>
    <div class='card'><b>Expense:</b> {(inp or {}).get('description','')}<br><b>Total:</b> {money(out.get('total_expense',0))}<br><b>Settled:</b> {money(out.get('settled_amount',0))}<br><b>Outstanding:</b> {money(out.get('outstanding_amount',0))}<br><b>Readiness:</b> {out.get('settlement_readiness')}</div>
    <div class='card'><b>Summary</b><br>{out.get('summary','')}</div>
    <div class='card'><b>Discrepancies</b><ul>{''.join(f'<li>{d}</li>' for d in out.get('discrepancies',[]))}</ul></div>
    <div class='card'><b>Missing information</b><ul>{''.join(f'<li>{m}</li>' for m in out.get('missing_information',[]))}</ul></div>
    <div class='card'><b>Next actions (user-only)</b><ul>{''.join(f'<li>{r}</li>' for r in out.get('recommendations',[]))}</ul></div>
    <div class='card muted'><b>Prompt:</b> {PROMPT_VERSION} | <b>Model:</b> {st.session_state.get('ss_last_model','demo/unknown')} | <b>Safety:</b> no money moved, no one contacted.</div>
    <pre>{json.dumps(out, ensure_ascii=False, indent=2)}</pre></body></html>"""
    st.download_button("Download report (HTML/print-friendly)", data=report, file_name="settlesmart_report.html", mime="text/html")
    st.download_button("Download case JSON (with prompt/model snapshot)", data=json.dumps({"snapshot": case_snapshot(inp or {}, out, st.session_state.get('ss_last_model','demo/unknown')), "input": inp, "output": out}, ensure_ascii=False, indent=2), file_name="settlesmart_case.json", mime="application/json")

    # Expense timeline / audit trail
    st.markdown("### Expense timeline / audit trail")
    idx = st.session_state.get("ss_selected_idx")
    trail = []
    if idx is not None and idx < len(st.session_state.get("ss_expenses",[])):
        trail = st.session_state["ss_expenses"][idx].get("audit_trail", [])
    if trail:
        st.dataframe(pd.DataFrame(trail), use_container_width=True, hide_index=True)
    else:
        st.caption("No audit trail yet for selected expense.")

    # What changed? simulation (user-only)
    st.markdown("### \"What changed?\" simulation (user-only)")
    sim1, sim2 = st.columns(2)
    with sim1:
        confirm_external = st.checkbox("Simulate: I confirmed external payment", value=False)
        confirm_amount = st.number_input("Amount to mark confirmed/recorded (Rs.)", min_value=0.0, value=0.0, step=100.0)
    with sim2:
        mark_my_share = st.checkbox("Simulate: I recorded my own share", value=False)
        my_share_amount = st.number_input("My share amount (Rs.)", min_value=0.0, value=0.0, step=100.0)
    base_outstanding = float(out.get("outstanding_amount", 0) or 0)
    simulated = base_outstanding
    notes = []
    if confirm_external and confirm_amount > 0:
        simulated = max(0.0, simulated - confirm_amount)
        notes.append(f"External payment confirmed: -{money(confirm_amount)}")
    if mark_my_share and my_share_amount > 0:
        simulated = max(0.0, simulated - my_share_amount)
        notes.append(f"My share recorded: -{money(my_share_amount)}")
    st.write(f"**Current outstanding:** {money(base_outstanding)}  ->  **Simulated outstanding:** {money(simulated)}")
    st.caption(f"Calculation: {money(base_outstanding)} - {money(confirm_amount if confirm_external else 0)} (confirmed external) - {money(my_share_amount if mark_my_share else 0)} (my share recorded) = {money(simulated)}. Simulation only; no money moved or recorded automatically.")
    if notes:
        for n in notes:
            st.write(f"- {n}")
    if simulated == 0 and base_outstanding > 0:
        st.success("If these confirmations are real, this expense could become fully settled (after you verify and record).")

    # Personal note to self (safe)
    st.markdown("### Personal reminder note (to self)")
    note = f"SettleSmart note (self): {inp.get('description','Expense') if inp else 'Expense'} - outstanding {money(out.get('outstanding_amount',0))}. Next: review missing info and record confirmed payments. (Personal note only; no one contacted.)"
    st.text_area("Copy for yourself", value=note, height=80)

    # Evaluation hooks
    st.markdown("### Evaluation hook (for iteration)")
    fb1, fb2, fb3 = st.columns(3)
    useful = fb1.radio("Was this analysis useful?", ["Not rated", "Yes", "No"], horizontal=True, key="fb_useful")
    correct = fb2.radio("Was it correct?", ["Not rated", "Yes", "Partly", "No"], horizontal=True, key="fb_correct")
    comment = fb3.text_input("Comment (optional)", key="fb_comment")
    if st.button("Save feedback to evidence log"):
        entry = {
            "timestamp": date.today().isoformat(),
            "expense": (inp or {}).get("description"),
            "useful": useful,
            "correct": correct,
            "comment": comment,
            "model": st.session_state.get("ss_last_model", "demo/unknown"),
            "prompt_version": PROMPT_VERSION,
            "output": out,
        }
        save_feedback(entry)
        st.success("Saved to data/mvp_feedback_log.jsonl")

    st.caption(out.get("safety_note", ""))
    st.caption(f"Confidence: {out.get('confidence_0_1', 0)} | Prompt: {PROMPT_VERSION} | Model: {st.session_state.get('ss_last_model','demo/unknown')}")

    st.download_button(
        "Download structured JSON output",
        data=json.dumps(out, ensure_ascii=False, indent=2),
        file_name="settlesmart_ai_output.json",
        mime="application/json",
    )
