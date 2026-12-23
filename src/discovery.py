from __future__ import annotations

import json
from typing import List, Tuple

import pandas as pd

from src.llm import generate_structured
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


def analyze_item(item: FeedbackItem, model_name: str = "gemini-1.5-pro") -> Tuple[ItemAnalysis, str]:
    prompt = ITEM_ANALYSIS_PROMPT.format(item_json=item.model_dump_json(indent=2))
    return generate_structured(prompt=prompt, system=DISCOVERY_SYSTEM_PROMPT, schema_model=ItemAnalysis, model_name=model_name)


def synthesize(analyses: List[ItemAnalysis], model_name: str = "gemini-1.5-pro") -> Tuple[DiscoverySynthesis, str]:
    analyses_json = json.dumps([a.model_dump() for a in analyses], ensure_ascii=False, indent=2)
    prompt = SYNTHESIS_PROMPT.format(analyses_json=analyses_json)
    return generate_structured(prompt=prompt, system=DISCOVERY_SYSTEM_PROMPT, schema_model=DiscoverySynthesis, model_name=model_name)
