from typing import List
from app.models.state import Chunk
import math

def score_chunks(chunks: List[Chunk], query: str) -> List[Chunk]:
    # simple BM25-ish heuristic for demo; replace with re-ranker
    q = set(query.lower().split())
    def s(c: Chunk):
        t = c.text.lower()
        overlap = sum(1 for w in q if w in t)
        return c.score + overlap / math.log(3 + c.tokens)
    return sorted(chunks, key=s, reverse=True)
