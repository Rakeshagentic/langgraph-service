# src/retrievers/base.py
from typing import List, Protocol
class Doc:
    def __init__(self, id: str, text: str, source: str, score: float):
        self.id, self.text, self.source, self.score = id, text, source, score

class BaseRetriever(Protocol):
    def search(self, query: str, top_k: int=20) -> List[Doc]: ...
