import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd


def looks_like_pii(text: str) -> bool:
    t = str(text or "")
    if re.search(r"\b[\w.%-]+@[\w.-]+\.[A-Za-z]{2,}\b", t):
        return True
    if re.search(r"\b(?:\+?91[-\s]?)?[6-9]\d{9}\b", t):
        return True
    if re.search(r"@[A-Za-z0-9_]{2,}", t):
        return True
    if re.search(r"\b\d{9,18}\b", t):
        return True
    if re.search(r"\b(my name is|i am|upi id)\b", t, re.I):
        return True
    return False


def is_http_url(v: str) -> bool:
    return str(v or "").strip().lower().startswith("https://")


def url_or_note_ok(v: str) -> bool:
    v = str(v or "").strip()
    if not v:
        return False
    if v.lower().startswith("https://"):
        return True
    return len(v) >= 8


def dup_ids(df: pd.DataFrame, col: str = "id") -> list[str]:
    if df is None or df.empty or col not in df.columns:
        return []
    sers = df[col].fillna("").astype(str).str.strip()
    sers = sers[sers != ""]
    dup = sers[sers.duplicated()].tolist()
    return sorted(set(dup))


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def load_json_df(path: Path, default: pd.DataFrame) -> pd.DataFrame:
    if path.exists():
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(data, list):
                return pd.DataFrame(data)
        except Exception:
            pass
    return default.copy()


def save_json_df(path: Path, df: pd.DataFrame):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(df.fillna("").to_dict(orient="records"), ensure_ascii=False, indent=2), encoding="utf-8")


def agreement_summary(df: pd.DataFrame) -> dict:
    if df is None or df.empty:
        return {"rows": 0}
    valid = df[df["error"].fillna("") == ""] if "error" in df.columns else df
    if valid.empty:
        return {"rows": 0}
    return {
        "rows": int(len(valid)),
        "theme_agreement_pct": round(valid["theme_match"].mean() * 100, 1) if "theme_match" in valid else None,
        "stage_agreement_pct": round(valid["stage_match"].mean() * 100, 1) if "stage_match" in valid else None,
        "signal_agreement_pct": round(valid["signal_match"].mean() * 100, 1) if "signal_match" in valid else None,
    }
