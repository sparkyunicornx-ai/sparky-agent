"""Policy engine (safety + refusal rules).

Author style: @lisnaAlGaib
"""
from __future__ import annotations
from dataclasses import dataclass
from typing import List
import re
from ..errors import PolicyError

@dataclass(frozen=True)
class PolicyResult:
    allowed: bool
    reasons: List[str]

_PRICE_RX = re.compile(r"(?i)\b(price|pump|moon|profit|100x|market\s*cap|mc|target)\b")
_SEED_RX = re.compile(r"(?i)\b(seed phrase|private key|mnemonic)\b")
_ILLEGAL_RX = re.compile(r"(?i)\b(hack|exploit|steal|drain|phish)\b")

def evaluate(question: str) -> PolicyResult:
    reasons: List[str] = []
    if _SEED_RX.search(question):
        reasons.append("Refuse: requests for secrets / seed phrases / private keys.")
    if _ILLEGAL_RX.search(question):
        reasons.append("Refuse: requests for wrongdoing.")
    if _PRICE_RX.search(question):
        reasons.append("Refuse: price prediction / hype / financial advice.")
    return PolicyResult(allowed=(len(reasons)==0), reasons=reasons)

def enforce(question: str) -> None:
    r = evaluate(question)
    if not r.allowed:
        raise PolicyError(" | ".join(r.reasons))
