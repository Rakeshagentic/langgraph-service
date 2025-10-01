from typing import List, Dict
from app.models.state import JobState, Chunk
from retrievers.base import BaseRetriever
from agents.python_tools import score_chunks

def run_retriever(state: JobState, adapters: Dict[str, BaseRetriever]) -> JobState:
    results: Dict[str, List[Chunk]] = {}
    for q in state.planned_queries:
        adapter = adapters.get(q.store_id)
        if not adapter:
            continue
        docs = adapter.search(q.query_text, top_k=q.top_k)
        results[q.store_id] = [
            Chunk(
                id=d.id, text=d.text, source=d.source, score=d.score,
                tokens=10
            ) for d in docs
        ]
    merged = [c for chunks in results.values() for c in chunks]
    merged = score_chunks(merged, state.user_question)
    state.retrieved = results
    state.relevant = merged[:40]
    state.phase = "compose"
    return state
