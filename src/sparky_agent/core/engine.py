"""Core answer pipeline: policy -> retrieve -> prompt -> LLM -> postprocess.

Author style: @lisnaAlGaib
"""
from __future__ import annotations
from dataclasses import dataclass
from typing import Dict, Any, List

from .policy import enforce
from .citations import format_context, extract_citation_list
from .prompt import build_prompt
from ..retrieval.faiss_store import Retriever
from ..llm.provider import make_llm
from ..config import Settings
from ..utils.text import redact_secrets

@dataclass
class Answer:
    answer: str
    citations: List[Dict[str, str]]
    used_chunks: List[str]

class SparkyEngine:
    def __init__(self, settings: Settings):
        self.settings = settings
        self.retriever = Retriever(settings.data_dir, top_k=settings.max_context_chunks)
        self.llm = make_llm(settings)

    def ask(self, question: str) -> Answer:
        enforce(question)

        hits = self.retriever.search(question)
        chunks = [h.chunk for h in hits]

        # Optional deterministic heuristic rerank
        try:
            from ..retrieval.rerank import heuristic_rerank
            chunks = heuristic_rerank(question, chunks)
        except Exception:
            pass

        context = format_context(chunks[: self.settings.max_context_chunks])
        prompt = build_prompt(question=question, context=context)
        prompt = redact_secrets(prompt)

        text = self.llm.generate(prompt, max_tokens=self.settings.max_answer_tokens)
        cits = extract_citation_list(chunks[: self.settings.max_context_chunks])

        return Answer(
            answer=text,
            citations=[{"id": c.id, "title": c.title, "source_url": c.source_url} for c in cits],
            used_chunks=[c.id for c in cits],
        )
