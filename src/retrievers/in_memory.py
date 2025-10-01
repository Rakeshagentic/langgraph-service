# src/retrievers/in_memory.py
from typing import List
from retrievers.base import BaseRetriever, Doc

class InMemoryRetriever(BaseRetriever):
    def __init__(self, corpus: List[Doc]): self.corpus = corpus
    def search(self, query: str, top_k: int=20) -> List[Doc]:
        q = query.lower().split()
        scored = []
        for d in self.corpus:
            score = sum(1 for w in q if w in d.text.lower())
            scored.append((score, d))
        scored.sort(key=lambda x: x[0], reverse=True)
        return [d for s,d in scored[:top_k]]
