from __future__ import annotations

import json
import os
import time
from typing import Any, Tuple, Type

import streamlit as st
from pydantic import BaseModel


def get_api_key() -> str | None:
    try:
        key = st.secrets.get("GEMINI_API_KEY")
    except Exception:
        key = None
    return key or os.getenv("GEMINI_API_KEY")


def has_api_key() -> bool:
    key = get_api_key()
    return bool(key and key != "your-gemini-api-key-here")


def get_model_name(default: str = "gemini-3.5-flash-lite") -> str:
    try:
        name = st.secrets.get("GEMINI_MODEL")
    except Exception:
        name = None
    return (name or os.getenv("GEMINI_MODEL") or default).strip()


def _get_model(system: str, model_name: str = "gemini-3.5-flash-lite"):
    import google.generativeai as genai

    genai.configure(api_key=get_api_key())
    return genai.GenerativeModel(model_name=model_name, system_instruction=system)


def generate_text(prompt: str, system: str = "", model: str = "gemini-3.5-flash-lite", temperature: float = 0.3) -> str:
    """Generate plain text from Gemini."""
    if not has_api_key():
        raise RuntimeError("Missing GEMINI_API_KEY. Add it to .streamlit/secrets.toml or environment.")
    model_client = _get_model(system=system, model_name=(model or get_model_name()))
    resp = model_client.generate_content(prompt, generation_config={"temperature": temperature})
    return (resp.text or "").strip()


def generate_structured(
    prompt: str,
    system: str,
    schema_model: Type[BaseModel],
    model: str = "gemini-3.5-flash-lite",
    model_name: str | None = None,
    temperature: float = 0.2,
) -> Tuple[BaseModel, str]:
    """Return (validated_model, raw_json_text). Retries once on parse/validation failure."""
    if not has_api_key():
        raise RuntimeError("Missing GEMINI_API_KEY. Add it to .streamlit/secrets.toml or environment.")

    resolved_model = model_name or model or get_model_name()
    model_client = _get_model(system=system, model_name=resolved_model)
    schema_hint = json.dumps(schema_model.model_json_schema(), ensure_ascii=False)
    full_prompt = (
        prompt
        + "\n\nReturn ONLY valid JSON. No markdown fences. JSON must conform to this schema:\n"
        + schema_hint
    )

    def _call(p: str, temp: float) -> str:
        last_err = None
        for attempt in range(3):
            try:
                resp = model_client.generate_content(
                    p,
                    generation_config={"temperature": temp, "response_mime_type": "application/json"},
                    request_options={"timeout": 60},
                )
                return (resp.text or "").strip()
            except Exception as e:
                last_err = e
                msg = str(e).lower()
                is_rate = "429" in msg or "resourceexhausted" in msg or "quota" in msg or "rate limit" in msg
                if not is_rate or attempt == 2:
                    raise
                # Respect short retry delays when possible; cap wait to keep UI responsive.
                wait = 15 * (attempt + 1)
                if "retry in" in msg:
                    import re as _re
                    m = _re.search(r"retry in\s*([0-9]+(?:\.[0-9]+)?)s", msg)
                    if m:
                        try:
                            wait = min(45, max(5, int(float(m.group(1))) + 1))
                        except Exception:
                            pass
                time.sleep(wait)
        raise last_err  # pragma: no cover

    raw = _call(full_prompt, temperature)
    try:
        return schema_model.model_validate_json(raw), raw
    except Exception as e:
        fix_prompt = (
            full_prompt
            + "\n\nYour previous JSON failed validation. Fix it and return ONLY valid JSON.\n"
            + f"Validation error: {e}\nPrevious JSON:\n{raw}"
        )
        raw2 = _call(fix_prompt, 0)
        return schema_model.model_validate_json(raw2), raw2


def safe_json_loads(text: str) -> Any:
    text = text.strip()
    if text.startswith("```"):
        text = text.strip("`")
        if text.lower().startswith("json"):
            text = text[4:].strip()
    return json.loads(text)


