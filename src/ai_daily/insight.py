"""Agent 洞察层：每条新闻的重要性、前景判断与一句点评。

insight.json 由 agent 生成，结构：

{
  "summary": "今日速览（Markdown，可含列表和链接）",
  "items": {
    "<条目 id>": {"importance": 1-5, "outlook": "positive|neutral|negative|mixed", "note": "一句中文点评"}
  }
}
"""

from __future__ import annotations

import json
from pathlib import Path

OUTLOOK_LABELS = {
    "positive": "看好",
    "neutral": "中性",
    "negative": "承压",
    "mixed": "分化",
}

OUTLOOK_ALIASES = {
    "positive": "positive",
    "bullish": "positive",
    "up": "positive",
    "看好": "positive",
    "利好": "positive",
    "neutral": "neutral",
    "flat": "neutral",
    "中性": "neutral",
    "negative": "negative",
    "bearish": "negative",
    "down": "negative",
    "承压": "negative",
    "利空": "negative",
    "mixed": "mixed",
    "unclear": "mixed",
    "分化": "mixed",
    "不确定": "mixed",
}


def normalize_outlook(value: object) -> str:
    if not isinstance(value, str):
        return ""
    return OUTLOOK_ALIASES.get(value.strip().lower(), OUTLOOK_ALIASES.get(value.strip(), ""))


def normalize_importance(value: object) -> int:
    try:
        number = int(value)
    except (TypeError, ValueError):
        return 0
    return max(1, min(5, number))


def load_insight(path: Path) -> tuple[str | None, dict[str, dict], list[str]]:
    """读取并校验 insight.json，返回 (摘要, {id: 洞察}, 警告列表)。"""
    warnings: list[str] = []
    if not path.exists():
        return None, {}, warnings
    try:
        payload = json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError) as exc:
        return None, {}, [f"insight.json 解析失败：{exc}"]

    summary = payload.get("summary") if isinstance(payload.get("summary"), str) else None
    items: dict[str, dict] = {}
    raw_items = payload.get("items") or {}
    if not isinstance(raw_items, dict):
        return summary, {}, ["insight.json 的 items 字段必须是对象"]

    for item_id, row in raw_items.items():
        if not isinstance(row, dict):
            warnings.append(f"{item_id}: 不是对象，已忽略")
            continue
        note = row.get("note")
        outlook = normalize_outlook(row.get("outlook"))
        importance = normalize_importance(row.get("importance"))
        if not outlook:
            warnings.append(f"{item_id}: outlook 无法识别（{row.get('outlook')!r}）")
        if importance == 0:
            warnings.append(f"{item_id}: importance 必须是 1-5")
        if not outlook and not importance and not note:
            continue
        items[item_id] = {
            "importance": importance,
            "outlook": outlook,
            "note": (note or "").strip()[:120],
        }
    return summary, items, warnings


def apply_insights(items: list, insights: dict[str, dict]) -> int:
    """把洞察写回 Item 对象，返回命中条数。"""
    applied = 0
    for item in items:
        row = insights.get(item.id)
        if not row:
            continue
        item.importance = int(row.get("importance") or 0)
        item.outlook = str(row.get("outlook") or "")
        item.note = str(row.get("note") or "")
        applied += 1
    return applied
