from app.models.state import JobState
from llm.provider import OpenAILLM
from llm.prompts import COMPOSER_PROMPT

def run_composer(state: JobState) -> JobState:
    llm = OpenAILLM()
    context = "\n\n".join(f"[{c.id}] {c.text}" for c in state.relevant[:40])
    prompt = COMPOSER_PROMPT.format(
        section_title=state.section.title,
        focus=state.section.focus,
        question=state.user_question,
        context=context
    )
    text = llm.complete(prompt, temperature=0.2)
    state.draft_section = text
    state.phase = "style"
    return state
