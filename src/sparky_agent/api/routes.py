"""API routes.

Author style: @lisnaAlGaib
"""
from __future__ import annotations
from fastapi import APIRouter, HTTPException
from ..core.engine import SparkyEngine
from ..config import get_settings
from ..errors import PolicyError, RetrievalError, ConfigError
from .schemas import AskRequest, AskResponse

router = APIRouter()

@router.get("/health")
def health():
    return {"ok": True}

@router.post("/ask", response_model=AskResponse)
def ask(req: AskRequest):
    settings = get_settings()
    try:
        engine = SparkyEngine(settings)
        ans = engine.ask(req.question)
        return AskResponse(**ans.__dict__)
    except PolicyError as e:
        raise HTTPException(status_code=403, detail=str(e))
    except (RetrievalError, ConfigError) as e:
        raise HTTPException(status_code=500, detail=str(e))
    except NotImplementedError as e:
        raise HTTPException(status_code=501, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Unexpected error: {e}")
