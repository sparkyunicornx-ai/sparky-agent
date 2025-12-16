"""Chunking and chunk IDs.

Author style: @lisnaAlGaib
"""
from __future__ import annotations
from typing import List, Dict, Any
from ..utils.text import chunk_text, normalize_ws
from ..utils.hashing import sha256_hex

def make_chunks(doc_title: str, doc_path: str, doc_text: str, source_url: str = "", size: int = 900, overlap: int = 150) -> List[Dict[str, Any]]:
    parts = chunk_text(doc_text, size=size, overlap=overlap)
    out: List[Dict[str, Any]] = []
    for i, part in enumerate(parts):
        key = f"{doc_path}:{i}:{part[:120]}"
        cid = sha256_hex(key)[:12]
        out.append({
            "id": cid,
            "text": normalize_ws(part),
            "title": doc_title,
            "source_url": source_url or "",
            "meta": {"path": doc_path, "chunk_index": i},
        })
    return out
