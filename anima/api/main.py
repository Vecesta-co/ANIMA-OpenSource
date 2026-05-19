# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# https://github.com/Vecesta-co/ANIMA-OpenSource
# ═══════════════════════════════════════════════════════════════════════

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from anima.config import settings

from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    from anima.core.pipeline import AnimaPipeline
    from anima.adapters.openai import OpenAIAdapter
    adapter = OpenAIAdapter()
    app.state.pipeline = AnimaPipeline(adapter)
    yield

def create_app() -> FastAPI:
    app = FastAPI(
        title="ANIMA-OS API",
        description="Constructed and Owned by Vecêstá.co. Give your AI a soul.",
        version="0.1.0",
        lifespan=lifespan
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.get("/")
    async def root():
        return {
            "identity": "ANIMA-OS",
            "status": "online",
            "owner": "Vecêstá.co",
            "version": "0.1.0"
        }

    # Include routers
    from anima.api.routes import infuse, registry
    app.include_router(infuse.router)
    app.include_router(registry.router)

    return app

app = create_app()
