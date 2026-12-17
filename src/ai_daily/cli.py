"""命令行入口。

用法：
    ai-daily                        # 抓取 + AI 点评 + 渲染，一条命令出报
    ai-daily --hours 12             # 只看最近 12 小时
    ai-daily run --source hn        # 只跑指定来源
    ai-daily review                 # 不重新抓取，用 AI 重写点评
    ai-daily render --date 2026-12-12
    ai-daily open                   # 打开归档首页 reports/index.html
    ai-daily brief                  # 输出精简条目清单
    ai-daily auth                   # 配置 DeepSeek API Key
    ai-daily sources                # 列出全部来源
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta
from pathlib import Path

from . import __version__
from .config import PROJECT_ROOT, load_config
from .fetch import FetchContext, fetch_source
from .insight import apply_insights, load_insight
from .llm import auth_status, enrich, ensure_api_key, prompt_auth
from .pipeline import Item, build_items, canonical_url, split_sections
from .render import get_timezone, render_html, render_markdown
from .storage import index_path, latest_day, load_seen, paths_for, payload_json, write_index

CACHE_DIR = PROJECT_ROOT / ".cache"
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
COMMANDS = {"run", "render", "review", "auth", "sources", "brief", "open"}


# ---------------------------------------------------------------- 基础工具


def _reconfigure_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass


def item_from_dict(row: dict) -> Item:
    published = row.get("published")
    return Item(
        title=row.get("title", ""),
        url=row.get("url", ""),
        source_id=row.get("source_id", ""),
        source_name=row.get("source_name", ""),
        published=datetime.fromisoformat(published) if published else None,
        summary=row.get("summary", ""),
        category=row.get("category", "news"),
        weight=float(row.get("weight", 1.0)),
        points=int(row.get("points", 0)),
        comments=int(row.get("comments", 0)),
        authors=row.get("authors", ""),
        extra=row.get("extra") or {},
        score=float(row.get("score", 0.0)),
        id=row.get("id", ""),
        importance=int(row.get("importance", 0) or 0),
        outlook=row.get("outlook", "") or "",
        note=row.get("note", "") or "",
    )


def open_path(path: Path) -> None:
    try:
        if sys.platform == "win32":
            os.startfile(path)  # type: ignore[attr-defined]
        else:
            import webbrowser

            webbrowser.open(path.as_uri())
    except Exception as exc:  # noqa: BLE001
        print(f"（无法自动打开浏览器：{exc}）")


def _sort_items(items: list[Item], mode: str) -> None:
    if mode == "importance":
        items.sort(key=lambda item: (-(item.importance or 0), -item.score))
    else:
        items.sort(key=lambda item: -item.score)


# ---------------------------------------------------------------- 命令


def cmd_sources(config: dict) -> int:
    for source in config["sources"]:
        print(f"{source['id']:16} {source.get('type', 'rss'):7} {source.get('name', '')}")
    return 0


def cmd_run(args: argparse.Namespace) -> int:
    config = load_config()
    tz = get_timezone(config.get("timezone", "Asia/Shanghai"))
    now = datetime.now(tz)

    settings = None
    if not args.no_ai:
        settings = ensure_api_key(config)
        if settings is None:
            print("提示：未配置 DeepSeek API Key，本次不生成 AI 点评。运行 `ai-daily auth` 配置。")
        else:
            print(f"AI 模型：{settings['model']}｜{settings['base_url']}")

    if args.at:
        window_end = datetime.fromisoformat(args.at)
        if window_end.tzinfo is None:
            window_end = window_end.replace(tzinfo=tz)
    elif args.date:
        window_end = datetime.fromisoformat(args.date).replace(
            tzinfo=tz, hour=8, minute=0, second=0, microsecond=0
        )
    else:
        window_end = now

    hours = args.hours or int(config.get("window_hours", 26))
    window_start = window_end - timedelta(hours=hours)
    report_date = (args.date or window_end.astimezone(tz).strftime("%Y-%m-%d")).strip()
    if not DATE_RE.match(report_date):
        print(f"日期格式应为 YYYY-MM-DD：{report_date}", file=sys.stderr)
        return 2

    sources = config["sources"]
    if args.source:
        wanted = set(args.source)
        sources = [source for source in sources if source["id"] in wanted]
        if not sources:
            print(f"没有匹配的来源：{', '.join(args.source)}", file=sys.stderr)
            return 2

    print(f"抓取 {len(sources)} 个来源（窗口 {hours}h）…", end="", flush=True)
    started = time.time()
    ctx = FetchContext(since=window_start, until=window_end, timeout=25, cache_dir=CACHE_DIR)
    raw_items: list = []
    status_rows: list[dict] = []

    def work(source: dict):
        items, status = fetch_source(source, ctx)
        return source, items, status

    with ThreadPoolExecutor(max_workers=min(8, len(sources) or 1)) as pool:
        for source, items, status in pool.map(work, sources):
            in_window = [
                item
                for item in items
                if item.published and window_start <= item.published <= window_end
            ]
            raw_items.extend(in_window)
            status_rows.append(
                {
                    "id": source["id"],
                    "name": source.get("name", source["id"]),
                    "status": status,
                    "count": len(in_window),
                }
            )
    print(f"\r抓取完成：{len(raw_items)} 条，用时 {time.time() - started:.0f}s")

    seen = load_seen(report_date)
    fresh = [item for item in raw_items if canonical_url(item.url) not in seen]
    items = build_items(fresh, window_end, config["keywords"])
    if args.limit:
        items = items[: args.limit]

    highlights, sections = split_sections(items, config["limits"], config["section_order"])
    selected = list(highlights) + [item for section in sections for item in section["items"]]

    report = {
        "date": report_date,
        "date_obj": datetime.fromisoformat(report_date).replace(tzinfo=tz),
        "generated_at": now,
        "window_start": window_start,
        "window_end": window_end,
        "source_total": len(sources),
        "source_ok": sum(1 for row in status_rows if row["status"].startswith("ok")),
        "total_fetched": len(raw_items),
        "total_deduped": len(items),
        "total_kept": len(selected),
        "sources": status_rows,
        "highlights": highlights,
        "sections": sections,
        "items": selected,
    }

    target = paths_for(report_date)
    target["dir"].mkdir(parents=True, exist_ok=True)
    target["items"].write_text(payload_json(report), encoding="utf-8")

    ai_count = 0
    if settings:
        insights, summary, _errors = enrich(report, config, settings)
        ai_count = len(insights)
        _write_ai_outputs(target, settings, insights, summary)

    render_day(report_date, config)

    print("")
    print(f"✓ {report_date} 日报已生成（精选 {len(selected)} 条）")
    print(f"  网页  {target['html']}")
    print(f"  正文  {target['md']}")
    print(f"  数据  {target['items']}")
    print(
        f"  来源  {report['source_ok']}/{len(sources)} 成功 · 抓取 {report['total_fetched']} 条 · "
        f"去重 {report['total_deduped']} 条 · 用时 {time.time() - started:.0f}s"
    )
    if ai_count:
        print(f"  AI    {ai_count} 条点评 + 今日速览已写入")
    for row in status_rows:
        if not row["status"].startswith("ok"):
            print(f"  ! {row['id']}: {row['status']}")
    for item in highlights[:5]:
        print(f"  · {item.title}")
    if not ai_count and not target["insight"].exists():
        print("")
        print("  提示：运行 `ai-daily auth` 配置 API Key 后，可自动生成点评和速览")
    if args.open:
        open_path(target["html"])
    return 0


def _write_ai_outputs(target: dict[str, Path], settings: dict, insights: dict, summary: str | None) -> None:
    if insights:
        payload = {
            "model": settings.get("model", ""),
            "generated_at": datetime.now().isoformat(timespec="seconds"),
            "items": insights,
        }
        target["insight"].write_text(
            json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8"
        )
    if summary:
        target["summary"].write_text(summary.strip() + "\n", encoding="utf-8")


def _report_from_payload(day: str, payload: dict, config: dict) -> dict:
    tz = get_timezone(config.get("timezone", "Asia/Shanghai"))
    items = [item_from_dict(row) for row in payload.get("items", [])]
    by_id = {item.id: item for item in items}
    highlights = [by_id[row["id"]] for row in payload.get("highlights", []) if row["id"] in by_id]
    sections = []
    for section in payload.get("sections", []):
        picked = [by_id[item_id] for item_id in section.get("ids", []) if item_id in by_id]
        if picked:
            sections.append(
                {"key": section["key"], "items": picked, "total": section.get("total", len(picked))}
            )
    return {
        "date": payload["date"],
        "date_obj": datetime.fromisoformat(payload["date"]).replace(tzinfo=tz),
        "generated_at": datetime.fromisoformat(payload["generated_at"]),
        "window_start": datetime.fromisoformat(payload["window_start"]),
        "window_end": datetime.fromisoformat(payload["window_end"]),
        "source_total": len(payload.get("sources", [])),
        "source_ok": sum(
            1 for row in payload.get("sources", []) if str(row.get("status", "")).startswith("ok")
        ),
        "total_fetched": payload.get("total_fetched", 0),
        "total_deduped": payload.get("total_deduped", 0),
        "total_kept": payload.get("total_kept", len(items)),
        "sources": payload.get("sources", []),
        "highlights": highlights,
        "sections": sections,
        "items": items,
        "insight_count": 0,
    }


def render_day(day: str, config: dict, sort_mode: str = "auto") -> tuple[Path, Path, int]:
    """读取 items.json + insight.json + summary.md，渲染 report.md 和 report.html。"""
    target = paths_for(day)
    if not target["items"].exists():
        raise FileNotFoundError(f"缺少条目数据：{target['items']}")

    payload = json.loads(target["items"].read_text(encoding="utf-8-sig"))
    report = _report_from_payload(day, payload, config)

    summary, insights, warnings = load_insight(target["insight"])
    if not summary and target["summary"].exists():
        summary = target["summary"].read_text(encoding="utf-8").strip() or None
    applied = apply_insights(report["items"], insights)
    report["insight_count"] = applied

    if sort_mode == "auto":
        sort_mode = "importance" if applied else "score"
    if sort_mode == "importance" and applied:
        _sort_items(report["highlights"], "importance")
        for section in report["sections"]:
            _sort_items(section["items"], "importance")
    for warning in warnings[:5]:
        print(f"  ! insight: {warning}", file=sys.stderr)

    target["md"].write_text(render_markdown(report, config, summary), encoding="utf-8")
    target["html"].write_text(render_html(report, config, summary), encoding="utf-8")
    write_index()
    return target["md"], target["html"], applied


def cmd_review(args: argparse.Namespace) -> int:
    """不重新抓取，直接用 AI 重新生成点评和速览。"""
    config = load_config()
    day = args.date or latest_day()
    if not day:
        print("还没有任何日报，先运行 ai-daily 生成一期。", file=sys.stderr)
        return 1
    target = paths_for(day)
    if not target["items"].exists():
        print(f"找不到 {target['items']}", file=sys.stderr)
        return 1
    settings = ensure_api_key(config)
    if not settings:
        print("未配置 API Key：运行 `ai-daily auth` 配置后重试。", file=sys.stderr)
        return 1

    payload = json.loads(target["items"].read_text(encoding="utf-8-sig"))
    report = _report_from_payload(day, payload, config)
    insights, summary, errors = enrich(report, config, settings)
    _write_ai_outputs(target, settings, insights, summary)
    md_path, html_path, applied = render_day(day, config)
    print(f"✓ {day} 已重新生成：{applied} 条点评")
    print(f"  网页  {html_path}")
    print(f"  正文  {md_path}")
    if errors:
        print(f"  ! 有 {len(errors)} 个批次失败，详见上方提示", file=sys.stderr)
    return 0


def cmd_auth(config: dict, args: argparse.Namespace) -> int:
    if args.status:
        auth_status(config)
        return 0
    return prompt_auth(config, args.key)


def cmd_render(args: argparse.Namespace) -> int:
    config = load_config()
    day = args.date or latest_day()
    if not day:
        print("还没有任何日报，先运行 ai-daily 生成一期。", file=sys.stderr)
        return 1
    try:
        md_path, html_path, applied = render_day(day, config, args.sort)
    except FileNotFoundError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    print(f"✓ 已重新渲染 {day}（{applied} 条带 agent 洞察）")
    print(f"  网页  {html_path}")
    print(f"  正文  {md_path}")
    if args.open:
        open_path(html_path)
    return 0


def cmd_open(args: argparse.Namespace) -> int:
    """打开归档首页，或指定日期的网页版。"""
    if args.date:
        target = paths_for(args.date)
        if not target["html"].exists():
            print(f"找不到 {target['html']}", file=sys.stderr)
            return 1
        open_path(target["html"])
        print(f"已打开 {target['html']}")
        return 0

    index = index_path()
    if not index.exists():
        write_index()
    if not index.exists():
        print("还没有任何日报，先运行 ai-daily 生成一期。", file=sys.stderr)
        return 1
    open_path(index)
    print(f"已打开 {index}")
    return 0


def cmd_brief(args: argparse.Namespace) -> int:
    """输出紧凑条目清单，方便 agent 一次性读完后写 insight.json。"""
    day = args.date or latest_day()
    if not day:
        print("还没有任何日报。", file=sys.stderr)
        return 1
    target = paths_for(day)
    if not target["items"].exists():
        print(f"找不到 {target['items']}", file=sys.stderr)
        return 1
    payload = json.loads(target["items"].read_text(encoding="utf-8-sig"))
    highlight_ids = {row["id"] for row in payload.get("highlights", [])}
    print(f"# {day} · 共 {payload.get('total_kept', 0)} 条")
    print("# 字段：id | 栏目 | 来源 | 标题 | 摘要")
    for row in payload.get("items", []):
        mark = "★" if row["id"] in highlight_ids else " "
        category = row.get("category", "")
        summary = (row.get("summary") or "").replace("\n", " ")[:140]
        print(f"{mark} {row['id']} | {category} | {row.get('source_name', '')} | {row['title']}")
        if summary:
            print(f"    {summary}")
    return 0


# ---------------------------------------------------------------- 入口


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ai-daily",
        description="抓取 AI 领域新进展，生成中文日报（Markdown + 网页）。",
        epilog="直接运行 `ai-daily` 即可生成今天的日报。",
    )
    parser.add_argument("--version", action="version", version=f"ai-daily {__version__}")
    sub = parser.add_subparsers(dest="command")

    run = sub.add_parser("run", help="抓取并生成日报")
    run.add_argument("--date", help="报告日期 YYYY-MM-DD（默认今天）")
    run.add_argument("--at", help="统计截止时间，如 2026-12-12T08:00")
    run.add_argument("--hours", type=int, help="统计窗口小时数（默认配置 26）")
    run.add_argument("--limit", type=int, help="精选条数上限")
    run.add_argument("--source", action="append", help="只跑指定来源 id，可重复")
    run.add_argument("--open", action="store_true", help="生成后打开网页")
    run.add_argument("--no-ai", action="store_true", help="跳过 AI 调用（沿用已有点评/速览）")

    review = sub.add_parser("review", help="不重新抓取，用 AI 重新生成点评和速览")
    review.add_argument("--date", help="报告日期（默认最近一期）")

    auth = sub.add_parser("auth", help="配置或查看 DeepSeek API Key")
    auth.add_argument("--key", help="直接提供 API Key（非交互）")
    auth.add_argument("--status", action="store_true", help="查看当前配置与状态")

    render = sub.add_parser("render", help="用已有数据 + insight.json 重新渲染")
    render.add_argument("--date", help="报告日期 YYYY-MM-DD（默认最近一期）")
    render.add_argument(
        "--sort",
        choices=("auto", "importance", "score"),
        default="auto",
        help="排序方式：auto 有 agent 洞察时按重要性，否则按分数",
    )
    render.add_argument("--open", action="store_true", help="渲染后打开网页")

    brief = sub.add_parser("brief", help="输出精简条目清单（供 agent 写洞察）")
    brief.add_argument("--date", help="报告日期（默认最近一期）")

    opener = sub.add_parser("open", help="打开归档首页或某期网页")
    opener.add_argument("--date", help="打开指定日期（默认归档首页）")

    sub.add_parser("sources", help="列出已配置来源")
    return parser


def normalize_argv(argv: list[str]) -> list[str]:
    if not argv:
        return ["run"]
    if argv[0] in COMMANDS or argv[0] in ("-h", "--help", "--version"):
        return argv
    return ["run", *argv]


def main(argv: list[str] | None = None) -> int:
    _reconfigure_stdio()
    args = build_parser().parse_args(normalize_argv(list(argv or sys.argv[1:])))
    config = load_config()
    if args.command == "sources":
        return cmd_sources(config)
    if args.command == "brief":
        return cmd_brief(args)
    if args.command == "open":
        return cmd_open(args)
    if args.command == "auth":
        return cmd_auth(config, args)
    if args.command == "review":
        return cmd_review(args)
    if args.command == "render":
        return cmd_render(args)
    return cmd_run(args)
