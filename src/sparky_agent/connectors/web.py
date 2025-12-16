"""Web connector (simple fetch). Keep it deterministic: no crawling by default.

Author style: @lisnaAlGaib
"""
from __future__ import annotations
import requests

def fetch(url: str, timeout: int = 30) -> str:
    r = requests.get(url, timeout=timeout, headers={"User-Agent":"sparky-agent/0.3"})
    r.raise_for_status()
    return r.text
