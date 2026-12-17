"""配置加载：config/config.json 覆盖内置默认值，数据源在 config/sources.json。"""

from __future__ import annotations

import copy
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
CONFIG_DIR = PROJECT_ROOT / "config"

DEFAULTS: dict = {
    "timezone": "Asia/Shanghai",
    "window_hours": 26,
    "llm": {
        "base_url": "https://api.deepseek.com/v1",
        "model": "deepseek-chat",
        "batch_size": 12,
        "timeout": 120,
    },
    "limits": {
        "highlights": 5,
        "product": 10,
        "research": 12,
        "opensource": 8,
        "business": 8,
        "community": 8,
        "news": 6,
    },
    "section_titles": {
        "highlights": "头条",
        "product": "模型与产品",
        "research": "研究前沿",
        "opensource": "开源与工具",
        "business": "行业与商业",
        "community": "社区热议",
        "news": "其他动态",
    },
    "section_order": ["product", "research", "opensource", "business", "community", "news"],
    "keywords": {
        "gpt": 3,
        "claude": 3,
        "gemini": 3,
        "llama": 3,
        "deepseek": 3,
        "qwen": 3,
        "mistral": 2,
        "grok": 2,
        "sora": 3,
        "openai": 3,
        "anthropic": 3,
        "deepmind": 2,
        "nvidia": 2,
        "agent": 2,
        "agents": 2,
        "reasoning": 2,
        "multimodal": 2,
        "benchmark": 1,
        "sota": 2,
        "open-source": 2,
        "open source": 2,
        "release": 1,
        "launch": 1,
    },
    "sources": [],
}


def _deep_merge(base: dict, override: dict) -> dict:
    result = copy.deepcopy(base)
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(result.get(key), dict):
            result[key] = _deep_merge(result[key], value)
        else:
            result[key] = copy.deepcopy(value)
    return result


def load_config() -> dict:
    config = copy.deepcopy(DEFAULTS)

    settings_path = CONFIG_DIR / "config.json"
    if settings_path.exists():
        config = _deep_merge(
            config, json.loads(settings_path.read_text(encoding="utf-8-sig"))
        )

    sources_path = CONFIG_DIR / "sources.json"
    if sources_path.exists():
        payload = json.loads(sources_path.read_text(encoding="utf-8-sig"))
        sources = payload.get("sources") if isinstance(payload, dict) else payload
        if isinstance(sources, list):
            config["sources"] = sources
    return config
