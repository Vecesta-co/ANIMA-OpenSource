# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# https://github.com/Vecesta-co/ANIMA-OpenSource
# ═══════════════════════════════════════════════════════════════════════

from fastapi import APIRouter, HTTPException, Depends
from typing import List, Dict, Optional, Any
from pydantic import BaseModel
from anima.core.pipeline import AnimaPipeline
from anima.config import settings

router = APIRouter(prefix="/infuse", tags=["infusion"])

class InfuseRequest(BaseModel):
    text: str
    history: List[Dict[str, str]] = []
    session_id: Optional[str] = None
    mode: Optional[str] = None
    echo_override: Optional[tuple] = None
    cultural_profile: Optional[str] = None
    emit_metadata: bool = False

class InfuseResponse(BaseModel):
    text: str
    session_id: str
    metadata: Optional[Dict[str, Any]] = None

from fastapi import APIRouter, HTTPException, Depends, Request

# Dependency to get pipeline
def get_pipeline(request: Request):
    return request.app.state.pipeline

@router.post("/", response_model=InfuseResponse)
async def infuse(request: InfuseRequest, pipeline: AnimaPipeline = Depends(get_pipeline)):
    try:
        # Apply overrides
        if request.mode:
            settings.mode = request.mode
            
        result = await pipeline.async_infuse(
            text=request.text,
            history=request.history,
            session_id=request.session_id
        )
        
        return InfuseResponse(
            text=result.text,
            session_id=request.session_id or "new-session",
            metadata=result.metadata
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
