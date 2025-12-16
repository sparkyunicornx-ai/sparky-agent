"""Ollama provider (local).

Author style: @lisnaAlGaib
"""
from __future__ import annotations
from dataclasses import dataclass
import requests

@dataclass
class OllamaProvider:
    host: str
    model: str

    def generate(self, prompt: str, max_tokens: int = 700) -> str:
        url = self.host.rstrip("/") + "/api/generate"
        r = requests.post(url, json={"model": self.model, "prompt": prompt, "stream": False}, timeout=180)
        r.raise_for_status()
        return r.json().get("response", "").strip()
