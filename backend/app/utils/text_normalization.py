from __future__ import annotations

import re
from typing import Any


def clean(value: Any, default: str = "Unknown") -> str:
    if value is None:
        return default
    text = re.sub(r"\s+", " ", str(value)).strip()
    return text if text else default


def clean_lower(value: Any) -> str:
    return clean(value, "").lower()


def title_case(value: Any, default: str = "Unknown") -> str:
    return clean(value, default).title()


def ensure_list(value: Any) -> list[str]:
    if value is None:
        return []
    if isinstance(value, list):
        return [clean(x) for x in value if clean(x, "")]
    if isinstance(value, str):
        if "," in value:
            return [clean(x) for x in value.split(",") if clean(x, "")]
        if "|" in value:
            return [clean(x) for x in value.split("|") if clean(x, "")]
        return [clean(value)] if clean(value, "") else []
    return [clean(value)]
