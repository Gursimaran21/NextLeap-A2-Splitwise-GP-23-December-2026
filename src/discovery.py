from __future__ import annotations

import json
import re
from typing import List, Tuple

import pandas as pd

from src.llm import generate_structured, get_model_name
from src.prompts import DISCOVERY_SYSTEM_PROMPT, ITEM_ANALYSIS_PROMPT, SYNTHESIS_PROMPT
from src.schemas import DiscoverySynthesis, FeedbackItem, ItemAnalysis


REQUIRED_COLS = {"source", "text"}


def load_feedback_csv(file) -> pd.DataFrame:
    df = pd.read_csv(file)
    missing = REQUIRED_COLS - set(df.columns)
    if missing:
        raise ValueError(f"CSV missing required columns: {sorted(missing)}")
    if "id" not in df.columns:
        df["id"] = [str(i + 1) for i in range(len(df))]
    for col in ["date", "group_type", "url_or_note"]:
        if col not in df.columns:
            df[col] = ""
    df = df.fillna("")
    df["id"] = df["id"].astype(str)
    return df


def df_to_items(df: pd.DataFrame) -> List[FeedbackItem]:
    allowed_sources = {"app_store", "play_store", "reddit", "youtube", "blog", "social", "other"}
    items = []
    for _, row in df.iterrows():
        source = str(row.get("source", "other")).strip().lower().replace(" ", "_")
        if source not in allowed_sources:
            source = "other"
        items.append(
            FeedbackItem(
                id=str(row.get("id", "")),
                source=source,  # type: ignore[arg-type]
                date=str(row.get("date", "")) or None,
                group_type=str(row.get("group_type", "")) or None,
                text=str(row.get("text", "")),
                url_or_note=str(row.get("url_or_note", "")) or None,
            )
        )
    return items


def default_discovery_model() -> str:
    return get_model_name()


def detect_pii(text: str) -> list[str]:
    """Best-effort PII detection for demo safety (do not collect/store PII)."""
    t = str(text or "")
    flags = []
    if re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", t):
        flags.append("email")
    if re.search(r"(?<!\d)(?:\+91[-\s]?)?[6-9]\d{9}(?!\d)", t):
        flags.append("phone")
    if re.search(r"\b[a-zA-Z0-9.\-_]{2,}@[a-zA-Z]{2,}\b", t):
        flags.append("upi_like")
    if re.search(r"\b\d{9,18}\b", t):
        flags.append("long_number")
    if re.search(r"@\w+", t):
        flags.append("social_handle")
    # de-dup while preserving order
    seen=set(); out=[]
    for f in flags:
        if f not in seen: seen.add(f); out.append(f)
    return out


def scan_pii(df: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for _, row in df.iterrows():
        text = str(row.get("text", ""))
        note = str(row.get("url_or_note", ""))
        flags = detect_pii(text + " " + note)
        if flags:
            rows.append({"id": str(row.get("id", "")), "source": str(row.get("source", "")), "flags": ", ".join(flags), "text_preview": text[:120]})
    return pd.DataFrame(rows)


def dedupe_feedback(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out["_dedupe_key"] = (out["source"].astype(str).str.lower().str.strip() + "||" + out["text"].astype(str).str.lower().str.strip())
    out = out.drop_duplicates(subset=["_dedupe_key"]).drop(columns=["_dedupe_key"])
    return out


def analyze_item(item: FeedbackItem, model_name: str | None = None) -> Tuple[ItemAnalysis, str]:
    prompt = ITEM_ANALYSIS_PROMPT.format(item_json=item.model_dump_json(indent=2))
    return generate_structured(prompt=prompt, system=DISCOVERY_SYSTEM_PROMPT, schema_model=ItemAnalysis, model_name=(model_name or get_model_name()))


def synthesize(analyses: List[ItemAnalysis], model_name: str | None = None) -> Tuple[DiscoverySynthesis, str]:
    analyses_json = json.dumps([a.model_dump() for a in analyses], ensure_ascii=False, indent=2)
    prompt = SYNTHESIS_PROMPT.format(analyses_json=analyses_json)
    return generate_structured(prompt=prompt, system=DISCOVERY_SYSTEM_PROMPT, schema_model=DiscoverySynthesis, model_name=(model_name or get_model_name()))
