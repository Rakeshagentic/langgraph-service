# src/app/models/state.py
from typing import List, Dict, Optional, Literal
from pydantic import BaseModel, Field

Phase = Literal["plan","retrieve","compose","style","done","error"]

class StoreQuery(BaseModel):
    store_id: str                 # e.g., "azure_ai_search" | "db2"
    query_text: str
    top_k: int = 20

class Chunk(BaseModel):
    id: str
    text: str
    source: str
    score: float
    tokens: int

class SectionSpec(BaseModel):
    title: str
    focus: Literal["functional","technical","functional_architecture","technical_architecture","architecture_only"] = "functional_architecture"
    notes: Optional[str] = None

class JobState(BaseModel):
    job_id: str
    user_question: str
    section: SectionSpec
    stores: List[str]
    planned_queries: List[StoreQuery] = Field(default_factory=list)
    retrieved: Dict[str, List[Chunk]] = Field(default_factory=dict)
    relevant: List[Chunk] = Field(default_factory=list)
    draft_section: Optional[str] = None
    styled_section: Optional[str] = None
    citations: List[str] = Field(default_factory=list)
    tokens_used_prompt: int = 0
    tokens_used_completion: int = 0
    phase: Phase = "plan"
    error: Optional[str] = None
