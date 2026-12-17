"""归档存储：日期目录、索引页、跨天去重。

目录结构：
    reports/
    ├── index.html
    └── 2026-12-12/
        ├── report.md / report.html
        ├── items.json
        ├── insight.json
        └── summary.md
"""

from __future__ import annotations

import json
import re
from datetime import date as date_cls, timedelta
from pathlib import Path

from .config import PROJECT_ROOT
from .pipeline import canonical_url, to_dict
from .render import render_index

REPORTS_DIR = PROJECT_ROOT / "reports"
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def index_path() -> Path:
    return REPORTS_DIR / "index.html"


def day_dir(day: str) -> Path:
    return REPORTS_DIR / day


def paths_for(day: str) -> dict[str, Path]:
    directory = day_dir(day)
    return {
        "dir": directory,
        "md": directory / "report.md",
        "html": directory / "report.html",
        "items": directory / "items.json",
        "insight": directory / "insight.json",
        "summary": directory / "summary.md",
    }


def list_report_days() -> list[str]:
    if not REPORTS_DIR.exists():
        return []
    days = [
        path.name
        for path in REPORTS_DIR.iterdir()
        if path.is_dir() and DATE_RE.match(path.name)
    ]
    return sorted(days, reverse=True)


def latest_day() -> str | None:
    days = list_report_days()
    return days[0] if days else None


def payload_json(report: dict) -> str:
    """把一期日报序列化成 items.json。"""
    return json.dumps(
        {
            "date": report["date"],
            "generated_at": report["generated_at"].isoformat(),
            "window_start": report["window_start"].isoformat(),
            "window_end": report["window_end"].isoformat(),
            "total_fetched": report["total_fetched"],
            "total_deduped": report["total_deduped"],
            "total_kept": report["total_kept"],
            "sources": report["sources"],
            "highlights": [to_dict(item) for item in report["highlights"]],
            "sections": [
                {
                    "key": section["key"],
                    "total": section["total"],
                    "ids": [item.id for item in section["items"]],
                }
                for section in report["sections"]
            ],
            "items": [to_dict(item) for item in report["items"]],
        },
        ensure_ascii=False,
        indent=1,
    )


def write_index() -> None:
    """扫描所有日期目录，重建 reports/index.html。"""
    rows = []
    for day in list_report_days():
        items_path = day_dir(day) / "items.json"
        if not items_path.exists():
            continue
        try:
            payload = json.loads(items_path.read_text(encoding="utf-8-sig"))
        except (OSError, json.JSONDecodeError):
            continue
        highlights = payload.get("highlights") or []
        rows.append(
            {
                "date": day,
                "total": payload.get("total_kept", 0),
                "top": highlights[0] if highlights else None,
            }
        )
    if rows:
        index_path().write_text(render_index(rows), encoding="utf-8")


def load_seen(day: str, days: int = 2) -> set[str]:
    """最近 N 天日报里出现过的 URL，用于跨天去重。"""
    today = date_cls.fromisoformat(day)
    cutoff = today - timedelta(days=days)
    seen: set[str] = set()
    for other in list_report_days():
        try:
            other_date = date_cls.fromisoformat(other)
        except ValueError:
            continue
        if not (cutoff <= other_date < today):
            continue
        try:
            payload = json.loads(
                (day_dir(other) / "items.json").read_text(encoding="utf-8-sig")
            )
        except (OSError, json.JSONDecodeError):
            continue
        for row in payload.get("items", []):
            seen.add(canonical_url(row.get("url", "")))
    seen.discard("")
    return seen
