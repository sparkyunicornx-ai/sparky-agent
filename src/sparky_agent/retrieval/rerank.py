"""Optional deterministic reranking.

Author style: @lisnaAlGaib
"""
from __future__ import annotations
from typing import List, Dict, Any

def heuristic_rerank(query: str, chunks: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    q = query.lower()
    def score(c: Dict[str, Any]) -> int:
        t = (c.get("title","") + " " + c.get("meta",{}).get("path","")).lower()
        s = 0
        for w in q.split():
            if len(w) >= 4 and w in t:
                s += 1
        return s
    return sorted(chunks, key=score, reverse=True)
