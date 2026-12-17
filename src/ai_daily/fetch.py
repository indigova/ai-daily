"""抓取层：RSS / Atom / arXiv / Hacker News。

只用标准库，方便在任何一台装了 Python 3.10+ 的机器上直接跑。
每个来源失败时会尝试读取本地缓存（24 小时内），保证日报不会因为一两个站点抽风而中断。
"""

from __future__ import annotations

import gzip
import html as html_lib
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zlib
from dataclasses import dataclass, field
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/125.0 Safari/537.36 ai-daily/1.0"
)

TAG_RE = re.compile(r"<[^>]+>")
WS_RE = re.compile(r"\s+")
TRAILING_NOISE = re.compile(
    r"((the post|the article) .*? appeared first on .*?$)|(continue reading.*?$)|(read more.*?$)",
    re.I,
)


@dataclass
class RawItem:
    """一条尚未打分、未去重的原始条目。"""

    title: str
    url: str
    source_id: str
    source_name: str
    published: datetime | None = None
    summary: str = ""
    category: str = "news"
    weight: float = 1.0
    points: int = 0
    comments: int = 0
    authors: str = ""
    extra: dict = field(default_factory=dict)


@dataclass
class FetchContext:
    since: datetime
    until: datetime
    timeout: int = 25
    cache_dir: Path | None = None


def http_get(url: str, ctx: FetchContext, retries: int = 2) -> tuple[bytes, str, str]:
    """返回 (body, content_type, final_url)。支持 gzip/deflate，429 退避重试。"""
    last_error: Exception | None = None
    for attempt in range(retries + 1):
        try:
            req = urllib.request.Request(
                url,
                headers={
                    "User-Agent": USER_AGENT,
                    "Accept": (
                        "application/rss+xml, application/atom+xml, application/xml, "
                        "text/xml, application/json;q=0.9, text/html;q=0.8, */*;q=0.7"
                    ),
                    "Accept-Language": "en,zh-CN;q=0.8",
                    "Accept-Encoding": "gzip, deflate",
                    "Connection": "close",
                },
            )
            with urllib.request.urlopen(req, timeout=ctx.timeout) as resp:
                body = resp.read()
                encoding = (resp.headers.get("Content-Encoding") or "").lower()
                if encoding == "gzip":
                    body = gzip.decompress(body)
                elif encoding == "deflate":
                    try:
                        body = zlib.decompress(body)
                    except zlib.error:
                        body = zlib.decompress(body, -zlib.MAX_WBITS)
                return body, resp.headers.get("Content-Type", ""), resp.geturl()
        except urllib.error.HTTPError as exc:
            last_error = exc
            if exc.code in (429, 500, 502, 503, 504) and attempt < retries:
                time.sleep(1.5 * (attempt + 1))
                continue
            raise
        except Exception as exc:  # noqa: BLE001 - 网络异常种类太多
            last_error = exc
            if attempt < retries:
                time.sleep(1.2 * (attempt + 1))
                continue
            raise
    raise last_error  # type: ignore[misc]


def decode_body(body: bytes, content_type: str) -> str:
    charset = ""
    match = re.search(r"charset=[\"']?([\w\-]+)", content_type or "", re.I)
    if match:
        charset = match.group(1)
    if not charset:
        head = body[:300].decode("ascii", "ignore")
        match = re.search(r"encoding=[\"']([\w\-]+)[\"']", head)
        if match:
            charset = match.group(1)
    if charset:
        try:
            return body.decode(charset)
        except (UnicodeDecodeError, LookupError):
            return body.decode(charset, "replace")
    return body.decode("utf-8", "replace")


def clean_text(raw: str | None, limit: int = 600) -> str:
    if not raw:
        return ""
    text = html_lib.unescape(raw)
    text = TAG_RE.sub(" ", text)
    text = text.replace("\u00a0", " ")
    text = WS_RE.sub(" ", text).strip()
    text = TRAILING_NOISE.sub("", text).strip()
    if limit and len(text) > limit:
        cut = text[: limit - 1]
        space = cut.rfind(" ")
        if space > limit - 40:
            cut = cut[:space]
        text = cut.rstrip(" ,;:.-") + "…"
    return text


LATEX_ACCENTS = {
    r"\^a": "â", r"\^e": "ê", r"\^i": "î", r"\^o": "ô", r"\^u": "û",
    r"\'a": "á", r"\'e": "é", r"\'i": "í", r"\'o": "ó", r"\'u": "ú",
    r"\`a": "à", r"\`e": "è", r"\`i": "ì", r"\`o": "ò", r"\`u": "ù",
    r"\"a": "ä", r"\"e": "ë", r"\"i": "ï", r"\"o": "ö", r"\"u": "ü",
    r"\~a": "ã", r"\~n": "ñ", r"\~o": "õ",
    r"\c{c}": "ç", r"\c{C}": "Ç",
}
LATEX_ACCENT_RE = re.compile("|".join(re.escape(key) for key in LATEX_ACCENTS))
LATEX_LEFTOVER_RE = re.compile(r"\\([^a-zA-Z])")


def delatex(text: str) -> str:
    """清理 arXiv 标题/作者里的 LaTeX 转义，例如 Corr\\^ea -> Corrêa。"""
    if "\\" not in text:
        return text
    text = LATEX_ACCENT_RE.sub(lambda match: LATEX_ACCENTS[match.group(0)], text)
    return LATEX_LEFTOVER_RE.sub(r"\1", text)


def parse_datetime(value: str | None) -> datetime | None:
    if not value:
        return None
    value = value.strip()
    for parser in (_parse_rfc822, _parse_iso):
        try:
            parsed = parser(value)
        except (TypeError, ValueError, OverflowError):
            continue
        if parsed is not None:
            if parsed.tzinfo is None:
                parsed = parsed.replace(tzinfo=timezone.utc)
            return parsed
    return None


def _parse_rfc822(value: str) -> datetime | None:
    return parsedate_to_datetime(value)


def _parse_iso(value: str) -> datetime | None:
    text = value.strip()
    if text.endswith("Z"):
        text = text[:-1] + "+00:00"
    text = text.replace(" ", "T", 1)
    # 允许 "2026-12-11T20:45:53.123+08:00"
    return datetime.fromisoformat(text)


def _localname(tag: str) -> str:
    return tag.rsplit("}", 1)[-1].lower()


def _find_text(node: ET.Element, names: tuple[str, ...]) -> str:
    for child in node:
        if _localname(child.tag) in names and (child.text or "").strip():
            return child.text.strip()
    return ""


def _link_of(node: ET.Element) -> str:
    for child in node:
        if _localname(child.tag) != "link":
            continue
        href = child.get("href")
        if href and child.get("rel", "alternate") in ("alternate", ""):
            return href.strip()
        if child.text and child.text.strip().startswith("http"):
            return child.text.strip()
    for name in ("guid", "id", "link"):
        value = _find_text(node, (name,))
        if value.startswith("http"):
            return value
    return ""


def _authors_of(node: ET.Element) -> str:
    names: list[str] = []
    for child in node:
        if _localname(child.tag) in ("creator", "author", "name"):
            text = (child.text or "").strip()
            if text and text not in names:
                names.append(text)
        elif _localname(child.tag) == "author":
            for sub in child:
                if _localname(sub.tag) == "name" and (sub.text or "").strip():
                    names.append(sub.text.strip())
    if not names:
        return ""
    shown = names[:2]
    suffix = " 等" if len(names) > 2 else ""
    return ", ".join(shown) + suffix


def parse_feed(text: str, source: dict) -> list[RawItem]:
    """解析 RSS 2.0 / Atom，顺带兼容少量不规范站点。"""
    try:
        root = ET.fromstring(text)
    except ET.ParseError:
        return _parse_feed_by_regex(text, source)

    nodes = [el for el in root.iter() if _localname(el.tag) in ("item", "entry")]
    items: list[RawItem] = []
    for node in nodes:
        title = clean_text(_find_text(node, ("title",)), limit=300)
        if not title:
            continue
        link = _link_of(node)
        summary = clean_text(
            _find_text(node, ("description", "summary", "content", "encoded")), limit=500
        )
        published = parse_datetime(
            _find_text(node, ("pubdate", "published", "updated", "date", "created"))
        )
        items.append(
            RawItem(
                title=title,
                url=link,
                source_id=source["id"],
                source_name=source.get("name", source["id"]),
                published=published,
                summary=summary,
                category=source.get("category", "news"),
                weight=float(source.get("weight", 1.0)),
                authors=_authors_of(node),
                extra={"arxiv_id": _arxiv_id(link, node)},
            )
        )
    return items


def _parse_feed_by_regex(text: str, source: dict) -> list[RawItem]:
    """极简兜底解析：只抓 <item> 里的标题/链接/时间。"""
    items: list[RawItem] = []
    for block in re.findall(r"<item\b.*?</item>", text, re.S | re.I)[:60]:
        title = re.search(r"<title[^>]*>(?:<!\[CDATA\[)?(.*?)(?:\]\]>)?</title>", block, re.S)
        link = re.search(r"<link[^>]*>(?:<!\[CDATA\[)?(.*?)(?:\]\]>)?</link>", block, re.S)
        date = re.search(r"<pubDate[^>]*>(.*?)</pubDate>", block, re.S)
        if not title:
            continue
        items.append(
            RawItem(
                title=clean_text(title.group(1), limit=300),
                url=(link.group(1).strip() if link else ""),
                source_id=source["id"],
                source_name=source.get("name", source["id"]),
                published=parse_datetime(date.group(1) if date else None),
                category=source.get("category", "news"),
                weight=float(source.get("weight", 1.0)),
            )
        )
    return items


def _arxiv_id(url: str, node: ET.Element) -> str:
    match = re.search(r"arxiv\.org/abs/([\w.\-]+)", url or "")
    if match:
        return match.group(1)
    guid = _find_text(node, ("guid", "id"))
    match = re.search(r"arxiv\.org/abs/([\w.\-]+)", guid or "")
    return match.group(1) if match else ""


def fetch_arxiv(source: dict, ctx: FetchContext) -> list[RawItem]:
    body, content_type, _ = http_get(source["url"], ctx)
    items = parse_feed(decode_body(body, content_type), source)
    cleaned: list[RawItem] = []
    for item in items:
        # arXiv RSS 的 description 以 "arXiv:2412.01234v1 Announce Type: -cross Abstract: ..." 开头
        summary = item.summary
        summary = re.sub(r"^\s*arXiv:\S+\s*", "", summary)
        summary = re.sub(r"^Announce Type:\s*[-\w]+\s*", "", summary)
        summary = re.sub(r"^Abstract:\s*", "", summary)
        item.title = delatex(item.title)
        item.authors = delatex(item.authors)
        if item.authors.count(",") > 1:
            names = [name.strip() for name in item.authors.split(",") if name.strip()]
            item.authors = ", ".join(names[:2]) + (" 等" if len(names) > 2 else "")
        item.summary = delatex(clean_text(summary, limit=260))
        item.category = "research"
        cleaned.append(item)
    return cleaned


def fetch_hn(source: dict, ctx: FetchContext) -> list[RawItem]:
    """Hacker News 通过 Algolia 搜索接口获取高热度讨论。"""
    since_ts = int(ctx.since.timestamp())
    min_points = int(source.get("min_points", 30))
    queries = source.get("queries") or [source.get("query", "AI")]
    hits_per_page = int(source.get("hits_per_page", 40))
    items: list[RawItem] = []
    seen: set[str] = set()
    for query in queries:
        params = urllib.parse.urlencode(
            {
                "query": query,
                "tags": "story",
                "numericFilters": f"created_at_i>{since_ts},points>{min_points}",
                "hitsPerPage": str(hits_per_page),
            }
        )
        body, content_type, _ = http_get(
            f"https://hn.algolia.com/api/v1/search_by_date?{params}", ctx
        )
        payload = json.loads(decode_body(body, content_type))
        for hit in payload.get("hits", []):
            object_id = str(hit.get("objectID") or "")
            if not object_id or object_id in seen:
                continue
            seen.add(object_id)
            title = clean_text(hit.get("title") or "", limit=300)
            if not title:
                continue
            if re.match(r"^(ask|tell)\s+hn\b", title, re.I):
                continue
            link = hit.get("url") or f"https://news.ycombinator.com/item?id={object_id}"
            created = hit.get("created_at_i")
            published = (
                datetime.fromtimestamp(int(created), tz=timezone.utc) if created else None
            )
            items.append(
                RawItem(
                    title=title,
                    url=link,
                    source_id=source["id"],
                    source_name=source.get("name", "Hacker News"),
                    published=published,
                    summary="",
                    category="community",
                    weight=float(source.get("weight", 1.0)),
                    points=int(hit.get("points") or 0),
                    comments=int(hit.get("num_comments") or 0),
                    extra={"hn_id": object_id, "hn_url": f"https://news.ycombinator.com/item?id={object_id}"},
                )
            )
    return items


def fetch_source(source: dict, ctx: FetchContext) -> tuple[list[RawItem], str]:
    """抓取单个来源，返回 (条目, 状态说明)。失败时回退到本地缓存。"""
    kind = source.get("type", "rss")
    try:
        if kind == "arxiv":
            items = fetch_arxiv(source, ctx)
        elif kind == "hn":
            items = fetch_hn(source, ctx)
        else:
            body, content_type, _ = http_get(source["url"], ctx)
            items = parse_feed(decode_body(body, content_type), source)
        _write_cache(source["id"], items, ctx)
        return items, f"ok {len(items)}"
    except Exception as exc:  # noqa: BLE001
        cached = _read_cache(source["id"], ctx)
        if cached:
            return cached, f"cached {len(cached)} ({type(exc).__name__})"
        return [], f"failed: {type(exc).__name__}: {str(exc)[:90]}"


def _cache_path(source_id: str, ctx: FetchContext) -> Path | None:
    if not ctx.cache_dir:
        return None
    return Path(ctx.cache_dir) / f"{source_id}.json"


def _write_cache(source_id: str, items: list[RawItem], ctx: FetchContext) -> None:
    path = _cache_path(source_id, ctx)
    if not path:
        return
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        payload = {
            "saved_at": time.time(),
            "items": [
                {
                    "title": item.title,
                    "url": item.url,
                    "source_id": item.source_id,
                    "source_name": item.source_name,
                    "published": item.published.isoformat() if item.published else None,
                    "summary": item.summary,
                    "category": item.category,
                    "weight": item.weight,
                    "points": item.points,
                    "comments": item.comments,
                    "authors": item.authors,
                    "extra": item.extra,
                }
                for item in items
            ],
        }
        path.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
    except OSError:
        pass


def _read_cache(source_id: str, ctx: FetchContext) -> list[RawItem]:
    path = _cache_path(source_id, ctx)
    if not path or not path.exists():
        return []
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return []
    if time.time() - payload.get("saved_at", 0) > 24 * 3600:
        return []
    items: list[RawItem] = []
    for row in payload.get("items", []):
        items.append(
            RawItem(
                title=row["title"],
                url=row["url"],
                source_id=row["source_id"],
                source_name=row["source_name"],
                published=parse_datetime(row.get("published")),
                summary=row.get("summary", ""),
                category=row.get("category", "news"),
                weight=float(row.get("weight", 1.0)),
                points=int(row.get("points", 0)),
                comments=int(row.get("comments", 0)),
                authors=row.get("authors", ""),
                extra=row.get("extra", {}),
            )
        )
    return items
