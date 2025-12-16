"""Index builder: embeddings + FAISS (or fallback vectors.npy).

Author style: @lisnaAlGaib
"""
from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path
from typing import List, Dict, Any
import numpy as np
from ..errors import IngestionError

@dataclass
class IndexArtifacts:
    chunks: List[Dict[str, Any]]
    vectors: np.ndarray
    dim: int

def _embed_texts(texts: List[str], model_name: str = "all-MiniLM-L6-v2") -> np.ndarray:
    try:
        from sentence_transformers import SentenceTransformer
        emb = SentenceTransformer(model_name)
        X = emb.encode(texts, normalize_embeddings=True)
        return np.asarray(X, dtype="float32")
    except Exception as e:
        raise IngestionError("sentence-transformers is required for embedding. Install: pip install -e '.[local]'") from e

def build_embeddings(chunks: List[Dict[str, Any]], model_name: str = "all-MiniLM-L6-v2") -> IndexArtifacts:
    texts = [c["text"] for c in chunks]
    X = _embed_texts(texts, model_name=model_name)
    if X.ndim != 2:
        raise IngestionError("Invalid embeddings shape")
    return IndexArtifacts(chunks=chunks, vectors=X, dim=X.shape[1])

def write_faiss_index(vectors: np.ndarray, out_dir: str | Path) -> str:
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    try:
        import faiss
        index = faiss.IndexFlatIP(vectors.shape[1])
        index.add(vectors)
        path = out_dir / "index.faiss"
        faiss.write_index(index, str(path))
        return str(path)
    except Exception as e:
        raise IngestionError("faiss-cpu is required for FAISS indexing. Install: pip install -e '.[local]'") from e

def write_numpy_vectors(vectors: np.ndarray, out_dir: str | Path) -> str:
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "vectors.npy"
    np.save(str(path), vectors)
    return str(path)
