"""Signing / verification via Ed25519 (cryptography).

Author style: @lisnaAlGaib
"""
from __future__ import annotations
from pathlib import Path
from typing import Tuple
from ..errors import SigningError

def _require_crypto():
    try:
        from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey, Ed25519PublicKey
        from cryptography.hazmat.primitives import serialization
        return Ed25519PrivateKey, Ed25519PublicKey, serialization
    except Exception as e:
        raise SigningError("cryptography is required for signing. Install: pip install -e '.[signing]'") from e

def ensure_keypair(priv_path: str | Path, pub_path: str | Path) -> Tuple[str, str]:
    Ed25519PrivateKey, _, serialization = _require_crypto()
    priv_path = Path(priv_path)
    pub_path = Path(pub_path)
    priv_path.parent.mkdir(parents=True, exist_ok=True)
    pub_path.parent.mkdir(parents=True, exist_ok=True)

    if priv_path.exists() and pub_path.exists():
        return str(priv_path), str(pub_path)

    sk = Ed25519PrivateKey.generate()
    pk = sk.public_key()

    priv_bytes = sk.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption(),
    )
    pub_bytes = pk.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo,
    )
    priv_path.write_bytes(priv_bytes)
    pub_path.write_bytes(pub_bytes)
    return str(priv_path), str(pub_path)

def sign_bytes(data: bytes, priv_pem_path: str | Path) -> bytes:
    _, _, serialization = _require_crypto()
    priv_pem_path = Path(priv_pem_path)
    sk = serialization.load_pem_private_key(priv_pem_path.read_bytes(), password=None)
    return sk.sign(data)

def verify_bytes(data: bytes, signature: bytes, pub_pem_path: str | Path) -> bool:
    _, _, serialization = _require_crypto()
    pub_pem_path = Path(pub_pem_path)
    pk = serialization.load_pem_public_key(pub_pem_path.read_bytes())
    try:
        pk.verify(signature, data)
        return True
    except Exception:
        return False
