# src/agents/stylist_agent.py
from app.models.state import JobState
from llm.provider import OpenAILLM

QA_PROMPT = """You are Agent 4 (QA/Stylist).
Given the draft, validate for hallucinations against citations, improve clarity, and standardize style.
If any statement lacks support from cited chunks, flag it and propose a fix.
Return JSON with fields: 'final_text', 'citations' (list of chunk_ids used).
DRAFT:
{draft}
"""

def run_stylist(state: JobState) -> JobState:
    llm = OpenAILLM()
    result = llm.complete(QA_PROMPT.format(draft=state.draft_section))
    # assume well-formed; in prod parse robustly
    import json, re
    js = json.loads(result)
    state.styled_section = js.get("final_text", state.draft_section)
    state.citations = js.get("citations", [])
    state.phase = "done"
    return state
