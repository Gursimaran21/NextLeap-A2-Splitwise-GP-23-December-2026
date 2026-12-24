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

st.title("SettleSmart AI")
st.caption(
    "An AI-native MVP that helps a user understand shared-expense settlement status and what needs review. "
    "No money movement, no reminders, no contacting anyone."
)
st.info("**No-action guarantee:** this app does not message anyone, does not move money, and does not change UPI/payments. You review and act yourself.")

# Exact interactive prototype (standalone HTML)
_proto_path = Path(__file__).resolve().parents[1] / "assets" / "settle_smart_prototype.html"
if _proto_path.exists():
    st.subheader("Interactive Prototype (exact HTML)")
    components.html(_proto_path.read_text(encoding="utf-8"), height=1200, scrolling=True)
else:
    st.warning("Prototype file not found: assets/settle_smart_prototype.html")
