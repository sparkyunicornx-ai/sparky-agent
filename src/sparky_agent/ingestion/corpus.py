"""Corpus loader.

Author style: @lisnaAlGaib
"""
from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path
from typing import Iterator
from ..utils.io import read_text

SUPPORTED_EXT = {".md", ".txt", ".json", ".yaml", ".yml"}

@dataclass(frozen=True)
class CorpusDoc:
    path: str
    title: str
    text: str
    source_url: str = ""

def iter_corpus(root: str | Path) -> Iterator[CorpusDoc]:
    root = Path(root)
    for p in root.rglob("*"):
        if p.is_dir():
            continue
        if p.suffix.lower() not in SUPPORTED_EXT:
            continue
        txt = read_text(p)
        yield CorpusDoc(path=str(p), title=p.name, text=txt, source_url="")
