"""Caching layer (in-memory + optional disk).

Author style: @lisnaAlGaib
"""
from __future__ import annotations
from dataclasses import dataclass
from typing import Any, Dict, Optional
import time
import json
from pathlib import Path
from ..utils.hashing import sha256_hex

@dataclass
class CacheEntry:
    value: Any
    expires_at: float

class TTLCache:
    def __init__(self, ttl_seconds: int = 120):
        self.ttl = ttl_seconds
        self._d: Dict[str, CacheEntry] = {}

    def get(self, key: str) -> Optional[Any]:
        e = self._d.get(key)
        if not e:
            return None
        if time.time() > e.expires_at:
            self._d.pop(key, None)
            return None
        return e.value

    def set(self, key: str, value: Any):
        self._d[key] = CacheEntry(value=value, expires_at=time.time() + self.ttl)

class DiskCache:
    def __init__(self, root: str | Path):
        self.root = Path(root)
        self.root.mkdir(parents=True, exist_ok=True)

    def _path(self, key: str) -> Path:
        h = sha256_hex(key)
        return self.root / f"{h}.json"

    def get(self, key: str):
        p = self._path(key)
        if not p.exists():
            return None
        try:
            return json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            return None

    def set(self, key: str, obj):
        p = self._path(key)
        p.write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")
