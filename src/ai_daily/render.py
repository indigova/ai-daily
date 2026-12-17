"""渲染层：Markdown / 独立 HTML / 归档索引页。"""

from __future__ import annotations

import html
import re
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from .insight import OUTLOOK_LABELS
from .pipeline import Item


def get_timezone(name: str):
    try:
        return ZoneInfo(name)
    except (ZoneInfoNotFoundError, ValueError):
        return timezone(timedelta(hours=8), "UTC+08:00")


def fmt_date_cn(day: datetime) -> str:
    return f"{day.year}年{day.month}月{day.day}日"


def fmt_time(moment: datetime | None, tz) -> str:
    if not moment:
        return "时间未知"
    return moment.astimezone(tz).strftime("%H:%M")


def _weekday_cn(day: datetime) -> str:
    return "一二三四五六日"[day.weekday()]


def _esc_md(text: str) -> str:
    return text.replace("[", "\\[").replace("]", "\\]")


def _meta_line(item: Item, tz) -> str:
    bits = [item.source_name, fmt_time(item.published, tz)]
    if item.extra.get("arxiv_id"):
        bits.append(f"arXiv:{item.extra['arxiv_id']}")
    points = item.extra.get("hn_points") or item.points
    if points:
        bits.append(f"HN {points} 分")
    if item.authors:
        bits.append(item.authors)
    if item.importance:
        bits.append(f"重要性 {'★' * item.importance}{'☆' * (5 - item.importance)}")
    if item.outlook and item.outlook in OUTLOOK_LABELS:
        bits.append(f"前景 {OUTLOOK_LABELS[item.outlook]}")
    also = item.extra.get("also_on") or []
    if also:
        bits.append("另见 " + "、".join(also))
    if item.source_id == "hn" and item.extra.get("hn_url") and item.url != item.extra["hn_url"]:
        bits.append(f"[HN 讨论]({item.extra['hn_url']})")
    return " · ".join(bits)


def render_markdown(report: dict, config: dict, summary: str | None = None) -> str:
    tz = get_timezone(config.get("timezone", "Asia/Shanghai"))
    titles = config["section_titles"]
    day = report["date_obj"]
    lines: list[str] = []
    lines.append(f"# AI 日报 · {fmt_date_cn(day)}")
    lines.append("")
    lines.append(
        f"> {report['date']}（周{_weekday_cn(day)}）｜统计窗口 "
        f"{report['window_start'].astimezone(tz).strftime('%m-%d %H:%M')} → "
        f"{report['window_end'].astimezone(tz).strftime('%m-%d %H:%M')}｜"
        f"来源 {report['source_ok']}/{report['source_total']} 个｜"
        f"抓取 {report['total_fetched']} 条 · 去重 {report['total_deduped']} 条 · "
        f"精选 {report['total_kept']} 条"
    )
    lines.append("")
    lines.append("## 今日速览")
    lines.append("")
    lines.append("<!-- agent:summary:begin -->")
    if summary and summary.strip():
        lines.append(summary.strip())
    elif report["highlights"]:
        for item in report["highlights"]:
            lines.append(f"- **{_esc_md(item.title)}**（{item.source_name}）")
    else:
        lines.append("_今日暂未抓取到符合条件的条目。_")
    lines.append("<!-- agent:summary:end -->")
    lines.append("")

    for section in report["sections"]:
        lines.append(f"## {titles.get(section['key'], section['key'])}")
        lines.append("")
        if section["total"] > len(section["items"]):
            lines.append(f"*共 {section['total']} 条，展示前 {len(section['items'])} 条*")
            lines.append("")
        for index, item in enumerate(section["items"], start=1):
            lines.append(f"{index}. **[{_esc_md(item.title)}]({item.url})**")
            lines.append(f"   {_meta_line(item, tz)}")
            if item.note:
                lines.append(f"   **点评**：{item.note}")
            if item.summary:
                lines.append(f"   {item.summary}")
            lines.append("")

    lines.append("## 来源状态")
    lines.append("")
    lines.append("| 来源 | 状态 | 条数 |")
    lines.append("| --- | --- | --- |")
    for source in report["sources"]:
        lines.append(f"| {source['name']} | {source['status']} | {source['count']} |")
    lines.append("")
    lines.append(
        f"*自动生成于 {report['generated_at'].astimezone(tz).strftime('%Y-%m-%d %H:%M')}，"
        f"共抓取 {report['total_fetched']} 条原始条目"
        + (f"；其中 {report.get('insight_count', 0)} 条附 agent 点评" if report.get("insight_count") else "")
        + "。*"
    )
    lines.append("")
    return "\n".join(lines)


def _inline_md(text: str) -> str:
    text = html.escape(text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2">\1</a>', text)
    return text


def summary_to_html(summary: str) -> str:
    """把简报文本（段落 + 无序列表）转成 HTML，支持 **粗体**、`代码`、[链接](url)。"""
    blocks: list[str] = []
    bullets: list[str] = []

    def flush() -> None:
        if bullets:
            items = "".join(f"<li>{bullet}</li>" for bullet in bullets)
            blocks.append(f'<ul class="summary">{items}</ul>')
            bullets.clear()

    for line in summary.splitlines():
        line = line.strip()
        if not line:
            flush()
            continue
        if line.startswith(("- ", "* ")):
            bullets.append(_inline_md(line[2:]))
        else:
            flush()
            blocks.append(f"<p>{_inline_md(line)}</p>")
    flush()
    return "\n".join(blocks)


HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>AI 日报 · {date}</title>
<style>
:root {{
  --bg: #faf8f5;
  --card: #ffffff;
  --ink: #1c1a17;
  --muted: #6f6a63;
  --line: #e7e1d8;
  --accent: #c2410c;
  --accent-soft: #fdece3;
  --ok: #15803d;
  --warn: #b45309;
  --bad: #b91c1c;
}}
@media (prefers-color-scheme: dark) {{
  :root {{
    --bg: #111110;
    --card: #1a1917;
    --ink: #ece8e1;
    --muted: #a29b91;
    --line: #2e2b27;
    --accent: #fb923c;
    --accent-soft: #33201483;
    --ok: #4ade80;
    --warn: #fbbf24;
    --bad: #f87171;
  }}
}}
* {{ box-sizing: border-box; }}
body {{
  margin: 0; background: var(--bg); color: var(--ink);
  font-family: "Noto Sans SC", "PingFang SC", "Microsoft YaHei", system-ui, -apple-system, sans-serif;
  line-height: 1.7;
}}
.wrap {{ max-width: 880px; margin: 0 auto; padding: 48px 24px 80px; }}
header.top {{ border-bottom: 2px solid var(--ink); padding-bottom: 20px; margin-bottom: 12px; }}
.eyebrow {{ font-size: 12px; letter-spacing: .22em; text-transform: uppercase; color: var(--accent); font-weight: 700; }}
h1 {{ font-size: 40px; line-height: 1.15; margin: 6px 0 10px; letter-spacing: -.02em; }}
.sub {{ color: var(--muted); font-size: 14px; }}
.chips {{ display: flex; flex-wrap: wrap; gap: 8px; margin: 22px 0 34px; }}
.chips a {{
  font-size: 13px; color: var(--ink); text-decoration: none;
  border: 1px solid var(--line); background: var(--card);
  padding: 5px 12px; border-radius: 999px;
}}
.chips a:hover {{ border-color: var(--accent); color: var(--accent); }}
h2 {{
  font-size: 13px; letter-spacing: .18em; text-transform: uppercase;
  margin: 46px 0 18px; padding-bottom: 8px; border-bottom: 1px solid var(--line);
  color: var(--accent); font-weight: 700;
}}
.highlights {{ list-style: none; padding: 0; margin: 0; }}
.highlights li {{ display: flex; gap: 14px; padding: 12px 0; border-bottom: 1px dashed var(--line); }}
.highlights .n {{ color: var(--accent); font-weight: 700; font-variant-numeric: tabular-nums; min-width: 20px; }}
.highlights a {{ color: var(--ink); text-decoration: none; font-weight: 600; }}
.highlights a:hover {{ color: var(--accent); }}
.summary {{ margin: 0; padding-left: 20px; }}
.summary li {{ margin: 7px 0; }}
.muted {{ color: var(--muted); font-size: 14px; }}
.badge {{ border: 1px solid var(--line); border-radius: 999px; padding: 1px 8px; font-size: 12px; }}
.badge.imp {{ color: var(--accent); border-color: currentColor; letter-spacing: 1px; }}
.badge.outlook-positive {{ color: #16a34a; border-color: #16a34a; }}
.badge.outlook-negative {{ color: #dc2626; border-color: #dc2626; }}
.badge.outlook-mixed {{ color: #d97706; border-color: #d97706; }}
.badge.outlook-neutral {{ color: var(--muted); border-color: var(--line); }}
.note {{
  margin: 8px 0 0; padding: 8px 12px; font-size: 14.5px;
  background: var(--accent-soft); border-left: 3px solid var(--accent);
  border-radius: 0 6px 6px 0;
}}
.note .tag {{ color: var(--accent); font-weight: 700; margin-right: 8px; font-size: 12.5px; }}
code {{ background: var(--accent-soft); padding: 1px 5px; border-radius: 4px; font-size: .92em; }}
.item {{ padding: 18px 0; border-bottom: 1px solid var(--line); }}
.item:last-child {{ border-bottom: none; }}
.item h3 {{ font-size: 18px; line-height: 1.45; margin: 0 0 6px; }}
.item h3 a {{ color: var(--ink); text-decoration: none; }}
.item h3 a:hover {{ color: var(--accent); text-decoration: underline; text-underline-offset: 3px; }}
.meta {{ font-size: 12.5px; color: var(--muted); display: flex; flex-wrap: wrap; gap: 10px; margin-bottom: 8px; }}
.meta .src {{ color: var(--accent); font-weight: 600; }}
.item p {{ margin: 0; font-size: 15px; color: var(--ink); opacity: .88; }}
.item p a, .summary a {{ color: var(--accent); text-decoration: underline; text-underline-offset: 2px; }}
.foot {{ margin-top: 48px; padding-top: 18px; border-top: 1px solid var(--line); font-size: 13px; color: var(--muted); }}
table {{ width: 100%; border-collapse: collapse; font-size: 13px; }}
th, td {{ text-align: left; padding: 7px 10px; border-bottom: 1px solid var(--line); }}
th {{ color: var(--muted); font-weight: 600; }}
.ok {{ color: var(--ok); }}
.warn {{ color: var(--warn); }}
.bad {{ color: var(--bad); }}
@media (max-width: 560px) {{
  .wrap {{ padding: 30px 16px 60px; }}
  h1 {{ font-size: 30px; }}
}}
@media print {{
  body {{ background: #fff; }}
  .chips {{ display: none; }}
}}
</style>
</head>
<body>
<div class="wrap">
<header class="top">
  <div class="eyebrow">AI DAILY · {date}</div>
  <h1>AI 日报 · {date_cn}</h1>
</header>
{body}
</div>
</body>
</html>
"""


def render_html(report: dict, config: dict, summary: str | None = None) -> str:
    tz = get_timezone(config.get("timezone", "Asia/Shanghai"))
    titles = config["section_titles"]
    day = report["date_obj"]

    chips = ['<a href="#summary">今日速览</a>']
    for section in report["sections"]:
        chips.append(f'<a href="#{section["key"]}">{titles.get(section["key"], section["key"])}</a>')

    parts: list[str] = []
    parts.append(
        f'<div class="sub">周{_weekday_cn(day)} ｜ 统计窗口 '
        f'{report["window_start"].astimezone(tz).strftime("%m-%d %H:%M")} → '
        f'{report["window_end"].astimezone(tz).strftime("%m-%d %H:%M")} ｜ '
        f'来源 {report["source_ok"]}/{report["source_total"]} ｜ '
        f'抓取 {report["total_fetched"]} · 去重 {report["total_deduped"]} · '
        f'精选 {report["total_kept"]} 条</div>'
    )
    parts.append('<nav class="chips">' + "".join(chips) + "</nav>")

    parts.append('<h2 id="summary">今日速览</h2>')
    if summary and summary.strip():
        parts.append(summary_to_html(summary))
    elif not report["highlights"]:
        parts.append('<p class="muted">今日暂未抓取到符合条件的条目。</p>')
    else:
        parts.append('<ul class="highlights">')
        for index, item in enumerate(report["highlights"], start=1):
            parts.append(
                f'<li><span class="n">{index:02d}</span><a href="{html.escape(item.url)}">'
                f"{html.escape(item.title)}</a></li>"
            )
        parts.append("</ul>")

    for section in report["sections"]:
        parts.append(
            f'<h2 id="{section["key"]}">{html.escape(titles.get(section["key"], section["key"]))}</h2>'
        )
        for item in section["items"]:
            meta = [f'<span class="src">{html.escape(item.source_name)}</span>']
            meta.append(f"<span>{fmt_time(item.published, tz)}</span>")
            if item.extra.get("arxiv_id"):
                meta.append(f'<span>arXiv:{html.escape(item.extra["arxiv_id"])}</span>')
            if item.points:
                meta.append(f'<span>HN {item.points} 分</span>')
            if item.authors:
                meta.append(f"<span>{html.escape(item.authors)}</span>")
            if item.importance:
                stars = "★" * item.importance + "☆" * (5 - item.importance)
                meta.append(f'<span class="badge imp">重要性 {stars}</span>')
            if item.outlook in OUTLOOK_LABELS:
                meta.append(
                    f'<span class="badge outlook-{item.outlook}">前景 {OUTLOOK_LABELS[item.outlook]}</span>'
                )
            also = item.extra.get("also_on") or []
            if also:
                meta.append(f'<span>另见 {"、".join(html.escape(name) for name in also)}</span>')
            if (
                item.source_id == "hn"
                and item.extra.get("hn_url")
                and item.url != item.extra["hn_url"]
            ):
                meta.append(
                    f'<span><a href="{html.escape(item.extra["hn_url"])}">HN 讨论</a></span>'
                )
            note = (
                f'<p class="note"><span class="tag">点评</span>{html.escape(item.note)}</p>'
                if item.note
                else ""
            )
            summary = f"<p>{html.escape(item.summary)}</p>" if item.summary else ""
            parts.append(
                '<article class="item">'
                f'<h3><a href="{html.escape(item.url)}">{html.escape(item.title)}</a></h3>'
                f'<div class="meta">{"".join(meta)}</div>{note}{summary}</article>'
            )

    rows = []
    for source in report["sources"]:
        status = source["status"]
        cls = "ok" if status.startswith("ok") else ("warn" if status.startswith("cached") else "bad")
        rows.append(
            f'<tr><td>{html.escape(source["name"])}</td>'
            f'<td class="{cls}">{html.escape(status)}</td><td>{source["count"]}</td></tr>'
        )
    parts.append("<h2>来源状态</h2><table><thead><tr><th>来源</th><th>状态</th><th>条数</th></tr></thead><tbody>"
                 + "".join(rows) + "</tbody></table>")
    parts.append(
        f'<div class="foot">自动生成于 '
        f'{report["generated_at"].astimezone(tz).strftime("%Y-%m-%d %H:%M")} ｜ '
        f'共抓取 {report["total_fetched"]} 条原始条目 ｜ 去重 {report["total_deduped"]} 条 ｜ '
        f'精选 {report["total_kept"]} 条'
        + (f' ｜ {report["insight_count"]} 条附 agent 点评' if report.get("insight_count") else "")
        + "</div>"
    )

    return HTML_TEMPLATE.format(
        date=report["date"],
        date_cn=fmt_date_cn(day),
        weekday=_weekday_cn(day),
        body="\n".join(parts),
    )


def render_index(reports: list[dict]) -> str:
    """reports 为按日期倒序的 [{date, total, top}]，每期目录为 <date>/report.html。"""
    cards = []
    for row in reports:
        top = row.get("top") or {}
        top_html = (
            f'<a href="{html.escape(top.get("url", ""))}" target="_blank" rel="noopener">'
            f'{html.escape(top.get("title", ""))}</a>'
            if top
            else "—"
        )
        cards.append(
            '<div class="card">'
            f'<div class="head"><a class="date" href="{row["date"]}/report.html">{row["date"]}</a>'
            f'<span class="count">{row["total"]} 条</span></div>'
            f'<div class="top">{top_html}</div></div>'
        )
    return """<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>AI 日报归档</title>
<style>
:root{--bg:#faf8f5;--card:#fff;--ink:#1c1a17;--muted:#6f6a63;--line:#e7e1d8;--accent:#c2410c}
@media (prefers-color-scheme: dark){:root{--bg:#111110;--card:#1a1917;--ink:#ece8e1;--muted:#a29b91;--line:#2e2b27;--accent:#fb923c}}
*{box-sizing:border-box}
body{font-family:"Noto Sans SC","PingFang SC","Microsoft YaHei",system-ui,sans-serif;
background:var(--bg);color:var(--ink);max-width:880px;margin:0 auto;padding:48px 24px;line-height:1.7}
h1{font-size:34px;margin:0 0 6px;letter-spacing:-.02em}
p.sub{color:var(--muted);margin:0 0 30px;font-size:14px}
a{color:inherit;text-decoration:none}
.card{display:block;background:var(--card);border:1px solid var(--line);border-radius:12px;
padding:16px 18px;margin-bottom:12px;transition:border-color .15s}
.card:hover{border-color:var(--accent)}
.head{display:flex;align-items:baseline;gap:12px;margin-bottom:6px}
.date{font-size:20px;font-weight:700;font-variant-numeric:tabular-nums;color:var(--ink)}
.date:hover{color:var(--accent)}
.count{font-size:12.5px;color:var(--muted)}
.top{font-size:15px;color:var(--muted)}
.top a{color:var(--muted)}
.top a:hover{color:var(--accent);text-decoration:underline;text-underline-offset:3px}
</style></head><body>
<h1>AI 日报归档</h1>
<p class="sub">每天 08:00 自动生成 · Asia/Shanghai</p>
""" + "".join(cards) + "</body></html>"
