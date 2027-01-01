import base64
from pathlib import Path

import pandas as pd
import streamlit as st

_icon = Path(__file__).resolve().parents[1] / "assets" / "User Testing Feedback Infographic.png"
if _icon.exists():
    _b64 = base64.b64encode(_icon.read_bytes()).decode()
    st.markdown(
        f"""
<div style="display:flex;align-items:center;gap:10px;margin-bottom:0;">
  <img src="data:image/png;base64,{_b64}" alt="User Testing icon" style="width:56px;height:56px;object-fit:contain;" />
  <h1 style="color:#1CC29F;margin:0;">Settle Smart User Testing</h1>
</div>
""",
        unsafe_allow_html=True,
    )
else:
    st.markdown('<h1 style="color:#1CC29F;margin-bottom:0;">Settle Smart User Testing</h1>', unsafe_allow_html=True)
st.caption("Test Settle Smart with at least 3 target-segment users on a real shared-expense task.")

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:6px;">ℹ️ What this page is for</div>
  <div style="color:#35524B;font-size:13px;line-height:1.7;">Validate whether <b>Settle Smart</b> helps a real user understand a shared expense, trust the split, and choose a clear next step - without using reminders, incentives, or payment-flow changes.</div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">🧪 Test plan (&gt;= 3 users from target segment)</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">A lightweight moderated test plan for validating Settle Smart with real users.</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

_plan = [
    ("👤 Who", "At least 3 users from your chosen segment; include both fast settlers and slow settlers where possible."),
    ("📝 Task", "Use Settle Smart on a real shared expense from the last 3 months (anonymized)."),
    ("🧪 Method", "Moderated usability test (10-15 min) + short follow-up questions."),
    ("🎯 Success criteria", "User understands balance, trusts/flags issues, and identifies a personal next action."),
    ("🔒 Privacy", "No UPI IDs, bank details, payment screenshots, phone numbers, or group-member names."),
]
_cards = "".join([
    f"""<div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px 16px;">
  <div style="color:#127A63;font-size:11px;font-weight:800;letter-spacing:0.04em;text-transform:uppercase;margin-bottom:6px;">{t}</div>
  <div style="color:#35524B;font-size:13px;line-height:1.7;">{d}</div>
</div>""" for t,d in _plan
])
st.markdown(f"""<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;">{_cards}</div>""", unsafe_allow_html=True)

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">🎯 Test objectives</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">What we need to learn from each moderated session.</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

_objectives = [
    ("✍️ Input clarity", "Can users enter a real expense without confusion?"),
    ("💡 Understanding", "Do users understand the AI summary/breakdown?"),
    ("🔍 Trust & verification", "Do users trust the output, or can they spot what feels wrong?"),
    ("🧭 Next-step decision", "Does the MVP help them decide a personal next step?"),
    ("📅 7-day relevance", "Does this feel useful for settling/recording within 7 days?"),
]
_cards = "".join([
    f"""<div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px 16px;">
  <div style="color:#127A63;font-size:11px;font-weight:800;letter-spacing:0.04em;text-transform:uppercase;margin-bottom:6px;">{t}</div>
  <div style="color:#35524B;font-size:13px;line-height:1.7;">{d}</div>
</div>""" for t,d in _objectives
])
st.markdown(f"""<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;">{_cards}</div>""", unsafe_allow_html=True)

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">🕒 Session structure (10-15 min)</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">A simple moderated flow to keep sessions consistent across participants.</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

_steps = [
    ("1", "Intro (1 min)", "Explain goal and get consent to take anonymized notes."),
    ("2", "Context (2 min)", "Ask for a recent real shared-expense scenario (anonymized)."),
    ("3", "Task (5-8 min)", "User uses Settle Smart while thinking aloud."),
    ("4", "Follow-up (3-4 min)", "Trust, clarity, next step, and 7-day settlement relevance."),
    ("5", "Wrap-up (1 min)", "Capture top confusion and one improvement suggestion."),
]
_items = "".join([
    f"""<div style="display:flex;gap:14px;padding:14px 16px;border-bottom:1px solid #E7F2EE;align-items:flex-start;">
  <div style="min-width:34px;height:34px;border-radius:999px;background:#1CC29F;color:#FFFFFF;display:flex;align-items:center;justify-content:center;font-size:13px;font-weight:800;flex:0 0 34px;">{n}</div>
  <div>
    <div style="color:#163B33;font-size:13px;font-weight:800;margin-bottom:4px;">{title}</div>
    <div style="color:#35524B;font-size:12px;line-height:1.7;">{desc}</div>
  </div>
</div>""" for n,title,desc in _steps
])
st.markdown(f"""<div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:14px;overflow:hidden;box-shadow:0 1px 2px rgba(16,24,40,0.03);">{_items}</div>""", unsafe_allow_html=True)

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">☑️ Moderator checklist</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">Guardrails for running sessions consistently and safely.</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

_checks = [
    "Remind user not to share PII/payment details.",
    "Do not lead the user; observe first.",
    "Note exact confusion moments and quotes (anonymized).",
    "Ask \"what would you do next?\" before suggesting anything.",
    "Record whether the issue is AI quality, UX clarity, or missing information.",
]
_items = "".join([
    f"""<div style="display:flex;gap:10px;align-items:flex-start;padding:10px 0;border-bottom:1px solid #E7F2EE;">
  <div style="width:20px;height:20px;border-radius:999px;background:#EAF8F3;border:1px solid #BFE8D8;color:#127A63;display:flex;align-items:center;justify-content:center;font-size:11px;font-weight:800;flex:0 0 20px;">✓</div>
  <div style="color:#35524B;font-size:13px;line-height:1.7;">{c}</div>
</div>""" for c in _checks
])
st.markdown(f"""<div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:6px 14px;">{_items}</div>""", unsafe_allow_html=True)

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">📏 What to measure</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">Signals to capture in every session (task outcome + user understanding + trust).</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

_metrics = [
    ("✅ Task success", "Completed / partial / failed."),
    ("⏱️ Time taken", "Minutes to complete the task."),
    ("🧠 Comprehension", "User can explain who owes what and why."),
    ("⚖️ Trust / calibration", "User accepts correct output and flags unclear/wrong output."),
    ("🧭 Action clarity", "User can state their next step."),
    ("🙂 Comfort", "Feels helpful vs awkward/risky/confusing."),
]
_cards = "".join([
    f"""<div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px 16px;">
  <div style="color:#127A63;font-size:11px;font-weight:800;letter-spacing:0.04em;text-transform:uppercase;margin-bottom:6px;">{t}</div>
  <div style="color:#35524B;font-size:13px;line-height:1.7;">{d}</div>
</div>""" for t,d in _metrics
])
st.markdown(f"""<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;">{_cards}</div>""", unsafe_allow_html=True)

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">🚦 Success / partial / fail criteria</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">How to classify each session outcome consistently.</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

_criteria = [
    ("Success", "#EAF8F1", "#BFE8D2", "#1E8E5A", "User completes the task, understands the output, and states a clear next step."),
    ("Partial", "#FFF8E8", "#F2DEA8", "#B7791F", "User completes the task but has confusion or low trust in part of the output."),
    ("Fail", "#FDECEC", "#F2CACA", "#C44B4B", "User cannot complete the task or misunderstands who owes what / what to do next."),
]
_cards = "".join([
    f"""<div style="background:{bg};border:1px solid {border};border-radius:12px;padding:14px 16px;">
  <div style="color:{color};font-size:13px;font-weight:800;margin-bottom:6px;">{label}</div>
  <div style="color:#35524B;font-size:13px;line-height:1.7;">{desc}</div>
</div>""" for label,bg,border,color,desc in _criteria
])
st.markdown(f"""<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;">{_cards}</div>""", unsafe_allow_html=True)

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">📊 Survey-informed test focus (real responses, n=11)</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">Source: anonymized Google Form survey (Dec 2026). Used to prioritize what to test; not a substitute for usability testing.</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

_focus = [
    ("Recording / confirmation clarity", "6/11 reported paying outside the app but forgetting to update.", "Test whether Settle Smart makes it easy to record or confirm what happened next."),
    ("Balance / split understanding", "5/11 reported confusion/disagreement at least sometimes/frequently.", "Test whether the summary and breakdown reduce confusion about who owes what."),
    ("Trust in displayed balance", "Confidence was mixed (5/5: 6, 4/5: 2, 3/5: 3).", "Test whether users trust the output and can flag what feels unclear or wrong."),
    ("Delayed-settlement scenarios", "4/11 reported settling in 8-15 days (outside 7-day window).", "Test scenarios where closure is delayed and see if the MVP supports a clear next step."),
    ("Real contexts", "Friends/flatmates/travel/office scenarios; Splitwise + manual trackers.", "Include both Splitwise users and non-app/manual trackers in realistic contexts."),
]
_cards = "".join([
    f"""<div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px 16px;">
  <div style="color:#127A63;font-size:11px;font-weight:800;letter-spacing:0.04em;text-transform:uppercase;margin-bottom:6px;">{t}</div>
  <div style="color:#163B33;font-size:13px;font-weight:700;line-height:1.5;margin-bottom:6px;">{signal}</div>
  <div style="color:#35524B;font-size:12px;line-height:1.7;">{why}</div>
</div>""" for t,signal,why in _focus
])
st.markdown(f"""<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;">{_cards}</div>""", unsafe_allow_html=True)

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">📜 Task script</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">Prompts to guide the moderated task without leading the user.</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

_script = [
    "Think of a real shared expense from the last 3 months (trip/flat/office etc.).",
    "Enter the details into Settle Smart (use role labels like Me/Friend A).",
    "Read the output and tell me what you think it says.",
    "What would you do next? Would this help you settle within 7 days?",
    "What felt confusing, unhelpful, or risky?",
]
_items = "".join([
    f"""<div style="display:flex;gap:14px;padding:14px 16px;border-bottom:1px solid #E7F2EE;align-items:flex-start;">
  <div style="min-width:34px;height:34px;border-radius:999px;background:#1CC29F;color:#FFFFFF;display:flex;align-items:center;justify-content:center;font-size:13px;font-weight:800;flex:0 0 34px;">{i}</div>
  <div style="color:#35524B;font-size:13px;line-height:1.7;">"{s}"</div>
</div>""" for i,s in enumerate(_script, start=1)
])
st.markdown(f"""<div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:14px;overflow:hidden;box-shadow:0 1px 2px rgba(16,24,40,0.03);">{_items}</div>""", unsafe_allow_html=True)

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">❓ Follow-up questions</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">Questions to capture trust, usefulness, and what needs improvement.</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

_questions = [
    "What part of the output was most useful?",
    "What did you not trust? Why?",
    "Was anything missing that you needed before settling?",
    "Would you use this for a real trip/flatmate/office expense?",
    "If this was paid outside the app (UPI/cash), would this help you record/confirm it?",
]
_items = "".join([
    f"""<div style="display:flex;gap:10px;align-items:flex-start;padding:10px 0;border-bottom:1px solid #E7F2EE;">
  <div style="min-width:22px;height:22px;border-radius:999px;background:#EAF8F3;border:1px solid #BFE8D8;color:#127A63;display:flex;align-items:center;justify-content:center;font-size:11px;font-weight:800;flex:0 0 22px;">{i}</div>
  <div style="color:#35524B;font-size:13px;line-height:1.7;">{q}</div>
</div>""" for i,q in enumerate(_questions, start=1)
])
st.markdown(f"""<div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:6px 14px;">{_items}</div>""", unsafe_allow_html=True)

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">🏷️ Issue severity tags (for notes)</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">Use consistent severity labels when logging usability issues.</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

_sev = [
    ("High", "#FDECEC", "#F2CACA", "#C44B4B", "Wrong/misleading money understanding, trust-breaking AI output, or PII risk."),
    ("Medium", "#FFF8E8", "#F2DEA8", "#B7791F", "Confusing copy/UI, unclear next step, or extra effort."),
    ("Low", "#EEF5FF", "#D6E5F8", "#3A6EA5", "Cosmetic/layout/copy polish."),
]
_cards = "".join([
    f"""<div style="background:{bg};border:1px solid {border};border-radius:12px;padding:14px 16px;">
  <div style="display:inline-block;padding:3px 10px;border-radius:999px;background:{border};color:{color};font-size:11px;font-weight:800;margin-bottom:8px;">{label}</div>
  <div style="color:#35524B;font-size:13px;line-height:1.7;">{desc}</div>
</div>""" for label,bg,border,color,desc in _sev
])
st.markdown(f"""<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;">{_cards}</div>""", unsafe_allow_html=True)

def _clean_text(v):
    s = str(v) if v is not None else ""
    repl = {
        "\u2013": "-", "\u2014": "-", "\u2018": "'", "\u2019": "'",
        "\u201c": '"', "\u201d": '"', "\xa0": " ",
    }
    for a,b in repl.items():
        s = s.replace(a,b)
    # handle U+FFFD mojibake from CSV (used for dash and quotes)
    import re as _re
    s = _re.sub(r'(\d)\ufffd(\d)', r'\1-\2', s)          # 3-5
    s = _re.sub(r'\s\ufffd\s', ' - ', s)                 # word - word
    s = _re.sub(r'(^|[\s\(])\ufffd', r'\1"', s)          # opening quote
    s = _re.sub(r'\ufffd([\s\.,\)\!]*)$', r'"\1', s)     # closing quote at end
    s = s.replace('\ufffd', '-')                          # fallback
    return s.strip()

_default_csv = Path(__file__).resolve().parents[1] / "data" / "Settle_Smart_Illustrative_User_Testing.csv"
if _default_csv.exists():
    _src = pd.read_csv(_default_csv).fillna("")
    _src.columns = [str(c).strip() for c in _src.columns]
    _col_map = {
        "User": "user",
        "Context": "context",
        "Task success": "task_success",
        "Time taken": "time_taken",
        "Confusion points": "confusion_points",
        "Quotes (anonymized)": "quotes",
        "What changed / next action": "what_changed",
    }
    _src = _src.rename(columns=_col_map)
    for c in ["user","context","task_success","time_taken","confusion_points","quotes","what_changed"]:
        if c not in _src.columns:
            _src[c] = ""
        _src[c] = _src[c].map(_clean_text)
    template = _src[["user","context","task_success","time_taken","confusion_points","quotes","what_changed"]].copy()
else:
    template = pd.DataFrame([
        {"user": "User 1", "context": "trip / slow settler / 4 people", "task_success": "", "time_taken": "", "confusion_points": "", "quotes": "", "what_changed": ""},
        {"user": "User 2", "context": "flatmates / fast settler / 3 people", "task_success": "", "time_taken": "", "confusion_points": "", "quotes": "", "what_changed": ""},
        {"user": "User 3", "context": "trip / slow settler / 6 people", "task_success": "", "time_taken": "", "confusion_points": "", "quotes": "", "what_changed": ""},
    ])

if "testing_table" not in st.session_state:
    st.session_state["testing_table"] = template

def _obs_table_html(df: pd.DataFrame) -> str:
    if df is None or df.empty:
        return "<div style='color:#5F7C76;font-size:13px;'>No observations added yet.</div>"
    headers = ["User", "Context", "Task success", "Time taken", "Confusion points", "Quotes (anonymized)", "What changed / next action"]
    cols = ["user", "context", "task_success", "time_taken", "confusion_points", "quotes", "what_changed"]
    rows_html = []
    for _, r in df.fillna("").iterrows():
        tds = []
        for c in cols:
            val = str(r.get(c, "")).strip()
            safe = val.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            if c == "task_success":
                colors = {
                    "success": ("#EAF8F1", "#1E8E5A", "#BFE8D2"),
                    "partial": ("#FFF8E8", "#B7791F", "#F2DEA8"),
                    "fail": ("#FDECEC", "#C44B4B", "#F2CACA"),
                }
                bg, fg, bd = colors.get(val.lower(), ("#F7FCFA", "#5F7C76", "#D7EFE7"))
                label = safe if safe else "—"
                cell = f"<span style='display:inline-block;background:{bg};color:{fg};border:1px solid {bd};border-radius:999px;padding:3px 10px;font-weight:800;font-size:12px;white-space:nowrap;'>{label}</span>"
            elif c == "user":
                cell = f"<span style='color:#163B33;font-size:12px;font-weight:700;line-height:1.6;'>{safe or '—'}</span>"
            elif c == "time_taken":
                cell = f"<span style='color:#163B33;font-size:12px;line-height:1.6;white-space:nowrap;'>{safe or '—'}</span>"
            else:
                cell = f"<span style='color:#163B33;font-size:12px;line-height:1.6;'>{safe or '—'}</span>"
            tds.append(f"<td style='padding:12px 10px;border-bottom:1px solid #E7F2EE;vertical-align:top;'>{cell}</td>")
        rows_html.append("<tr>" + "".join(tds) + "</tr>")
    head = "".join([f"<th style='text-align:left;padding:10px 10px;border-bottom:2px solid #D7EFE7;color:#127A63;font-size:11px;letter-spacing:0.3px;text-transform:uppercase;'>{h}</th>" for h in headers])
    return f"""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);overflow:hidden;margin:8px 0 10px 0;">
  <div style="padding:12px 14px;border-bottom:1px solid #EAF3F0;background:linear-gradient(180deg,#F7FCFA 0%,#FFFFFF 100%);">
    <div style="font-size:13px;font-weight:800;color:#163B33;">Observation table</div>
    <div style="font-size:11px;color:#5F7C76;margin-top:3px;">Log session outcomes, confusion points, quotes, and changes. Anonymized notes only.</div>
  </div>
  <div style="overflow-x:auto;">
    <table style="width:100%;border-collapse:collapse;min-width:980px;">
      <thead><tr style="background:#F7FCFA;">{head}</tr></thead>
      <tbody>{''.join(rows_html)}</tbody>
    </table>
  </div>
</div>
"""

st.markdown(_obs_table_html(st.session_state["testing_table"]), unsafe_allow_html=True)

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">🧠 Synthesis template</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">Synthesized from the observation table above (illustrative session notes).</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

_synth = [
    ("What worked well", "Users could generally understand the pending amount and settlement summary. User 2 (flatmates/fast settler, 3 people) completed the task successfully and found the summary useful. Users also tried to identify what action was needed next (confirm payment / understand who still owes)."),
    ("Top confusion points (by severity)", "Medium: external payment confirmation step was unclear (User 1 could see pending amount but not which payment needed confirmation). Medium: status labels were ambiguous ('Reviewed' vs 'Settled') (User 2). Medium/High: participant-wise payment status matrix was hard to interpret in a 6-person trip scenario (User 3 could not clearly see who paid vs pending)."),
    ("Trust issues / wrong or unclear AI outputs", "No clear wrong-amount AI output was reported in these illustrative notes. The main trust/clarity issues were UI/state clarity: confirmation status, settlement labels, and participant-level payment visibility. Users hesitated when they could not map the output to a concrete next action."),
    ("Did users identify a clear next step?", "Partially. User 2 identified the next step successfully. User 1 and User 3 identified the issue (pending amount/discrepancy) but needed help understanding the exact next confirmation/action. Overall: 1/3 clear next step, 2/3 partial."),
    ("Evidence related to 7-day settlement", "Directional/illustrative signal: clearer confirmation and participant-status visibility could help reduce delay caused by confusion. But 2/3 sessions were only partially successful, suggesting the current flow may still slow closure/recording within 7 days for slower-settler/trip cases."),
    ("Changes for next iteration (priority order)", "1) Make external payment confirmation step more prominent and explain why it is required (High impact). 2) Improve participant-wise payment visibility and highlight pending confirmations, especially for larger trip groups (High impact). 3) Clarify labels and distinguish Reviewed, Payment Recorded, and Settled (Medium impact, quick copy/UI fix)."),
]
_items = "".join([
    f"""<div style="padding:12px 0;border-bottom:1px solid #E7F2EE;">
  <div style="color:#163B33;font-size:13px;font-weight:800;margin-bottom:4px;">{t}</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.7;">{d}</div>
</div>""" for t,d in _synth
])
st.markdown(f"""<div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:4px 14px;">{_items}</div>""", unsafe_allow_html=True)

st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">What we learned / next iteration</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">Capture key learnings and the next changes to make after testing.</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

st.markdown("""
<style>
.st-key-testing_learnings [data-testid="stTextAreaRootElement"],
.st-key-testing_next_iteration [data-testid="stTextAreaRootElement"] { border:1px solid #1CC29F !important; border-radius:10px !important; box-shadow:none !important; background:transparent !important; }
.st-key-testing_learnings [data-testid="stTextAreaRootElement"] textarea,
.st-key-testing_next_iteration [data-testid="stTextAreaRootElement"] textarea { color:#163B33 !important; -webkit-text-fill-color:#163B33 !important; background:transparent !important; border:none !important; }
.st-key-save_testing_notes button, .st-key-clear_testing_notes button, .st-key-reset_testing_notes button { background:#1CC29F !important; color:#FFFFFF !important; border:1px solid #1CC29F !important; border-radius:10px !important; font-weight:700 !important; }
.st-key-save_testing_notes button:hover, .st-key-clear_testing_notes button:hover, .st-key-reset_testing_notes button:hover { background:#17B08F !important; border-color:#17B08F !important; color:#FFFFFF !important; }
</style>
""", unsafe_allow_html=True)

_notes = st.session_state.get("testing_notes", {})
if "testing_learnings" not in st.session_state:
    st.session_state["testing_learnings"] = _notes.get("learnings", "")
if "testing_next_iteration" not in st.session_state:
    st.session_state["testing_next_iteration"] = _notes.get("next_iteration", "")

def _note_label(title, desc):
    st.markdown(f"""<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:12px;padding:10px 14px 2px 14px;margin:2px 0 0 0;">
<div style="color:#127A63;font-size:13px;font-weight:800;margin-bottom:2px;">{title}</div>
<div style="color:#5F7C76;font-size:12px;line-height:1.6;">{desc}</div>
</div>""", unsafe_allow_html=True)
    st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

_note_label("What we learned", "Key observations from the sessions (what worked, what confused users, trust issues).")
learnings = st.text_area("What we learned", height=140, key="testing_learnings", label_visibility="collapsed")
_note_label("What we would change in next iteration", "Prioritized changes for the next MVP iteration.")
next_iter = st.text_area("What we would change in next iteration", height=140, key="testing_next_iteration", label_visibility="collapsed")

def _reset_testing_notes_defaults():
    st.session_state["testing_learnings"] = ""
    st.session_state["testing_next_iteration"] = ""

col_save, col_clear, col_reset, _ = st.columns([1, 1, 1, 3])
with col_save:
    save_notes_clicked = st.button("Save testing notes", key="save_testing_notes", use_container_width=True)
with col_clear:
    clear_notes_clicked = st.button("Clear Save testing notes", key="clear_testing_notes", use_container_width=True)
with col_reset:
    st.button("Reset Save testing notes", key="reset_testing_notes", use_container_width=True, on_click=_reset_testing_notes_defaults)

if save_notes_clicked:
    from datetime import datetime
    st.session_state["testing_notes"] = {
        "learnings": learnings,
        "next_iteration": next_iter,
        "saved_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    st.session_state["show_saved_testing_notes"] = True
    st.success("Saved.")
if clear_notes_clicked:
    st.session_state.pop("testing_notes", None)
    st.session_state["show_saved_testing_notes"] = False
    st.rerun()

if st.session_state.get("show_saved_testing_notes"):
    st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)
    st.markdown("""
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px 4px 16px;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin-top:6px;">
  <div style="color:#127A63;font-size:14px;font-weight:800;margin-bottom:2px;">Saved testing notes (current session)</div>
  <div style="color:#5F7C76;font-size:12px;line-height:1.6;margin-bottom:6px;">Shows the latest notes saved in this Streamlit session.</div>
</div>
""", unsafe_allow_html=True)
    st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

    _saved_notes = st.session_state.get("testing_notes")
    if _saved_notes:
        def _esc(v):
            return str(v).replace("&","&amp;").replace("<","&lt;").replace(">","&gt;").replace('"',"&quot;")
        _l = _esc(str(_saved_notes.get("learnings", "")).strip() or "—")
        _n = _esc(str(_saved_notes.get("next_iteration", "")).strip() or "—")
        _saved_at = _esc(str(_saved_notes.get("saved_at", "")).strip() or "—")
        st.markdown(
            f"""
<div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:12px 14px;margin-bottom:12px;">
  <div style="color:#5F7C76;font-size:11px;font-weight:800;letter-spacing:0.04em;text-transform:uppercase;margin-bottom:4px;">Last saved</div>
  <div style="color:#163B33;font-size:13px;font-weight:600;line-height:1.6;">{_saved_at}</div>
</div>
""",
            unsafe_allow_html=True,
        )
        st.markdown(
            f"""
    <div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;">
      <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px 16px;">
        <div style="color:#5F7C76;font-size:11px;font-weight:800;letter-spacing:0.04em;text-transform:uppercase;margin-bottom:6px;">What we learned</div>
        <div style="color:#35524B;font-size:13px;line-height:1.7;white-space:pre-wrap;">{_l}</div>
      </div>
      <div style="background:#F8FCFB;border:1px solid #DCEFEB;border-radius:12px;padding:14px 16px;">
        <div style="color:#5F7C76;font-size:11px;font-weight:800;letter-spacing:0.04em;text-transform:uppercase;margin-bottom:6px;">What we would change in next iteration</div>
        <div style="color:#35524B;font-size:13px;line-height:1.7;white-space:pre-wrap;">{_n}</div>
      </div>
    </div>
    """,
            unsafe_allow_html=True,
        )
        import json as _json
        import base64 as _b64
        _notes_df = pd.DataFrame([{
            "saved_at": str(_saved_notes.get("saved_at", "")),
            "learnings": str(_saved_notes.get("learnings", "")),
            "next_iteration": str(_saved_notes.get("next_iteration", "")),
        }])
        notes_csv = _notes_df.to_csv(index=False).encode("utf-8")
        notes_json = _json.dumps(_saved_notes, ensure_ascii=False, indent=2).encode("utf-8")
        csv_b64 = _b64.b64encode(notes_csv).decode()
        json_b64 = _b64.b64encode(notes_json).decode()
        st.markdown(f"""
    <div style="display:flex;gap:10px;flex-wrap:wrap;margin:10px 0 6px 0;">
      <a download="saved_testing_notes_current_session.csv" href="data:text/csv;base64,{csv_b64}" style="text-decoration:none;">
        <div style="display:inline-flex;align-items:center;gap:10px;background:#FFFFFF;color:#127A63;border:1px solid #BFE3D5;border-radius:10px;padding:10px 14px;font-size:13px;font-weight:700;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin:2px 0 10px 0;">
          <span style="display:inline-flex;align-items:center;justify-content:center;width:20px;height:20px;border-radius:6px;background:#EAF9F3;color:#127A63;font-size:12px;">&#8681;</span>
          <span>Download Saved testing notes (current session) CSV</span>
          <span style="color:#5F7C76;font-size:11px;font-weight:600;">(.csv)</span>
        </div>
      </a>
      <a download="saved_testing_notes_current_session.json" href="data:application/json;base64,{json_b64}" style="text-decoration:none;">
        <div style="display:inline-flex;align-items:center;gap:10px;background:#FFFFFF;color:#127A63;border:1px solid #BFE3D5;border-radius:10px;padding:10px 14px;font-size:13px;font-weight:700;box-shadow:0 1px 2px rgba(16,24,40,0.04);margin:2px 0 10px 0;">
          <span style="display:inline-flex;align-items:center;justify-content:center;width:20px;height:20px;border-radius:6px;background:#EAF9F3;color:#127A63;font-size:12px;">&#8681;</span>
          <span>Download Saved testing notes (current session) JSON</span>
          <span style="color:#5F7C76;font-size:11px;font-weight:600;">(.json)</span>
        </div>
      </a>
    </div>
    """, unsafe_allow_html=True)
    else:
        st.markdown(
            """
    <div style="background:#F8FCFB;border:1px dashed #D7EFE7;border-radius:12px;padding:14px 16px;color:#5F7C76;font-size:13px;line-height:1.7;">
      No testing notes saved yet. Add notes above and click <b>Save testing notes</b>.
    </div>
    """,
            unsafe_allow_html=True,
        )
