"""DeepSeek API 调用：首次配置 Key、生成逐条点评与今日速览。

Key 存在用户目录（%APPDATA%/ai-daily/secrets.json），也可用环境变量临时覆盖：
    AI_DAILY_API_KEY / AI_DAILY_BASE_URL / AI_DAILY_MODEL
"""

from __future__ import annotations

import getpass
import json
import os
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from .config import PROJECT_ROOT
from .insight import normalize_importance, normalize_outlook

DEFAULT_BASE_URL = "https://api.deepseek.com/v1"
DEFAULT_MODEL = "deepseek-chat"


def _secrets_dir() -> Path:
    """Key 放在用户目录，而不是项目里，避免清理项目时误删。"""
    appdata = os.environ.get("APPDATA")
    if appdata:
        return Path(appdata) / "ai-daily"
    return Path.home() / ".config" / "ai-daily"


SECRETS_PATH = _secrets_dir() / "secrets.json"
LEGACY_SECRETS_PATH = PROJECT_ROOT / "secrets.json"

INSIGHT_SYSTEM_PROMPT = """你是一名资深 AI 行业分析师，为中文 AI 日报撰写逐条点评。
对给定的每条新闻判断三点：
1. importance：1-5 的整数。5=当天必读（重大模型发布、头部实验室重大安全动作、影响行业格局）；
   4=重要；3=值得关注；2=一般；1=可略过。
2. outlook：positive（看好）/ neutral（中性）/ negative（承压）/ mixed（分化），
   指这件事对行业或相关公司后续发展的影响，不是新闻本身的好坏。
3. note：40-60 字中文点评，说清“意味着什么”，不要复述标题，不要写“值得关注”“意义重大”这类空话。
只输出 JSON，不要输出解释或 Markdown 代码块，格式：
{"items": {"<id>": {"importance": 4, "outlook": "positive", "note": "……"}}}
必须覆盖输入里的每一个 id，一个都不能漏。"""

SUMMARY_SYSTEM_PROMPT = """你是一名资深 AI 行业分析师，为中文 AI 日报撰写「今日速览」。
要求：
1. 先用 2-3 句话总结当天主线（模型与产品、价格与算力、安全与监管、开源、研究），要有判断，不要罗列。
2. 再列 4-6 条要点，每条以 "- **主题词**：" 开头，1-2 句话，必须带原文链接。
3. 链接必须逐字复制给定数据里的 url，禁止自行拼接、推测或使用示例域名；每条要点对应一个真实条目。
4. 总长度 300-500 字，中文，语气克制，不用“震惊”“炸裂”这类词。
只输出 JSON，不要输出解释或 Markdown 代码块，格式：{"summary": "Markdown 文本"}"""


class LLMError(Exception):
    pass


class InvalidKeyError(LLMError):
    pass


# ---------------------------------------------------------------- 配置读写


def secrets_path() -> Path:
    return SECRETS_PATH


def load_secrets() -> dict:
    if not SECRETS_PATH.exists() and LEGACY_SECRETS_PATH.exists():
        # 兼容旧位置：首次读取时迁移到用户目录
        try:
            SECRETS_PATH.parent.mkdir(parents=True, exist_ok=True)
            SECRETS_PATH.write_text(
                LEGACY_SECRETS_PATH.read_text(encoding="utf-8-sig"), encoding="utf-8"
            )
            LEGACY_SECRETS_PATH.unlink()
        except OSError:
            pass
    if not SECRETS_PATH.exists():
        return {}
    try:
        return json.loads(SECRETS_PATH.read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError):
        return {}


def save_secrets(api_key: str, base_url: str, model: str) -> Path:
    payload = {
        "api_key": api_key,
        "base_url": base_url,
        "model": model,
        "saved_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
    }
    SECRETS_PATH.parent.mkdir(parents=True, exist_ok=True)
    SECRETS_PATH.write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")
    try:
        SECRETS_PATH.chmod(0o600)
    except OSError:
        pass
    return SECRETS_PATH


def resolve_settings(config: dict) -> dict:
    llm = config.get("llm") or {}
    secrets = load_secrets()
    api_key = (
        os.environ.get("AI_DAILY_API_KEY")
        or secrets.get("api_key")
        or ""
    ).strip()
    base_url = (
        os.environ.get("AI_DAILY_BASE_URL")
        or secrets.get("base_url")
        or llm.get("base_url")
        or DEFAULT_BASE_URL
    ).strip()
    model = (
        os.environ.get("AI_DAILY_MODEL")
        or secrets.get("model")
        or llm.get("model")
        or DEFAULT_MODEL
    ).strip()
    return {
        "api_key": api_key,
        "base_url": base_url.rstrip("/"),
        "model": model,
        "batch_size": int(llm.get("batch_size", 12)),
        "timeout": int(llm.get("timeout", 120)),
    }


def mask_key(key: str) -> str:
    if len(key) <= 10:
        return "****"
    return f"{key[:5]}…{key[-4:]}"


# ---------------------------------------------------------------- HTTP


def _request(url: str, api_key: str, payload: dict | None, timeout: int) -> bytes:
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    request = urllib.request.Request(
        url,
        data=data,
        method="POST" if data else "GET",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "ai-daily/1.2",
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return response.read()
    except urllib.error.HTTPError as exc:
        body = exc.read()[:400].decode("utf-8", "replace")
        if exc.code in (401, 403):
            raise InvalidKeyError(f"API Key 无效或已失效（HTTP {exc.code}）") from exc
        raise LLMError(f"HTTP {exc.code}: {body}") from exc
    except urllib.error.URLError as exc:
        raise LLMError(f"网络错误：{exc.reason}") from exc


def validate_key(api_key: str, base_url: str, timeout: int = 20) -> None:
    """用 /models 接口验证 Key，失败抛异常。"""
    _request(f"{base_url}/models", api_key, None, timeout)


def chat(settings: dict, messages: list[dict], max_tokens: int = 2000, temperature: float = 0.3) -> str:
    payload = {
        "model": settings["model"],
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens,
        "response_format": {"type": "json_object"},
        "stream": False,
    }
    raw = _request(
        f"{settings['base_url']}/chat/completions",
        settings["api_key"],
        payload,
        settings["timeout"],
    )
    try:
        data = json.loads(raw)
        content = data["choices"][0]["message"]["content"]
    except (KeyError, IndexError, json.JSONDecodeError) as exc:
        raise LLMError(f"响应格式异常：{raw[:200]!r}") from exc
    return content or ""


def parse_json_object(text: str) -> dict:
    text = text.strip()
    if text.startswith("```"):
        text = text.strip("`")
        if text.lower().startswith("json"):
            text = text[4:]
    start = text.find("{")
    end = text.rfind("}")
    if start < 0 or end < start:
        raise LLMError("模型没有返回 JSON")
    return json.loads(text[start : end + 1])


# ---------------------------------------------------------------- 首次配置


def ensure_api_key(config: dict, allow_prompt: bool = True) -> dict | None:
    """返回可用的 settings；未配置且无法交互时返回 None。"""
    settings = resolve_settings(config)
    if settings["api_key"]:
        return settings
    if not allow_prompt:
        return None
    # 只有真正的交互终端才提示输入，避免在脚本/定时任务里卡住。
    if not (sys.stdin.isatty() and sys.stdout.isatty()):
        return None

    print(f"首次使用需要配置 DeepSeek API Key（只配置一次，保存在 {SECRETS_PATH}）。")
    print("获取地址：https://platform.deepseek.com/api_keys")
    for _ in range(3):
        try:
            key = getpass.getpass("DeepSeek API Key（输入不回显）: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("")
            return None
        if not key:
            continue
        try:
            validate_key(key, settings["base_url"])
        except InvalidKeyError:
            print("  Key 无效，请检查后重试。")
            continue
        except LLMError as exc:
            print(f"  校验失败：{exc}")
            print("  可稍后运行 `ai-daily auth` 重试。")
            return None
        save_secrets(key, settings["base_url"], settings["model"])
        print(f"✓ 已保存到 {SECRETS_PATH}")
        return {**settings, "api_key": key}
    print("  连续 3 次校验失败，已跳过 AI 生成。可运行 `ai-daily auth` 重新配置。")
    return None


def auth_status(config: dict) -> None:
    settings = resolve_settings(config)
    if not settings["api_key"]:
        print("未配置 API Key。运行 `ai-daily auth` 配置。")
        return
    print(f"API Key：{mask_key(settings['api_key'])}")
    print(f"接口：  {settings['base_url']}")
    print(f"模型：  {settings['model']}")
    try:
        validate_key(settings["api_key"], settings["base_url"])
        print("状态：  ✓ 可用")
    except InvalidKeyError:
        print("状态：  ✗ Key 无效，请重新运行 `ai-daily auth`")
    except LLMError as exc:
        print(f"状态：  ? 无法验证（{exc}）")


def prompt_auth(config: dict, provided_key: str | None = None) -> int:
    settings = resolve_settings(config)
    print(f"接口：{settings['base_url']}｜模型：{settings['model']}")
    key = provided_key
    if not key:
        if not sys.stdin.isatty():
            print("非交互环境，请使用：ai-daily auth --key sk-xxxx", file=sys.stderr)
            return 1
        try:
            key = getpass.getpass("DeepSeek API Key（输入不回显）: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("")
            return 1
    if not key:
        print("没有输入 Key。", file=sys.stderr)
        return 1
    try:
        validate_key(key, settings["base_url"])
    except InvalidKeyError:
        print("✗ Key 无效，未保存。", file=sys.stderr)
        return 1
    except LLMError as exc:
        print(f"✗ 校验失败：{exc}", file=sys.stderr)
        return 1
    path = save_secrets(key, settings["base_url"], settings["model"])
    print(f"✓ 已保存到 {path}")
    return 0


# ---------------------------------------------------------------- 生成内容


def _items_payload(items: list, limit: int = 300, titles: dict | None = None) -> list[dict]:
    titles = titles or {}
    return [
        {
            "id": item.id,
            "category": titles.get(item.category, item.category),
            "source": item.source_name,
            "title": item.title,
            "summary": (item.summary or "")[:limit],
        }
        for item in items
    ]


def _insight_batch(settings: dict, batch: list, titles: dict | None = None) -> dict[str, dict]:
    user_content = json.dumps(_items_payload(batch, titles=titles), ensure_ascii=False)
    messages = [
        {"role": "system", "content": INSIGHT_SYSTEM_PROMPT},
        {"role": "user", "content": user_content},
    ]
    raw = chat(settings, messages, max_tokens=2200, temperature=0.2)
    data = parse_json_object(raw)
    rows = data.get("items") if isinstance(data, dict) else None
    if not isinstance(rows, dict):
        raise LLMError("返回缺少 items 字段")

    valid_ids = {item.id for item in batch}
    parsed: dict[str, dict] = {}
    for item_id, row in rows.items():
        if item_id not in valid_ids or not isinstance(row, dict):
            continue
        note = str(row.get("note") or "").strip()[:120]
        parsed[item_id] = {
            "importance": normalize_importance(row.get("importance")),
            "outlook": normalize_outlook(row.get("outlook")),
            "note": note,
        }
    return parsed


def generate_insights(
    items: list, settings: dict, batch_size: int = 12, titles: dict | None = None
) -> tuple[dict[str, dict], list[str]]:
    batches = [items[i : i + batch_size] for i in range(0, len(items), batch_size)]
    results: dict[str, dict] = {}
    errors: list[str] = []

    def work(batch):
        try:
            return _insight_batch(settings, batch, titles)
        except Exception:  # noqa: BLE001
            try:
                return _insight_batch(settings, batch, titles)
            except Exception as exc:  # noqa: BLE001
                return {"__error__": f"{type(exc).__name__}: {exc}"}

    with ThreadPoolExecutor(max_workers=min(4, len(batches) or 1)) as pool:
        for outcome in pool.map(work, batches):
            if "__error__" in outcome:
                errors.append(outcome["__error__"])
            else:
                results.update(outcome)
    return results, errors


def generate_summary(
    highlights: list, sections: list, settings: dict, date: str, titles: dict | None = None
) -> str:
    titles = titles or {}
    payload = {
        "date": date,
        "highlights": _items_payload(highlights[:8], titles=titles),
        "sections": [
            {
                "name": titles.get(section["key"], section["key"]),
                "total": section["total"],
                "titles": [item.title for item in section["items"][:4]],
            }
            for section in sections
        ],
    }
    messages = [
        {"role": "system", "content": SUMMARY_SYSTEM_PROMPT},
        {"role": "user", "content": json.dumps(payload, ensure_ascii=False)},
    ]
    raw = chat(settings, messages, max_tokens=1200, temperature=0.5)
    data = parse_json_object(raw)
    summary = data.get("summary") if isinstance(data, dict) else None
    if not isinstance(summary, str) or not summary.strip():
        raise LLMError("返回缺少 summary 字段")
    return summary.strip()


def enrich(
    report: dict,
    config: dict,
    settings: dict,
    no_ai: bool = False,
) -> tuple[dict[str, dict], str | None, list[str]]:
    """为一期日报生成点评和速览，返回 (点评, 摘要, 错误列表)。"""
    if no_ai:
        return {}, None, []
    items = report["items"]
    highlights = report["highlights"]
    sections = report["sections"]
    started = time.time()
    errors: list[str] = []

    titles = config.get("section_titles", {})
    print(f"AI 分析 {len(items)} 条（{settings['model']}）…", end="", flush=True)
    insights, insight_errors = generate_insights(
        items, settings, int(config.get("llm", {}).get("batch_size", 12)), titles
    )
    errors.extend(insight_errors)

    summary = None
    try:
        summary = generate_summary(highlights, sections, settings, report["date"], titles)
    except Exception as exc:  # noqa: BLE001
        errors.append(f"summary: {type(exc).__name__}: {exc}")

    elapsed = time.time() - started
    print(f"\rAI 分析完成：{len(insights)} 条点评，用时 {elapsed:.0f}s" + " " * 6)
    for error in errors[:3]:
        print(f"  ! {error}", file=sys.stderr)
    return insights, summary, errors
