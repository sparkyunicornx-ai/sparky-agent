"""Text utilities: chunking, cleaning.

Author style: @lisnaAlGaib
"""
from __future__ import annotations
import re
from dataclasses import dataclass
from typing import List

_WS = re.compile(r"\s+")

def normalize_ws(text: str) -> str:
    return _WS.sub(" ", text).strip()

@dataclass(frozen=True)
class Chunk:
    id: str
    text: str
    title: str
    source_url: str

def chunk_text(text: str, size: int = 900, overlap: int = 150) -> List[str]:
    text = normalize_ws(text)
    if size <= 0:
        raise ValueError("size must be > 0")
    if overlap >= size:
        overlap = max(0, size // 5)
    out, i = [], 0
    step = max(1, size - overlap)
    while i < len(text):
        out.append(text[i:i+size])
        i += step
    return out

def redact_secrets(text: str) -> str:
    patterns = [
        (re.compile(r"sk-[A-Za-z0-9]{20,}"), "sk-REDACTED"),
        (re.compile(r"(?i)anthropic[_-]?api[_-]?key\s*[:=]\s*\S+"), "ANTHROPIC_API_KEY=REDACTED"),
    ]
    for rx, rep in patterns:
        text = rx.sub(rep, text)
    return text
