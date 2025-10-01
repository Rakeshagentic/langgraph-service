# src/app/services/job_store.py
from typing import Dict
from app.models.state import JobState, SectionSpec

class InMemoryJobStore:
    def __init__(self):
        self._store: Dict[str, JobState] = {}
    def put(self, state: JobState):
        self._store[state.job_id] = state
    def get(self, job_id: str) -> JobState | None:
        return self._store.get(job_id)
