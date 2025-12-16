"""Time helpers.

Author style: @lisnaAlGaib
"""
from __future__ import annotations
import datetime as _dt

def utcnow() -> _dt.datetime:
    return _dt.datetime.now(tz=_dt.timezone.utc)

def iso_utc(ts: _dt.datetime | None = None) -> str:
    ts = ts or utcnow()
    return ts.isoformat().replace("+00:00", "Z")
