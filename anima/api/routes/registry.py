# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# https://github.com/Vecesta-co/ANIMA-OpenSource
# ═══════════════════════════════════════════════════════════════════════

from fastapi import APIRouter, HTTPException, Depends
from typing import List, Dict, Any
from anima.registry.aer import AnimaEmotionRegistry

router = APIRouter(prefix="/registry", tags=["registry"])

def get_registry():
    registry = AnimaEmotionRegistry()
    # We don't load_all here for every request, would be pre-loaded in app state
    return registry

@router.get("/stats")
async def get_stats(registry: AnimaEmotionRegistry = Depends(get_registry)):
    return registry.stats()

@router.get("/emotions/{emotion_id}")
async def get_emotion(emotion_id: str, registry: AnimaEmotionRegistry = Depends(get_registry)):
    emotion = registry.get_emotion(emotion_id)
    if not emotion:
        raise HTTPException(status_code=404, detail="Emotion not found")
    return emotion

@router.post("/search")
async def search_registry(query: str, type: str = "emotion", registry: AnimaEmotionRegistry = Depends(get_registry)):
    if type == "emotion":
        return registry.search_emotions_by_embedding(query)
    elif type == "situation":
        return registry.search_situations_by_embedding(query)
    else:
        raise HTTPException(status_code=400, detail="Invalid search type")
