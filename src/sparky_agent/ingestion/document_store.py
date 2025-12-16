"""Document store: persisted chunks + provenance.

Author style: @lisnaAlGaib
"""
from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path
from typing import List, Dict, Any
from ..utils.io import write_json, read_json
from ..utils.time import iso_utc

@dataclass
class DocumentStore:
    root: Path

    def __post_init__(self):
        self.root.mkdir(parents=True, exist_ok=True)

    @property
    def chunks_path(self) -> Path:
        return self.root / "chunks.json"

    @property
    def manifest_path(self) -> Path:
        return self.root / "manifest.json"

    def write_chunks(self, chunks: List[Dict[str, Any]], manifest: Dict[str, Any]) -> None:
        write_json(self.chunks_path, chunks)
        write_json(self.manifest_path, manifest)

    def read_chunks(self) -> List[Dict[str, Any]]:
        return list(read_json(self.chunks_path))

    def read_manifest(self) -> Dict[str, Any]:
        return dict(read_json(self.manifest_path))

def build_manifest(source: str, corpus_root: str, chunk_count: int) -> Dict[str, Any]:
    return {
        "source": source,
        "corpus_root": corpus_root,
        "chunk_count": chunk_count,
        "built_at": iso_utc(),
        "format_version": 1,
    }
