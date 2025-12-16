"""Weekly digest generator.

Reads the built manifest/chunks and produces a deterministic JSON summary
that you can sign and publish.

Author style: @lisnaAlGaib
"""
from __future__ import annotations
from pathlib import Path
from typing import Dict, Any, List
import json
from ..utils.time import iso_utc
from ..utils.hashing import sha256_hex

def build_digest(data_dir: str | Path) -> Dict[str, Any]:
    data_dir = Path(data_dir)
    manifest = json.loads((data_dir / "manifest.json").read_text(encoding="utf-8"))
    chunks = json.loads((data_dir / "chunks.json").read_text(encoding="utf-8"))

    counts: Dict[str, int] = {}
    for c in chunks:
        t = c.get("title","")
        counts[t] = counts.get(t, 0) + 1

    top = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:10]
    highlights: List[str] = [f"{t} ({n} chunks)" for t, n in top]

    raw = json.dumps({"manifest": manifest, "highlights": highlights}, sort_keys=True).encode("utf-8")
    integrity = {
        "sha256": sha256_hex(raw),
        "chunk_count": str(len(chunks)),
    }

    return {
        "created_at": iso_utc(),
        "manifest": manifest,
        "highlights": highlights,
        "integrity": integrity,
        "format_version": 1,
    }
