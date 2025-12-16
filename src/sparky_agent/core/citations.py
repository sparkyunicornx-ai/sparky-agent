"""Citations helpers.

Author style: @lisnaAlGaib
"""
from __future__ import annotations
from dataclasses import dataclass
from typing import List, Dict, Any

@dataclass(frozen=True)
class Citation:
    id: str
    title: str
    source_url: str

def format_context(chunks: List[Dict[str, Any]]) -> str:
    blocks = []
    for c in chunks:
        blocks.append(f"[{c['id']}] {c['text']}\nSOURCE: {c.get('source_url','')}")
    return "\n\n".join(blocks)

def extract_citation_list(chunks: List[Dict[str, Any]]) -> List[Citation]:
    out: List[Citation] = []
    for c in chunks:
        out.append(Citation(
            id=str(c.get("id","")),
            title=str(c.get("title","")),
            source_url=str(c.get("source_url","")),
        ))
    return out
