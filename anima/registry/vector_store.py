# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# https://github.com/Vecesta-co/ANIMA-OpenSource
# ═══════════════════════════════════════════════════════════════════════

import chromadb
from typing import List, Dict, Any
from anima.config import settings

class AnimaVectorStore:
    """
    ChromaDB adapter for semantic search of emotions and situations.
    """
    def __init__(self, embedding_function: Any = None):
        self.client = chromadb.PersistentClient(path=settings.chroma_path)
        if embedding_function:
            self.emotions = self.client.get_or_create_collection("anima_emotions", embedding_function=embedding_function)
            self.situations = self.client.get_or_create_collection("anima_situations", embedding_function=embedding_function)
        else:
            self.emotions = self.client.get_or_create_collection("anima_emotions")
            self.situations = self.client.get_or_create_collection("anima_situations")

    def query_emotions(self, text: str, n_results: int) -> list[dict]:
        return self.emotions.query(query_texts=[text], n_results=n_results)

    def query_situations(self, text: str, n_results: int) -> list[dict]:
        return self.situations.query(query_texts=[text], n_results=n_results)

    def upsert_emotion(self, emotion_id: str, document: str, metadata: dict):
        self.emotions.upsert(ids=[emotion_id], documents=[document], metadatas=[metadata])

    def upsert_situation(self, situation_id: str, document: str, metadata: dict):
        self.situations.upsert(ids=[situation_id], documents=[document], metadatas=[metadata])
