"""API schemas.

Author style: @lisnaAlGaib
"""
from __future__ import annotations
from pydantic import BaseModel, Field
from typing import List

class AskRequest(BaseModel):
    question: str = Field(..., min_length=1, max_length=4000)

class Citation(BaseModel):
    id: str
    title: str = ""
    source_url: str = ""

class AskResponse(BaseModel):
    answer: str
    citations: List[Citation]
    used_chunks: List[str]
