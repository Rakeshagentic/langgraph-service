# src/app/models/requests.py
from pydantic import BaseModel
from typing import List

class StartJobRequest(BaseModel):
    user_question: str
    section_title: str
    focus: str = "functional_architecture"
    stores: List[str] = ["azure_ai_search","db2"]
    notes: str | None = None
