# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# https://github.com/Vecesta-co/ANIMA-OpenSource
# ═══════════════════════════════════════════════════════════════════════

import uvicorn
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from anima.engine.pipeline import get_pipeline
from anima.config import settings

app = FastAPI(
    title="ANIMA-OS API",
    description="Affective Neural Intelligence & Multimodal Architecture",
    version="1.0.0"
)

class ChatRequest(BaseModel):
    session_id: str
    message: str

class ChatResponse(BaseModel):
    response: str
    emotional_state: dict

@app.get("/")
async def root():
    return {
        "status": "online",
        "identity": "ANIMA-OS",
        "owner": settings.OWNER,
        "mode": "Dual-Pass Emotional Infusion"
    }

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        pipeline = get_pipeline(request.session_id)
        response = await pipeline.process(request.message)
        return ChatResponse(
            response=response,
            emotional_state=pipeline.tracker.get_state()
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    # Ensure registry is loaded (simplified for demo)
    print("Initializing ANIMA-OS...")
    uvicorn.run(app, host="0.0.0.0", port=8000)
