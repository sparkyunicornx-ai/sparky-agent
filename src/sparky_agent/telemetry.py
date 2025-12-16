"""Telemetry + metrics (optional).

Author style: @lisnaAlGaib
"""
from __future__ import annotations
import time
from contextlib import contextmanager
from typing import Dict, Optional

try:
    from prometheus_client import Counter, Histogram
    PROM_AVAILABLE = True
except Exception:
    PROM_AVAILABLE = False

REQUESTS = Counter("sparky_requests_total", "Total requests", ["route"]) if PROM_AVAILABLE else None
LATENCY = Histogram("sparky_latency_seconds", "Latency", ["route"]) if PROM_AVAILABLE else None

@contextmanager
def traced(route: str, extra: Optional[Dict[str, str]] = None):
    start = time.time()
    try:
        yield
    finally:
        dt = time.time() - start
        if PROM_AVAILABLE and LATENCY is not None:
            LATENCY.labels(route=route).observe(dt)
        if PROM_AVAILABLE and REQUESTS is not None:
            REQUESTS.labels(route=route).inc()
