# src/app/models/responses.py
from pydantic import BaseModel
from typing import List, Optional

class StartJobResponse(BaseModel):
    job_id: str
    status: str

class JobResult(BaseModel):
    job_id: str
    status: str
    section_text: Optional[str]
    citations: List[str] = []
