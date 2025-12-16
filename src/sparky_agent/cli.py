"""CLI entrypoint.

Author style: @lisnaAlGaib
"""
from __future__ import annotations
import argparse
from pathlib import Path

from .logging import setup_logging, get_logger
from .utils.io import write_json
from .ingestion.corpus import iter_corpus
from .ingestion.chunking import make_chunks
from .ingestion.document_store import DocumentStore, build_manifest
from .ingestion.indexer import build_embeddings, write_faiss_index, write_numpy_vectors
from .reports.weekly_digest import build_digest
from .core.signing import ensure_keypair, sign_bytes, verify_bytes
from .config import get_settings

def cmd_build_index(args):
    logger = get_logger("cli.build-index")
    chunks = []
    for doc in iter_corpus(args.corpus):
        chunks.extend(make_chunks(doc.title, doc.path, doc.text, doc.source_url, size=args.size, overlap=args.overlap))
    logger.info(f"Loaded {len(chunks)} chunks")

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    store = DocumentStore(out)
    store.write_chunks(chunks, build_manifest(source="filesystem", corpus_root=str(args.corpus), chunk_count=len(chunks)))

    artifacts = build_embeddings(chunks, model_name=args.embed_model)
    try:
        idx_path = write_faiss_index(artifacts.vectors, out)
        logger.info(f"Wrote FAISS index: {idx_path}")
    except Exception:
        vec_path = write_numpy_vectors(artifacts.vectors, out)
        logger.info(f"Wrote vectors fallback: {vec_path}")

    logger.info("Done.")

def cmd_weekly_digest(args):
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    digest = build_digest(args.data)
    write_json(out / "digest.json", digest)
    print(str(out / "digest.json"))

def cmd_sign(args):
    settings = get_settings()
    ensure_keypair(settings.signing_key_path, settings.verifying_key_path)
    data = Path(args._in).read_bytes()
    sig = sign_bytes(data, settings.signing_key_path)
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out).write_bytes(sig)
    print(args.out)

def cmd_verify(args):
    settings = get_settings()
    data = Path(args._in).read_bytes()
    sig = Path(args.sig).read_bytes()
    ok = verify_bytes(data, sig, settings.verifying_key_path)
    print("OK" if ok else "FAIL")

def build_parser():
    p = argparse.ArgumentParser(prog="sparky-agent", description="Sparky Agent CLI (LisnaAlGaib edition)")
    sub = p.add_subparsers(dest="cmd", required=True)

    b = sub.add_parser("build-index", help="Build chunks + vector index from corpus/")
    b.add_argument("--corpus", default="./corpus")
    b.add_argument("--out", default="./data")
    b.add_argument("--embed-model", default="all-MiniLM-L6-v2")
    b.add_argument("--size", type=int, default=900)
    b.add_argument("--overlap", type=int, default=150)
    b.set_defaults(fn=cmd_build_index)

    w = sub.add_parser("weekly-digest", help="Generate weekly digest JSON")
    w.add_argument("--data", default="./data")
    w.add_argument("--out", default="./out")
    w.set_defaults(fn=cmd_weekly_digest)

    s = sub.add_parser("sign", help="Sign a file (ed25519)")
    s.add_argument("--in", dest="_in", required=True)
    s.add_argument("--out", required=True)
    s.set_defaults(fn=cmd_sign)

    v = sub.add_parser("verify", help="Verify a signature (ed25519)")
    v.add_argument("--in", dest="_in", required=True)
    v.add_argument("--sig", required=True)
    v.set_defaults(fn=cmd_verify)

    return p

def main(argv=None):
    settings = get_settings()
    setup_logging(settings.log_level)
    parser = build_parser()
    args = parser.parse_args(argv)
    args.fn(args)

if __name__ == "__main__":
    main()
