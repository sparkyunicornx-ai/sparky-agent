"""Hashing utilities.

Author style: @lisnaAlGaib
"""
from __future__ import annotations
import hashlib
from typing import Union

def sha256_hex(data: Union[str, bytes]) -> str:
    if isinstance(data, str):
        data = data.encode("utf-8")
    return hashlib.sha256(data).hexdigest()

def blake2b_hex(data: Union[str, bytes], digest_size: int = 32) -> str:
    if isinstance(data, str):
        data = data.encode("utf-8")
    h = hashlib.blake2b(digest_size=digest_size)
    h.update(data)
    return h.hexdigest()
