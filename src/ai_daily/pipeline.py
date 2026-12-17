"""打分、分类、去重与分栏。"""

from __future__ import annotations

import hashlib
import math
import re
import urllib.parse
from dataclasses import asdict, dataclass, field
from datetime import datetime
from difflib import SequenceMatcher

from .fetch import RawItem

TRACKING_PARAMS = re.compile(
    r"^(utm_\w+|ref|ref_src|source|fbclid|gclid|mc_cid|mc_eid|spm|share|from)$", re.I
)

# 分类规则按优先级匹配，命中即停。
CATEGORY_RULES: list[tuple[str, re.Pattern]] = [
    (
        "business",
        re.compile(
            r"\b(funding|fundraise|raises?|raised|acquisition|acquires?|acquired|merger|"
            r"ipo|valuation|invest(s|ment|ors?)?|partnership|deal|lawsuit|sues?|sued|"
            r"antitrust|regulat(or|ion|ors)|policy|ban(s|ned)?|copyright|court|hiring|"
            r"layoffs?|revenue|earnings|stock|subscri\w+|pricing|price hike|"
            r"nationaliz\w*|white house|congress|senate|government|military|"
            r"export control|chip war|tariff|sanction)\b",
            re.I,
        ),
    ),
    (
        "opensource",
        re.compile(
            r"(open[\s-]?source|open[\s-]?weights|github|hugging\s?face|repository|"
            r"\brepo\b|fine[\s-]?tun(e|ing)|local(ly)? run|quantiz|llama\.cpp|ollama|"
            r"\bsdk\b|\bcli\b|api access)",
            re.I,
        ),
    ),
    (
        "product",
        re.compile(
            r"\b(launch(es|ed|ing)?|releas(es|ed|ing)|unveil(s|ed)?|announc(es|ed|ing)|"
            r"introduc(es|ed|ing)|rolls? out|now available|general availability|"
            r"update(s|d)?|upgrade(s|d)?|new (model|feature|version|tool)|"
            r"gpt-?\d|claude|gemini|llama|grok|mistral|deepseek|qwen|sora|o[1-9]\b|"
            r"chatgpt|copilot|midjourney|stable diffusion|veo|imagen)\b",
            re.I,
        ),
    ),
    (
        "research",
        re.compile(
            r"\b(paper|preprint|study|studies|benchmark(s|ing)?|dataset|arxiv|"
            r"researchers?|scaling law|interpretability|fine-tuning method|"
            r"reinforcement learning|transformer|diffusion model|evaluation|ablation)\b",
            re.I,
        ),
    ),
]

# 用于把"同一件事被多家媒体报道"聚成一条：识别模型名 + 版本号。
MODEL_RE = re.compile(
    r"\b(gpt|claude|gemini|llama|grok|qwen|deepseek|mistral|sora|veo|imagen|midjourney)\b"
    r"(?:[\s\-]?(\d+(?:\.\d+)*))?",
    re.I,
)


@dataclass
class Item:
    title: str
    url: str
    source_id: str
    source_name: str
    published: datetime | None
    summary: str = ""
    category: str = "news"
    weight: float = 1.0
    points: int = 0
    comments: int = 0
    authors: str = ""
    extra: dict = field(default_factory=dict)
    score: float = 0.0
    id: str = ""
    importance: int = 0
    outlook: str = ""
    note: str = ""


def canonical_url(url: str) -> str:
    if not url:
        return ""
    try:
        parts = urllib.parse.urlsplit(url.strip())
    except ValueError:
        return url.strip()
    query = [
        (k, v)
        for k, v in urllib.parse.parse_qsl(parts.query, keep_blank_values=False)
        if not TRACKING_PARAMS.match(k)
    ]
    host = parts.netloc.lower()
    if host.startswith("www."):
        host = host[4:]
    path = parts.path.rstrip("/") or "/"
    return urllib.parse.urlunsplit(
        (parts.scheme or "https", host, path, urllib.parse.urlencode(query), "")
    )


def title_key(title: str) -> str:
    return re.sub(r"[^0-9a-z\u4e00-\u9fff]+", "", title.lower())[:90]


def title_tokens(title: str) -> set[str]:
    return set(re.findall(r"[a-z0-9]{3,}", title.lower()))


def classify(item: Item) -> str:
    if item.source_id == "hn":
        return "community"
    haystack = f"{item.title} {item.summary[:300]}"
    for category, pattern in CATEGORY_RULES:
        if pattern.search(haystack):
            return category
    return item.category if item.category in ("research", "news") else "news"


def score_item(item: Item, now: datetime, keywords: dict[str, int]) -> float:
    hours = 0.0
    if item.published:
        hours = max(0.0, (now - item.published).total_seconds() / 3600.0)
    recency = max(0.0, 12.0 - hours / 2.0)
    keyword_bonus = 0.0
    lowered = item.title.lower()
    for word, weight in keywords.items():
        if word in lowered:
            keyword_bonus += weight
    keyword_bonus = min(keyword_bonus, 10.0)
    popularity = min(8.0, math.log2(1 + item.points)) if item.points else 0.0
    return round(item.weight * 10.0 + recency + keyword_bonus + popularity, 2)


def _similar(a: str, b: str) -> bool:
    if not a or not b:
        return False
    if a == b:
        return True
    if len(a) < 18 or len(b) < 18:
        return False
    return SequenceMatcher(None, a, b).ratio() >= 0.9


def build_items(
    raw_items: list[RawItem], now: datetime, keywords: dict[str, int]
) -> list[Item]:
    """时间过滤 + 打分 + 跨来源去重，返回按分数降序的条目。"""
    items: list[Item] = []
    for raw in raw_items:
        if raw.published and raw.published > now:
            continue
        item = Item(
            title=raw.title,
            url=raw.url,
            source_id=raw.source_id,
            source_name=raw.source_name,
            published=raw.published,
            summary=raw.summary,
            category=raw.category,
            weight=raw.weight,
            points=raw.points,
            comments=raw.comments,
            authors=raw.authors,
            extra=dict(raw.extra),
        )
        item.category = classify(item) if not raw.source_id.startswith("arxiv") else "research"
        item.score = score_item(item, now, keywords)
        item.id = hashlib.sha1(
            f"{item.source_id}|{canonical_url(item.url) or item.title}".encode("utf-8")
        ).hexdigest()[:12]
        items.append(item)

    items.sort(key=lambda it: it.score, reverse=True)

    kept: list[Item] = []
    kept_urls: dict[str, Item] = {}
    kept_keys: list[str] = []
    kept_tokens: list[set[str]] = []
    for item in items:
        canon = canonical_url(item.url) or item.id
        if canon in kept_urls:
            _merge_hotness(kept_urls[canon], item)
            continue
        key = title_key(item.title)
        tokens = title_tokens(item.title)
        duplicate = None
        for existing, existing_key, existing_tokens in zip(kept, kept_keys, kept_tokens):
            # 先用词集合快速预筛，避免对 700+ 条标题做全量模糊匹配。
            if len(tokens & existing_tokens) < 2:
                continue
            if _similar(existing_key, key):
                duplicate = existing
                break
        if duplicate is not None:
            _merge_hotness(duplicate, item)
            continue
        kept.append(item)
        kept_keys.append(key)
        kept_tokens.append(tokens)
        kept_urls[canon] = item
    return kept


def _merge_hotness(target: Item, duplicate: Item) -> None:
    """同一新闻被多个来源报道时，把社区热度并到主条目上。"""
    if duplicate.points and duplicate.points > target.points:
        target.extra["hn_points"] = duplicate.points
        target.extra["hn_comments"] = duplicate.comments
        target.extra.setdefault("hn_url", duplicate.extra.get("hn_url", ""))
    target.extra.setdefault("also_on", [])
    if duplicate.source_id != target.source_id and not duplicate.source_id.startswith("arxiv"):
        others = target.extra["also_on"]
        if duplicate.source_name not in others:
            others.append(duplicate.source_name)


def story_keys(title: str) -> set[str]:
    keys: set[str] = set()
    for match in MODEL_RE.finditer(title):
        family = match.group(1).lower()
        version = (match.group(2) or "").strip(".")
        keys.add(f"{family}-{version}" if version else family)
    return keys


def same_story(first: Item, second: Item) -> bool:
    shared = story_keys(first.title) & story_keys(second.title)
    if not shared:
        return False
    if any(any(ch.isdigit() for ch in key) for key in shared):
        return True
    return len(shared) >= 2


def pick_stories(items: list[Item], limit: int) -> list[Item]:
    """按分数取前 limit 条，同一事件（同模型/版本）只保留一条。

    同一事件有多个来源时，优先保留权重更高的来源（通常是官方或媒体原文），
    并把讨论热度（HN 分数）并过去。
    """
    picked: list[Item] = []
    for item in items:
        duplicate = next((existing for existing in picked if same_story(existing, item)), None)
        if duplicate is not None:
            if item.weight > duplicate.weight:
                index = picked.index(duplicate)
                _merge_hotness(item, duplicate)
                picked[index] = item
            else:
                _merge_hotness(duplicate, item)
            continue
        picked.append(item)
        if len(picked) >= limit:
            break
    return picked


def split_sections(
    items: list[Item], limits: dict[str, int], section_order: list[str]
) -> tuple[list[Item], list[dict]]:
    highlights = pick_stories(items, int(limits.get("highlights", 5)))
    highlight_ids = {item.id for item in highlights}
    buckets: dict[str, list[Item]] = {}
    for item in items:
        if item.id in highlight_ids:
            continue
        buckets.setdefault(item.category, []).append(item)

    sections = []
    for category in section_order:
        bucket = buckets.get(category, [])
        if not bucket:
            continue
        cap = int(limits.get(category, 8))
        picked = pick_stories(bucket, cap)
        sections.append({"key": category, "items": picked, "total": len(bucket)})

    # 头条里已经讲过的故事，其它栏目不再重复；社区热议保留原始讨论帖。
    for section in sections:
        if section["key"] == "community":
            continue
        kept_items = []
        for item in section["items"]:
            duplicate = next((h for h in highlights if same_story(h, item)), None)
            if duplicate is not None:
                _merge_hotness(duplicate, item)
                section["total"] = max(0, section["total"] - 1)
                continue
            kept_items.append(item)
        section["items"] = kept_items
    sections = [section for section in sections if section["items"]]
    return highlights, sections


def to_dict(item: Item) -> dict:
    data = asdict(item)
    data["published"] = item.published.isoformat() if item.published else None
    return data
