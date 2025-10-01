# src/app/api/deps.py
from functools import lru_cache
from app.services.job_store import InMemoryJobStore
from app.config.settings import Settings
from graph.build import build_graph
from retrievers.in_memory import InMemoryRetriever
from retrievers.base import Doc

@lru_cache
def get_settings():
    return Settings()

@lru_cache
def get_store():
    return InMemoryJobStore()

@lru_cache
def get_graph():
    # Plug adapters here; for demo, two in-memory stores
    adapters = {
        "azure_ai_search": InMemoryRetriever([
            Doc("A1","CRM functional architecture overview and RFPS2 capabilities mapping.","azure",0.7),
            Doc("A2","Tooling and program definitions relevant for RFP mention.","azure",0.6),
        ]),
        "db2": InMemoryRetriever([
            Doc("B1","Previous documents related to RFPS2; program, tool, capability taxonomy.","db2",0.8),
            Doc("B2","Technical architecture constraints and NFRs for CRM platform.","db2",0.65),
        ])
    }
    return build_graph(adapters)
