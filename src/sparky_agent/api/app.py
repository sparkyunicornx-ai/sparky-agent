"""FastAPI app.

Author style: @lisnaAlGaib
"""
from __future__ import annotations
from fastapi import FastAPI
from .routes import router
from .middleware import RequestIdMiddleware

app = FastAPI(title="Sparky Agent (LisnaAlGaib edition)")
app.add_middleware(RequestIdMiddleware)
app.include_router(router)
