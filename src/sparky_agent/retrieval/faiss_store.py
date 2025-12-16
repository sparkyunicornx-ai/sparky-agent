"""Vector store / retrieval.

Author style: @lisnaAlGaib
"""
from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path
from typing import List, Dict, Any
import numpy as np
from ..errors import RetrievalError

@dataclass
class RetrievalHit:
    chunk: Dict[str, Any]
    score: float

class Retriever:
    def __init__(self, data_dir: str | Path, top_k: int = 8, embed_model: str = "all-MiniLM-L6-v2"):
        self.data_dir = Path(data_dir)
        self.top_k = top_k
        self.embed_model = embed_model
        self._chunks: List[Dict[str, Any]] = []
        self._faiss = None
        self._vectors = None
        self._load()

    def _load(self):
        chunks_path = self.data_dir / "chunks.json"
        if not chunks_path.exists():
            raise RetrievalError(f"Missing chunks.json in {self.data_dir}")
        import json
        self._chunks = json.loads(chunks_path.read_text(encoding="utf-8"))

        faiss_path = self.data_dir / "index.faiss"
        vec_path = self.data_dir / "vectors.npy"

        if faiss_path.exists():
            try:
                import faiss
                self._faiss = faiss.read_index(str(faiss_path))
            except Exception as e:
                raise RetrievalError("Failed to load FAISS index") from e
        elif vec_path.exists():
            self._vectors = np.load(str(vec_path)).astype("float32")
        else:
            raise RetrievalError("No index found (index.faiss or vectors.npy)")

    def _embed(self, text: str) -> np.ndarray:
        try:
            from sentence_transformers import SentenceTransformer
            emb = SentenceTransformer(self.embed_model)
            X = emb.encode([text], normalize_embeddings=True)
            return np.asarray(X, dtype="float32")
        except Exception as e:
            raise RetrievalError("sentence-transformers required for embedding") from e

    def search(self, query: str) -> List[RetrievalHit]:
        qv = self._embed(query)
        if self._faiss is not None:
            D, I = self._faiss.search(qv, self.top_k)
            hits: List[RetrievalHit] = []
            for score, idx in zip(D[0], I[0]):
                if idx == -1:
                    continue
                hits.append(RetrievalHit(chunk=self._chunks[idx], score=float(score)))
            return hits

        V = self._vectors
        sims = (V @ qv[0])
        idxs = np.argsort(-sims)[: self.top_k]
        return [RetrievalHit(chunk=self._chunks[int(i)], score=float(sims[int(i)])) for i in idxs]
