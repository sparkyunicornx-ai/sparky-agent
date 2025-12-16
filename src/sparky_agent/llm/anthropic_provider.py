"""Anthropic provider (Messages API).

Author style: @lisnaAlGaib
"""
from __future__ import annotations
from dataclasses import dataclass
from typing import Optional

@dataclass
class AnthropicProvider:
    model: str
    api_key: Optional[str] = None
    max_tokens: int = 800

    def generate(self, prompt: str, max_tokens: int = 700) -> str:
        try:
            from anthropic import Anthropic
        except Exception as e:
            raise RuntimeError("Install anthropic: pip install -e '.[cloud]'") from e

        client = Anthropic(api_key=self.api_key) if self.api_key else Anthropic()
        msg = client.messages.create(
            model=self.model,
            max_tokens=min(self.max_tokens, max_tokens),
            messages=[{"role": "user", "content": prompt}],
        )
        out = []
        for block in msg.content:
            if getattr(block, "type", None) == "text":
                out.append(block.text)
        return "".join(out).strip()
