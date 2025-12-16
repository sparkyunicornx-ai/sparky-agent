"""OpenAI provider (Responses API).

Author style: @lisnaAlGaib
"""
from __future__ import annotations
from dataclasses import dataclass
from typing import Optional

@dataclass
class OpenAIProvider:
    model: str
    api_key: Optional[str] = None

    def generate(self, prompt: str, max_tokens: int = 700) -> str:
        try:
            from openai import OpenAI
        except Exception as e:
            raise RuntimeError("Install openai: pip install -e '.[cloud]'") from e

        client = OpenAI(api_key=self.api_key) if self.api_key else OpenAI()
        resp = client.responses.create(
            model=self.model,
            input=prompt,
            max_output_tokens=max_tokens,
        )
        txt = getattr(resp, "output_text", None)
        if txt:
            return txt
        try:
            out = []
            for item in resp.output:
                for c in getattr(item, "content", []):
                    if getattr(c, "type", "") in ("output_text", "text"):
                        out.append(getattr(c, "text", ""))
            return "".join(out).strip()
        except Exception:
            return ""
