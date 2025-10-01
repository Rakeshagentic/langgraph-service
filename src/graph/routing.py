# src/graph/routing.py
from app.models.state import JobState

def should_retry(state: JobState) -> bool:
    return state.error is not None

def is_done(state: JobState) -> bool:
    return state.phase == "done"
