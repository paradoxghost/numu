from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import Any


@dataclass
class CacheEntry:
    value: Any
    loaded_at: datetime


class TTLCache:
    def __init__(self, ttl_seconds: int) -> None:
        self.ttl_seconds = ttl_seconds
        self._entry: CacheEntry | None = None

    def get(self) -> CacheEntry | None:
        if not self._entry:
            return None
        if datetime.utcnow() - self._entry.loaded_at > timedelta(seconds=self.ttl_seconds):
            return None
        return self._entry

    def set(self, value: Any) -> CacheEntry:
        self._entry = CacheEntry(value=value, loaded_at=datetime.utcnow())
        return self._entry

    def clear(self) -> None:
        self._entry = None
