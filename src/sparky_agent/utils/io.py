"""I/O helpers.

Author style: @lisnaAlGaib
"""
from __future__ import annotations
from pathlib import Path
import json

def read_text(path: str | Path) -> str:
    return Path(path).read_text(encoding="utf-8", errors="ignore")

def write_text(path: str | Path, text: str) -> None:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")

def read_json(path: str | Path):
    return json.loads(read_text(path))

def write_json(path: str | Path, obj) -> None:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")
