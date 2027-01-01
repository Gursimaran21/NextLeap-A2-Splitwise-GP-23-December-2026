import base64
import html
import json
import re
from datetime import datetime, timedelta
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
st.markdown(
    "<div style='color:#5f6b7a;font-size:0.9rem;margin-top:-2px;margin-bottom:0.25rem;'>Helps a user understand shared-expense settlement status and what needs review. No money movement, no reminders, no contacting anyone.</div>",
    unsafe_allow_html=True,
)

st.markdown('''
<style>
/* Global dropdown option styling (BaseWeb portal) */
div[data-baseweb="popover"], div[data-baseweb="popover"] > div,
div[data-baseweb="popover"] [role="listbox"],
div[data-baseweb="menu"], div[data-baseweb="menu"] ul, ul[role="listbox"] {
  border:1px solid #1CC29F !important;
  border-radius:8px !important;
}
div[data-baseweb="popover"] * { border-color:#1CC29F !important; }
div[data-baseweb="popover"] li,
div[data-baseweb="popover"] li *,
div[data-baseweb="menu"] li,
div[data-baseweb="menu"] li *,
ul[role="listbox"] li,
ul[role="listbox"] li *,
li[role="option"],
li[role="option"] *,
div[role="option"],
div[role="option"] * {
  color:#1CC29F !important;
  -webkit-text-fill-color:#1CC29F !important;
}
div[data-baseweb="popover"] li:hover,
div[data-baseweb="popover"] li:hover *,
div[data-baseweb="menu"] li:hover,
div[data-baseweb="menu"] li:hover *,
ul[role="listbox"] li:hover,
ul[role="listbox"] li:hover *,
li[role="option"]:hover,
li[role="option"]:hover *,
li[role="option"][aria-selected="true"],
li[role="option"][aria-selected="true"] * {
  background-color:#E8F8F2 !important;
  color:#1CC29F !important;
  -webkit-text-fill-color:#1CC29F !important;
}
</style>
''', unsafe_allow_html=True)

# Interactive prototype (standalone HTML)
_proto_path = Path(__file__).resolve().parents[1] / "assets" / "settle_smart_prototype.html"
if _proto_path.exists():
    components.html(_proto_path.read_text(encoding="utf-8"), height=900, scrolling=True)
else:
    st.warning("Prototype file not found: assets/settle_smart_prototype.html")

components.html("""
<script>
(function(){
  function run(doc){
    try{
      const id = 'settlesmart-dropdown-style';
      const existing = doc.getElementById(id);
      if (existing) existing.remove();
      const style = doc.createElement('style');
      style.id = id;
      style.textContent = `
        ul[role="listbox"], div[role="listbox"], div[data-baseweb="menu"], div[data-baseweb="popover"] > div {
          border: 1px solid #1CC29F !important;
          border-radius: 8px !important;
          background: #FFFFFF !important;
        }
        li[role="option"], li[role="option"] *, div[role="option"], div[role="option"] * {
          color: #1CC29F !important;
          -webkit-text-fill-color: #1CC29F !important;
        }
        li[role="option"][aria-selected="true"], li[role="option"][aria-selected="true"] *,
        div[role="option"][aria-selected="true"], div[role="option"][aria-selected="true"] * {
          background-color: #E8F8F2 !important;
        }
      `;
      doc.head.appendChild(style);

      function clearDefaultOptionBg(){
        doc.querySelectorAll('li[role="option"], div[role="option"]').forEach(o=>{
          if(!o.matches(':hover')){
            o.style.setProperty('background-color','#FFFFFF','important');
            o.style.setProperty('color','#1CC29F','important');
            o.querySelectorAll('*').forEach(c=>{ c.style.setProperty('background-color','transparent','important'); c.style.setProperty('color','#1CC29F','important'); });
          }
        });
      }
      function paint(){
        doc.querySelectorAll('ul[role="listbox"], div[role="listbox"], div[data-baseweb="menu"]').forEach(el=>{
          el.style.setProperty('border','1px solid #1CC29F','important');
          el.style.setProperty('border-radius','8px','important');
          el.style.setProperty('background','#FFFFFF','important');
          if(!el.dataset.ssInit){
            el.dataset.ssInit = '1';
            setTimeout(clearDefaultOptionBg, 30);
            setTimeout(clearDefaultOptionBg, 120);
          }
        });
        ['Who paid initially','Expense description','Participants (role labels)','Total amount (Rs.)'].forEach(label=>{
          const inp = doc.querySelector(`input[aria-label="${label}"]`);
          if (inp) {
            const box = inp.closest('[data-baseweb="input"]') || inp.parentElement;
            if (box) { box.style.setProperty('border','1px solid #1CC29F','important'); box.style.setProperty('border-radius','8px','important'); box.style.setProperty('box-shadow','none','important'); }
          }
        });
        ['Individual shares (one per line)','Messy notes / what happened (role labels only)'].forEach(label=>{
          const ta = doc.querySelector(`textarea[aria-label="${label}"]`);
          if(!ta) return;
          const area = ta.closest('[data-testid="stTextArea"]') || ta.parentElement;
          if(area){
            area.querySelectorAll('div').forEach(w=>{
              if (w.tagName.toLowerCase()==='div') {
                w.style.setProperty('border','none','important');
                w.style.setProperty('box-shadow','none','important');
                w.style.setProperty('outline','none','important');
                w.style.setProperty('background','transparent','important');
              }
            });
          }
          ta.style.setProperty('border','1px solid #1CC29F','important');
          ta.style.setProperty('border-radius','8px','important');
          ta.style.setProperty('background-color','#FFFFFF','important');
          ta.style.setProperty('color','#1CC29F','important');
          ta.style.setProperty('-webkit-text-fill-color','#1CC29F','important');
          ta.style.setProperty('box-shadow','none','important');
        });
      }
      function markHover(e){
        const opt = e.target && e.target.closest ? e.target.closest('li[role="option"], div[role="option"]') : null;
        if(!opt) return;
        doc.querySelectorAll('li[role="option"], div[role="option"]').forEach(o=>{
          const on = (o===opt);
          o.style.setProperty('background-color', on ? '#E8F8F2' : '#FFFFFF', 'important');
          o.style.setProperty('color','#1CC29F','important');
          o.querySelectorAll('*').forEach(c=>{ c.style.setProperty('color','#1CC29F','important'); c.style.setProperty('-webkit-text-fill-color','#1CC29F','important'); c.style.setProperty('background-color', on ? '#E8F8F2' : 'transparent','important'); });
        });
      }
      paint();
      new MutationObserver(()=>{ paint(); }).observe(doc.body,{childList:true,subtree:true});
      doc.addEventListener('mouseover', markHover, true);
      doc.addEventListener('click', ()=>{ setTimeout(paint,60); setTimeout(clearDefaultOptionBg,80); setTimeout(clearDefaultOptionBg,180); }, true);
    }catch(e){}
  }
  run(document);
  try{ if(window.parent && window.parent.document) run(window.parent.document); }catch(e){}
})();
</script>
""", height=0)

st.markdown("---")
st.markdown('<h2 style="color:#1CC29F;margin-bottom:0.25rem;">Live AI analysis (Gemini) - optional</h2>', unsafe_allow_html=True)
st.caption("Optional: run a live Gemini-structured settlement plan from your own input. The prototype above remains the main demo.")
lang = st.selectbox(
    "Language / भाषा (demo)",
    ["English", "Hindi (हिंदी)", "Hinglish", "Marathi (phase-wise)", "Bengali (phase-wise)", "Tamil (phase-wise)", "Telugu (phase-wise)", "Kannada (phase-wise)", "Malayalam (phase-wise)", "Gujarati (phase-wise)", "Punjabi (phase-wise)", "Odia (phase-wise)", "Assamese (phase-wise)", "Urdu (phase-wise)", "Konkani (phase-wise)", "Manipuri/Meitei (phase-wise)", "Nepali (phase-wise)", "Sanskrit (phase-wise)", "Sindhi (phase-wise)", "Kashmiri (phase-wise)", "Dogri (phase-wise)", "Maithili (phase-wise)", "Santali (phase-wise)", "Bodo (phase-wise)", "Other Indian languages (phase-wise)"],
    index=0,
    help="Demo localization: English/Hindi/Hinglish supported now; other Indian languages listed for phase-wise rollout."
,
    key="language_demo_select"
)
_LANG = {
    "English": {"needs_review":"Needs review", "settled":"Settled", "not_ready":"Not ready", "ready":"Ready", "generate":"Generate live plan"},
    "Hindi (हिंदी)": {"needs_review":"Needs review / समीक्षा ज़रूरी", "settled":"Settled / सेटल्ड", "not_ready":"Not ready / तैयार नहीं", "ready":"Ready / तैयार", "generate":"Generate live plan / लाइव प्लान बनाएं"},
    "Hinglish": {"needs_review":"Needs review / check karna baaki", "settled":"Settled / settle ho gaya", "not_ready":"Not ready / abhi ready nahi", "ready":"Ready / ready hai", "generate":"Generate live plan / live plan banao"},
}
L = _LANG.get(lang, _LANG["English"])
st.caption(f"Key terms: **{L['needs_review']}** · **{L['settled']}** · **{L['not_ready']}** · **{L['ready']}**")
if lang not in ["English", "Hindi (हिंदी)", "Hinglish"]:
    st.markdown(
        f"""<div style="background:#E8F8F2;color:#1CC29F;border:1px solid #BFE8DB;border-radius:10px;padding:10px 14px;font-size:14px;line-height:1.6;">
        {lang} selected (phase-wise). Demo currently applies full key-term localization for English/Hindi/Hinglish; AI output can still be requested in this language.
        </div>""",
        unsafe_allow_html=True,
    )

st.markdown("""
<div style="background:linear-gradient(135deg,#F4FBF8 0%,#FFFFFF 100%);border:1px solid #D9EEE7;border-radius:16px;padding:16px 18px;margin:8px 0 14px 0;">
  <div style="display:flex;gap:10px;align-items:flex-start;flex-wrap:wrap;">
    <div style="width:38px;height:38px;border-radius:12px;background:#EAF8F2;border:1px solid #CFEADF;display:flex;align-items:center;justify-content:center;color:#1B8F73;font-weight:800;">AI</div>
    <div style="flex:1;min-width:240px;">
      <div style="color:#1F5C56;font-weight:800;font-size:16px;margin-bottom:4px;">Structured settlement plan (live Gemini)</div>
      <div style="color:#55736F;font-size:13px;line-height:1.7;">Uses only the information you provide. Returns a structured plan (status, discrepancies, missing info, next actions). No money movement, no reminders, no contacting anyone.</div>
    </div>
    <div style="display:flex;gap:8px;flex-wrap:wrap;">
      <span style="background:#EEF8F4;color:#247A64;border:1px solid #D3EAE1;padding:5px 10px;border-radius:999px;font-size:12px;font-weight:700;">User-provided input only</span>
      <span style="background:#FFF9E8;color:#8A6A12;border:1px solid #F1E3A8;padding:5px 10px;border-radius:999px;font-size:12px;font-weight:700;">Manual next steps</span>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)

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

def _render_plan(plan: dict, title: str = "Settlement plan"):
    def _esc(v): return html.escape(str(v))
    def _pill(text, tone="warn"):
        colors = {
            "warn": ("#FFF7E6", "#F2DEA8", "#8A5A00"),
            "ok": ("#E8F8F2", "#BFE8DB", "#167A63"),
            "bad": ("#FDECEC", "#EFCACA", "#A33A3A"),
            "neutral": ("#F6FAF9", "#DCEFEB", "#2F5E57"),
        }
        bg, bd, fg = colors.get(tone, colors["neutral"])
        return f"<span style='display:inline-block;padding:6px 12px;border-radius:999px;background:{bg};border:1px solid {bd};color:{fg};font-weight:700;font-size:12px;'>{_esc(text)}</span>"

    status = str(plan.get("expense_status", "-")).replace("_", " ")
    readiness = str(plan.get("settlement_readiness", "-")).replace("_", " ")
    outstanding = plan.get("outstanding_amount", 0)
    conf = plan.get("confidence_0_1", None)
    conf_txt = f"{conf:.2f}" if isinstance(conf, (int, float)) else "-"
    status_tone = "ok" if "settled" in status.lower() and "not" not in status.lower() and "partially" not in status.lower() else ("warn" if "review" in status.lower() or "partial" in status.lower() else "neutral")
    readiness_tone = "ok" if readiness.lower() == "ready" else ("warn" if "review" in readiness.lower() or "not ready" in readiness.lower() else "neutral")

    summary = _esc(plan.get("summary", ""))
    safety = _esc(plan.get("safety_note", ""))

    st.markdown(f"""
    <div style="background:linear-gradient(135deg,#F7FCFA 0%,#FFFFFF 100%);border:1px solid #D7EFE7;border-radius:18px;padding:18px 18px 14px 18px;margin:8px 0 14px 0;box-shadow:0 2px 10px rgba(18,122,99,0.04);">
      <div style="display:flex;justify-content:space-between;gap:12px;align-items:flex-start;flex-wrap:wrap;margin-bottom:14px;">
        <div>
          <div style="color:#1CC29F;font-size:12px;font-weight:800;letter-spacing:.04em;text-transform:uppercase;margin-bottom:4px;">Gemini structured output</div>
          <div style="color:#1F5C56;font-size:24px;font-weight:800;line-height:1.2;">{_esc(title)}</div>
        </div>
        <div style="display:flex;gap:8px;flex-wrap:wrap;">{_pill(status, status_tone)}{_pill(readiness, readiness_tone)}</div>
      </div>
      <div style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;">
        <div style="background:#FFFFFF;border:1px solid #DCEFEB;border-radius:14px;padding:14px;">
          <div style="color:#6B7C89;font-size:12px;font-weight:700;margin-bottom:6px;">Status</div>
          <div style="color:#1F5C56;font-size:22px;font-weight:800;line-height:1.2;">{_esc(status.title())}</div>
        </div>
        <div style="background:#FFFFFF;border:1px solid #DCEFEB;border-radius:14px;padding:14px;">
          <div style="color:#6B7C89;font-size:12px;font-weight:700;margin-bottom:6px;">Readiness</div>
          <div style="color:#1F5C56;font-size:22px;font-weight:800;line-height:1.2;">{_esc(readiness.title())}</div>
        </div>
        <div style="background:#FFFFFF;border:1px solid #DCEFEB;border-radius:14px;padding:14px;">
          <div style="color:#6B7C89;font-size:12px;font-weight:700;margin-bottom:6px;">Outstanding (Rs.)</div>
          <div style="color:#1F5C56;font-size:22px;font-weight:800;line-height:1.2;">{outstanding:,.0f}</div>
        </div>
        <div style="background:#FFFFFF;border:1px solid #DCEFEB;border-radius:14px;padding:14px;">
          <div style="color:#6B7C89;font-size:12px;font-weight:700;margin-bottom:6px;">Confidence</div>
          <div style="color:#1F5C56;font-size:22px;font-weight:800;line-height:1.2;">{_esc(conf_txt)}</div>
        </div>
      </div>
      <div style="margin-top:14px;background:#F7FCFA;border:1px solid #DCEFEB;border-radius:14px;padding:14px 16px;">
        <div style="color:#205B53;font-weight:800;margin-bottom:6px;">Summary</div>
        <div style="color:#476A67;font-size:13px;line-height:1.75;">{summary}</div>
        <div style="margin-top:10px;padding-top:10px;border-top:1px dashed #D7E8E3;color:#6B7C89;font-size:12px;line-height:1.7;">{safety}</div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    def _list_card(title, items, tone="neutral"):
        palette = {
            "warn": ("#FFF9F2", "#F2E2C8", "#8A5A00"),
            "ok": ("#F4FBF8", "#D7EFE7", "#1B8F73"),
            "info": ("#F7FAFC", "#DCEFEB", "#205B53"),
            "neutral": ("#FBFFFD", "#DCEFEB", "#205B53"),
        }
        bg, bd, fg = palette.get(tone, palette["neutral"])
        safe_items = items or ["None."]
        lis = "".join([f"<li style='margin:0 0 8px 0;color:#4F6B68;line-height:1.7;'>{_esc(x)}</li>" for x in safe_items])
        return f"""<div style="background:{bg};border:1px solid {bd};border-radius:14px;padding:14px 16px;height:100%;">
          <div style="color:{fg};font-weight:800;margin-bottom:10px;font-size:14px;">{_esc(title)}</div>
          <ul style="margin:0;padding-left:18px;">{lis}</ul>
        </div>"""

    disc = plan.get("discrepancies", []) or ["No discrepancies listed."]
    miss = plan.get("missing_information", []) or ["No missing information listed."]
    recs = plan.get("recommendations", []) or ["No recommendations listed."]
    qs = plan.get("clarifying_questions", []) or ["No clarifying questions listed."]

    st.markdown(f"""
    <div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:0 0 12px 0;">
      {_list_card("Discrepancies", disc, "warn")}
      {_list_card("Missing information", miss, "neutral")}
      {_list_card("Recommended next actions (user-only)", recs, "ok")}
      {_list_card("Clarifying questions", qs, "info")}
    </div>
    """, unsafe_allow_html=True)


if not has_api_key():
    st.warning("Demo mode: `GEMINI_API_KEY` is not configured. Live Gemini calls are disabled. Showing a cached sample plan for the mentor test task.")
    st.markdown("**Cached sample (mentor test task)**")
    _render_plan(CACHED_SAMPLE, title="Cached sample plan")
    st.caption("Add `GEMINI_API_KEY` in `.streamlit/secrets.toml` or environment, then restart the app to enable live analysis.")
else:
    st.success("Gemini key detected. You can run a live structured analysis.")
    st.markdown("""
    <style>
    div[data-testid="stForm"]{
      background:#FBFFFD !important;
      border:2px solid #BFE8DB !important;
      border-radius:16px !important;
      padding:18px 18px 10px 18px !important;
      box-shadow:0 2px 8px rgba(18,122,99,0.04) !important;
    }
    div[data-testid="stForm"] label p, div[data-testid="stForm"] label{
      color:#1CC29F !important;
      font-weight:600 !important;
    }
    div[data-testid="stForm"] [data-baseweb="input"] > div {
      background:#FFFFFF !important;
      border:1px solid #1CC29F !important;
      border-radius:8px !important;
      box-shadow:none !important;
    }
    /* Textareas: simple like prototype "Paste expense note / voice-transcript text" box (no double border) */
    div[data-testid="stForm"] div[data-testid="stTextArea"] div:not(:has(textarea)),
    div[data-testid="stForm"] div[data-testid="stTextArea"] div[data-baseweb="textarea"],
    div[data-testid="stForm"] div[data-testid="stTextArea"] div[data-baseweb="base-input"],
    div[data-testid="stForm"] div[data-testid="stTextArea"] div[data-baseweb="textarea"] > div {
      border:none !important;
      box-shadow:none !important;
      outline:none !important;
      background:transparent !important;
    }
    div[data-testid="stForm"] div[data-testid="stTextArea"] textarea {
      border:1px solid #1CC29F !important;
      border-radius:8px !important;
      box-shadow:none !important;
      outline:none !important;
      background:#FFFFFF !important;
      background-color:#FFFFFF !important;
      color:#1CC29F !important;
      -webkit-text-fill-color:#1CC29F !important;
    }
    div[data-testid="stForm"] input,
    div[data-testid="stForm"] [data-baseweb="input"] input {
      color:#1CC29F !important;
      -webkit-text-fill-color:#1CC29F !important;
      background-color:#FFFFFF !important;
    }
    div[data-testid="stForm"] textarea,
    div[data-testid="stForm"] [data-baseweb="textarea"] textarea {
      color:#1CC29F !important;
      -webkit-text-fill-color:#1CC29F !important;
      background:#FFFFFF !important;
      background-color:#FFFFFF !important;
    }
    div[data-testid="stForm"] [data-baseweb="input"] > div,
    div[data-testid="stForm"] [data-baseweb="base-input"],
    div[data-testid="stForm"] [data-baseweb="textarea"] > div {
      background:#FFFFFF !important;
      background-color:#FFFFFF !important;
    }
    div[data-testid="stForm"] input::placeholder,
    div[data-testid="stForm"] textarea::placeholder {
      color:#7FCDBB !important;
      -webkit-text-fill-color:#7FCDBB !important;
    }
    /* Select dropdowns (match Priority queue style) */
    div[data-testid="stSelectbox"] [data-baseweb="select"] > div,
    div[data-testid="stSelectbox"] div[role="combobox"],
    div[data-testid="stSelectbox"] > div > div{
      background:#FFFFFF !important;
      border:1px solid #1CC29F !important;
      border-radius:8px !important;
      color:#1CC29F !important;
    }
    div[data-testid="stSelectbox"] [data-baseweb="select"] span,
    div[data-testid="stSelectbox"] [data-baseweb="select"] div,
    div[data-testid="stSelectbox"] [data-baseweb="select"] input,
    div[data-testid="stSelectbox"] *{
      color:#1CC29F !important;
      -webkit-text-fill-color:#1CC29F !important;
    }
    div[data-testid="stSelectbox"] svg{
      fill:#1CC29F !important;
      color:#1CC29F !important;
    }
    div[data-testid="stSelectbox"] [data-baseweb="singlevalue"],
    div[data-testid="stSelectbox"] [class*="singleValue"]{
      color:#1CC29F !important;
      -webkit-text-fill-color:#1CC29F !important;
    }
    div[data-testid="stForm"] button[kind="primaryFormSubmit"],
    div[data-testid="stForm"] button[data-testid="stBaseButton-primaryFormSubmit"]{
      background:#1CC29F !important;
      border-color:#1CC29F !important;
      color:#FFFFFF !important;
      border-radius:10px !important;
      font-weight:700 !important;
    }
    /* Dropdown menu options (opened list) */
    div[data-baseweb="popover"] [role="listbox"],
    div[data-baseweb="popover"] ul{
      border:1px solid #1CC29F !important;
      border-radius:8px !important;
    }
    div[data-baseweb="popover"] li,
    div[data-baseweb="popover"] [role="option"],
    div[data-baseweb="popover"] [role="option"] *{
      color:#1CC29F !important;
      -webkit-text-fill-color:#1CC29F !important;
      background:#FFFFFF !important;
    }
    div[data-baseweb="popover"] [role="option"]:hover,
    div[data-baseweb="popover"] [role="option"]:hover *,
    div[data-baseweb="popover"] li:hover,
    div[data-baseweb="popover"] li:hover *{
      background:#E8F8F2 !important;
      color:#1CC29F !important;
      -webkit-text-fill-color:#1CC29F !important;
    }
    </style>
    <div style="background:#FBFFFD;border:2px solid #BFE8DB;border-radius:16px;padding:16px 18px 6px 18px;margin:8px 0 10px 0;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
      <div style="display:flex;justify-content:space-between;gap:12px;align-items:flex-start;flex-wrap:wrap;margin-bottom:10px;">
        <div>
          <div style="font-weight:800;color:#1CC29F;font-size:22px;margin-bottom:4px;">Enter case details</div>
          <div style="color:#6B7C89;font-size:13px;line-height:1.7;">Fill in the shared-expense details below. Use role labels only (Me, Friend A). No names, UPI IDs, phone numbers, or screenshots.</div>
        </div>
        <div style="background:#E8F8F2;border:1px solid #1CC29F;color:#1B8F73;padding:8px 12px;border-radius:999px;font-size:12px;font-weight:700;">Prefilled mentor test task</div>
      </div>
    </div>
    """, unsafe_allow_html=True)
    with st.form("live_gemini_form", clear_on_submit=False):
        st.markdown('''
        <div style="background:#FBFFFD;border:2px solid #BFE8DB;border-radius:16px;padding:16px 16px 10px 16px;margin:4px 0 12px 0;">
          <div style="font-weight:800;color:#1CC29F;font-size:22px;margin-bottom:6px;">Case basics</div>
          <div style="color:#5F7C78;font-size:12px;line-height:1.7;margin-bottom:6px;">Edit the case details below (prefilled mentor test task).</div>
        </div>
        ''', unsafe_allow_html=True)
        c1, c2 = st.columns(2)
        with c1:
            group_type = st.selectbox("Group type", ["Trip", "Flatmates", "Couple", "Colleagues", "Family", "Other"], index=0, help="Used to frame the scenario context.", key="group_type_select")
            st.markdown("""<style>
            /* Group type dropdown text/border color */
            .st-key-group_type_select [data-baseweb="select"] > div{
                border:1px solid #1CC29F !important;
                background:#FFFFFF !important;
            }
            .st-key-group_type_select [data-baseweb="select"] *,
            .st-key-group_type_select [data-baseweb="select"] div,
            .st-key-group_type_select [data-baseweb="select"] span,
            .st-key-group_type_select [data-baseweb="select"] input,
            .st-key-group_type_select [data-baseweb="singlevalue"],
            .st-key-group_type_select [data-baseweb="select"] [class*="singleValue"],
            .st-key-group_type_select [data-baseweb="select"] [class*="placeholder"] {
                color:#1CC29F !important;
                -webkit-text-fill-color:#1CC29F !important;
            }
            .st-key-group_type_select [data-baseweb="select"] svg {
                fill:#1CC29F !important;
                color:#1CC29F !important;
            }
            </style>""", unsafe_allow_html=True)
            description = st.text_input("Expense description", value=DEMO_CASE["description"], placeholder="e.g., Trip cab + dinner", key="expense_description_input")
            st.markdown("""<style>
            .st-key-expense_description_input div[data-baseweb="input"] > div,
            .st-key-expense_description_input div[data-baseweb="base-input"],
            div[data-testid="stTextInput"]:has(input[aria-label="Expense description"]) div[data-baseweb="input"] > div {
              border:1px solid #1CC29F !important;
              border-radius:8px !important;
              box-shadow:none !important;
            }
            </style>""", unsafe_allow_html=True)
            total_amount = st.number_input("Total amount (Rs.)", min_value=0.0, value=float(DEMO_CASE["total_amount"]), step=100.0, help="Total bill amount for this shared expense.", key="total_amount_input")
            st.markdown("""<style>
            .st-key-total_amount_input div[data-baseweb="input"] > div,
            .st-key-total_amount_input div[data-baseweb="base-input"],
            div[data-testid="stNumberInput"]:has(input[aria-label="Total amount (Rs.)"]) div[data-baseweb="input"] > div {
              border:1px solid #1CC29F !important;
              border-radius:8px !important;
              box-shadow:none !important;
            }
            .st-key-total_amount_input button,
            .st-key-total_amount_input button svg,
            .st-key-total_amount_input [data-testid="stNumberInputStepDown"] svg,
            .st-key-total_amount_input [data-testid="stNumberInputStepUp"] svg {
              color:#1CC29F !important;
              fill:#1CC29F !important;
            }
            .st-key-total_amount_input button,
            .st-key-total_amount_input [data-testid="stNumberInputStepDown"],
            .st-key-total_amount_input [data-testid="stNumberInputStepUp"] {
              background-color:#FFFFFF !important;
              background:#FFFFFF !important;
            }
            .st-key-total_amount_input button:hover,
            .st-key-total_amount_input button:active,
            .st-key-total_amount_input [data-testid="stNumberInputStepDown"]:hover,
            .st-key-total_amount_input [data-testid="stNumberInputStepUp"]:hover {
              color:#FFFFFF !important;
              background-color:#1CC29F !important;
              border-color:#1CC29F !important;
            }
            .st-key-total_amount_input button:hover svg,
            .st-key-total_amount_input button:active svg,
            .st-key-total_amount_input [data-testid="stNumberInputStepDown"]:hover svg,
            .st-key-total_amount_input [data-testid="stNumberInputStepUp"]:hover svg {
              color:#FFFFFF !important;
              fill:#FFFFFF !important;
            }
            /* help/question mark icon color match */
            div[data-testid="stForm"] [data-testid="stTooltipIcon"] svg,
            div[data-testid="stForm"] [data-testid="stTooltipIcon"] {
              color:#1CC29F !important;
              fill:#1CC29F !important;
            }
            </style>""", unsafe_allow_html=True)
        with c2:
            who_paid = st.text_input("Who paid initially", value=DEMO_CASE["who_paid"], placeholder="Me / Friend A / etc.", key="who_paid_input")
            st.markdown("""<style>
            .st-key-who_paid_input div[data-baseweb="input"] > div,
            .st-key-who_paid_input div[data-baseweb="base-input"],
            .st-key-who_paid_input [data-baseweb="input"],
            div[data-testid="stTextInput"]:has(input[aria-label="Who paid initially"]) div[data-baseweb="input"] > div,
            div[data-testid="stTextInput"]:has(input[aria-label="Who paid initially"]) div[data-baseweb="base-input"] {
              border:1px solid #1CC29F !important;
              border-radius:8px !important;
              box-shadow:none !important;
            }
            </style>""", unsafe_allow_html=True)
            participants = st.text_input("Participants (role labels)", value=DEMO_CASE["participants"], placeholder="Me, Friend A, Friend B", key="participants_input")
            st.markdown("""<style>
            .st-key-participants_input div[data-baseweb="input"] > div,
            .st-key-participants_input div[data-baseweb="base-input"],
            div[data-testid="stTextInput"]:has(input[aria-label="Participants (role labels)"]) div[data-baseweb="input"] > div {
              border:1px solid #1CC29F !important;
              border-radius:8px !important;
              box-shadow:none !important;
            }
            </style>""", unsafe_allow_html=True)
            external_payment_made = st.selectbox("External payment made?", ["Not sure", "Yes", "No"], index=0, help="Payment outside the app (e.g., cash/UPI) may need record confirmation.", key="external_payment_made_select")

        st.markdown('''
        <div style="background:#FBFFFD;border:2px solid #BFE8DB;border-radius:16px;padding:16px 16px 6px 16px;margin:10px 0 12px 0;">
          <div style="font-weight:800;color:#1CC29F;font-size:20px;margin-bottom:4px;">Split & status</div>
          <div style="color:#5F7C78;font-size:12px;line-height:1.7;margin-bottom:10px;">Add share details and the current settlement status.</div>
        </div>
        ''', unsafe_allow_html=True)
        c3, c4 = st.columns([1,1])
        with c3:
            shares = st.text_area("Individual shares (one per line)", value=DEMO_CASE["shares"], height=140, placeholder="Me: 3000\nFriend A: 3000\nFriend B: 3000", key="shares_input")
        with c4:
            current_status = st.selectbox("Current status", ["Not sure / needs review", "Unsettled", "Partially settled", "Settled (all paid/recorded)"], index=0, key="current_status_select")
            st.markdown('<div style="background:#E8F8F2;border:1px solid #BFE8DB;border-radius:12px;padding:12px 13px;color:#4F7A74;font-size:12px;line-height:1.7;"><strong style="color:#1B8F73;">Tip</strong><br>Include amounts per person if known. If split is disputed or unclear, mention it in notes below.</div>', unsafe_allow_html=True)

        st.markdown('''
        <div style="background:#FBFFFD;border:2px solid #BFE8DB;border-radius:16px;padding:16px 16px 6px 16px;margin:10px 0 12px 0;">
          <div style="font-weight:800;color:#1CC29F;font-size:20px;margin-bottom:4px;">Extra context</div>
          <div style="color:#5F7C78;font-size:12px;line-height:1.7;margin-bottom:10px;">Add messy notes or missing context (role labels only).</div>
        </div>
        ''', unsafe_allow_html=True)
        notes = st.text_area("Messy notes / what happened (role labels only)", value=DEMO_CASE["notes"], height=120, placeholder="Example: Friend A paid by UPI but not recorded. Friend C disputes cab split. Receipt missing.", key="notes_input")
        st.caption("AI will only structure what you entered. It may flag missing info, but it will not guess or contact anyone.")

        def _reset_generate_live_plan_defaults():
            st.session_state["language_demo_select"] = "English"
            st.session_state["group_type_select"] = "Trip"
            st.session_state["expense_description_input"] = DEMO_CASE["description"]
            st.session_state["total_amount_input"] = float(DEMO_CASE["total_amount"])
            st.session_state["who_paid_input"] = DEMO_CASE["who_paid"]
            st.session_state["participants_input"] = DEMO_CASE["participants"]
            st.session_state["external_payment_made_select"] = "Not sure"
            st.session_state["shares_input"] = DEMO_CASE["shares"]
            st.session_state["current_status_select"] = "Not sure / needs review"
            st.session_state["notes_input"] = DEMO_CASE["notes"]

        b1, b2, b3, b4 = st.columns([1.2,1.2,1.2,2.0])
        with b1:
            submitted = st.form_submit_button(L["generate"], type="primary", use_container_width=True)
        with b2:
            clear_plan = st.form_submit_button("Clear Generate live plan", type="primary", use_container_width=True)
        with b3:
            reset_plan = st.form_submit_button("Reset Generate live plan", type="primary", use_container_width=True, on_click=_reset_generate_live_plan_defaults)
        with b4:
            st.caption("Tip: start with the prefilled mentor test task, then edit inputs and regenerate.")

    if clear_plan:
        st.session_state.pop("live_plan_result", None)
    if reset_plan:
        st.session_state.pop("live_plan_result", None)

    if submitted:
        participant_count = len([p for p in [x.strip() for x in str(participants).replace("\n", ",").split(",")] if p])
        if participant_count == 0:
            participant_count = len([l for l in str(shares).splitlines() if l.strip()])
        m_days = re.search(r"(\d+)\s*day", str(notes), re.I)
        days_since_added = int(m_days.group(1)) if m_days else 0
        date_added = (datetime.now() - timedelta(days=days_since_added)).strftime("%Y-%m-%d")
        user_prompt = MVP_USER_PROMPT.format(
            group_type=group_type,
            description=description,
            total_amount=total_amount,
            participant_count=participant_count,
            who_paid=who_paid,
            individual_shares=shares,
            external_payment=external_payment_made,
            payment_status=current_status,
            date_added=date_added,
            days_since_added=days_since_added,
            extra_context=notes,
        )
        if lang == "Hindi (हिंदी)":
            user_prompt += "\n\nOutput language instruction: Return summary, discrepancies, missing_information, recommendations, clarifying_questions, and safety_note in simple Hindi (Devanagari) for demo localization. Keep JSON keys and enum-like status values in English (e.g., needs_review, not_ready). Keep amounts/names/role labels as provided."
        elif lang == "Hinglish":
            user_prompt += "\n\nOutput language instruction: Return summary, discrepancies, missing_information, recommendations, clarifying_questions, and safety_note in simple Hinglish (easy Hindi-English mix) for demo localization. Keep JSON keys and enum-like status values in English (e.g., needs_review, not_ready). Keep amounts/names/role labels as provided."
        elif lang != "English":
            user_prompt += f"\n\nOutput language instruction: Return summary, discrepancies, missing_information, recommendations, clarifying_questions, and safety_note in simple {lang.replace(' (phase-wise)','')} for demo localization. Keep JSON keys and enum-like status values in English (e.g., needs_review, not_ready). Keep amounts/names/role labels as provided."
        with st.spinner("Generating structured plan with Gemini..."):
            try:
                model_out, raw = generate_structured(
                    prompt=user_prompt,
                    system=MVP_SYSTEM_PROMPT,
                    schema_model=MVPOutput,
                    model="gemini-3.5-flash-lite",
                    temperature=0.2,
                )
                st.session_state["live_plan_result"] = {"ok": True, "plan": model_out.model_dump(), "raw": raw}
            except Exception as e:
                st.session_state["live_plan_result"] = {"ok": False, "error": str(e)}

    result = st.session_state.get("live_plan_result")
    if result:
        if result.get("ok"):
            plan = result["plan"]
            raw = result.get("raw", "")
            st.success("Live plan generated.")
            _render_plan(plan, title="Live settlement plan")
            st.markdown("""
                <style>
                div[data-testid="stExpander"] details {
                  background:#FBFFFD !important;
                  border:1px solid #D7EFE7 !important;
                  border-radius:14px !important;
                  overflow:hidden;
                }
                div[data-testid="stExpander"] details summary {
                  padding: 12px 14px !important;
                  color:#1F5C56 !important;
                  font-weight:700 !important;
                }
                div[data-testid="stExpander"] details summary:hover {
                  background:#F4FBF8 !important;
                }
                div[data-testid="stExpander"] details[open] summary {
                  border-bottom:1px solid #E6F2EE !important;
                  background:#F7FCFA !important;
                }
                div[data-testid="stExpander"] [data-testid="stCode"]{
                  border-radius:10px !important;
                }
                </style>
                <div style="background:#FBFFFD;border:1px solid #D7EFE7;border-radius:16px;padding:16px 16px 10px 16px;margin:8px 0 10px 0;">
                  <div style="display:flex;justify-content:space-between;gap:12px;align-items:flex-start;flex-wrap:wrap;margin-bottom:10px;">
                    <div>
                      <div style="color:#1CC29F;font-size:12px;font-weight:800;letter-spacing:.04em;text-transform:uppercase;margin-bottom:4px;">Developer / audit view</div>
                      <div style="color:#1F5C56;font-size:20px;font-weight:800;line-height:1.2;">Raw model JSON</div>
                      <div style="color:#6B7C89;font-size:12px;line-height:1.7;margin-top:6px;">Unedited structured output returned by Gemini (for review/debugging).</div>
                    </div>
                    <div style="background:#E8F8F2;border:1px solid #BFE8DB;color:#167A63;padding:6px 10px;border-radius:999px;font-size:12px;font-weight:700;">JSON</div>
                  </div>
                """, unsafe_allow_html=True)
            with st.expander("Show raw JSON", expanded=False):
                st.code(raw, language="json")
            st.markdown("""</div>""", unsafe_allow_html=True)
        else:
            st.error(f"Could not generate live plan: {result.get('error','Unknown error')}")
            st.info("Showing cached sample plan instead.")
            _render_plan(CACHED_SAMPLE, title="Cached sample plan (fallback)")
