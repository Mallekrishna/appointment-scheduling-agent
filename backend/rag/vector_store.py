# backend/rag/vector_store.py
from typing import List, Tuple
from .embeddings import simple_embed
import math


class InMemoryVectorStore:
    def __init__(self):
        self.docs: List[Tuple[str, List[float]]] = []  # (text, embedding)

    def add_document(self, text: str):
        emb = simple_embed(text)
        self.docs.append((text, emb))

    def similarity_search(self, query: str, k: int = 3) -> List[str]:
        q_emb = simple_embed(query)

        def cosine(a, b):
            return sum(x * y for x, y in zip(a, b))

        scored = [(cosine(q_emb, emb), text) for (text, emb) in self.docs]
        scored.sort(reverse=True, key=lambda x: x[0])
        return [text for (_, text) in scored[:k]]
