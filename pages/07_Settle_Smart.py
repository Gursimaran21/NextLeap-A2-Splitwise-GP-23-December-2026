import base64
import json
import re
from datetime import date
from pathlib import Path

import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

from src.llm import generate_structured, has_api_key
from src.prompts import (
    EXTRACT_SYSTEM_PROMPT,
    EXTRACT_USER_PROMPT,
    MVP_SYSTEM_PROMPT,
    MVP_USER_PROMPT,
)
from src.schemas import ExtractedExpense, MVPOutput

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
st.markdown(
    """
<div style="background:#E8F8F2;border:1px solid #BFE8DB;border-radius:10px;padding:10px 14px;color:#1CC29F;">
  <strong>No-action guarantee:</strong> this app does not message anyone, does not move money, and does not change UPI/payments. You review and act yourself.
</div>
""",
    unsafe_allow_html=True,
)

# Exact interactive prototype (standalone HTML)
_proto_path = Path(__file__).resolve().parents[1] / "assets" / "settle_smart_prototype.html"
if _proto_path.exists():
    components.html(_proto_path.read_text(encoding="utf-8"), height=7000, scrolling=False)
else:
    st.warning("Prototype file not found: assets/settle_smart_prototype.html")
