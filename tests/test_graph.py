# tests/test_graph.py
from graph.build import build_graph
from app.models.state import JobState, SectionSpec

def test_graph_happy_path():
    graph = build_graph()
    state = JobState(
        job_id="t1",
        user_question="Cover CRM functional and technical architecture; focus now on functional architecture.",
        section=SectionSpec(title="CRM Functional Architecture"),
        stores=["azure_ai_search","db2"]
    )
    out = graph.invoke(state)
    assert out.phase == "done"
    assert out.styled_section
