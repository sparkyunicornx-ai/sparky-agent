"""Logging.

Author style: @lisnaAlGaib
"""
from __future__ import annotations
import logging
import sys
from typing import Optional

def setup_logging(level: str = "INFO") -> logging.Logger:
    logger = logging.getLogger("sparky_agent")
    logger.setLevel(level.upper())
    logger.handlers.clear()

    handler = logging.StreamHandler(sys.stdout)
    fmt = "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    handler.setFormatter(logging.Formatter(fmt))
    logger.addHandler(handler)
    logger.propagate = False
    return logger

def get_logger(name: Optional[str] = None) -> logging.Logger:
    base = logging.getLogger("sparky_agent")
    return base if name is None else base.getChild(name)
