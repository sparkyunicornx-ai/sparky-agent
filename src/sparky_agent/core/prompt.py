"""Prompt assembly.

Author style: @lisnaAlGaib
"""
from __future__ import annotations

SYSTEM_RULES = (
    "You are Sparky Agent.\n"
    "Rules:\n"
    "1) Only answer using the provided CONTEXT.\n"
    "2) If info is missing, say exactly what is missing and where it should live.\n"
    "3) Always include citations like [chunk_id].\n"
    "4) Refuse price predictions, hype, or financial advice.\n"
    "5) Be concise, factual, and verifiable.\n"
)

def build_prompt(question: str, context: str) -> str:
    return f"{SYSTEM_RULES}\nCONTEXT:\n{context}\n\nQUESTION:\n{question}\n\nANSWER:"
