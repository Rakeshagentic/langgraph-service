from app.models.state import JobState, StoreQuery, SectionSpec
from llm.provider import OpenAILLM

PROMPT = """You are Agent 1 (Planner). 
User question: {q}
Section: {section}
Stores: {stores}

Task: Propose concise retrieval queries per store focusing on FUNCTIONAL ARCHITECTURE only.
Return as lines: STORE_ID :: QUERY
"""

def run_planner(state: JobState) -> JobState:
    llm = OpenAILLM()
    content = llm.complete(PROMPT.format(
        q=state.user_question,
        section=state.section.model_dump(),
        stores=", ".join(state.stores)
    ))
    planned = []
    for line in content.splitlines():
        if "::" in line:
            store, q = [s.strip() for s in line.split("::",1)]
            planned.append(StoreQuery(store_id=store, query_text=q))
    state.planned_queries = planned
    state.phase = "retrieve"
    return state
