"""LLM provider router.

Author style: @lisnaAlGaib
"""
from __future__ import annotations
from typing import Protocol
from ..config import Settings

class LLM(Protocol):
    def generate(self, prompt: str, max_tokens: int = 700) -> str: ...

def make_llm(settings: Settings) -> LLM:
    p = settings.llm_provider.lower().strip()
    if p == "openai":
        from .openai_provider import OpenAIProvider
        return OpenAIProvider(model=settings.openai_model, api_key=settings.openai_api_key)
    if p == "anthropic":
        from .anthropic_provider import AnthropicProvider
        return AnthropicProvider(model=settings.anthropic_model, api_key=settings.anthropic_api_key, max_tokens=settings.anthropic_max_tokens)
    if p == "ollama":
        from .ollama_provider import OllamaProvider
        return OllamaProvider(host=settings.ollama_host, model=settings.ollama_model)
    raise ValueError("LLM_PROVIDER must be one of: openai | anthropic | ollama")
