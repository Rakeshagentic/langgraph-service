from langgraph.graph import StateGraph, END
from app.models.state import JobState
from graph.nodes import node_plan, node_retrieve, node_compose, node_style

def build_graph(adapters=None):
    graph = StateGraph(JobState)
    graph.add_node("plan", node_plan)
    def _retrieve(state: JobState):
        return node_retrieve(state, adapters or {})
    graph.add_node("retrieve", _retrieve)
    graph.add_node("compose", node_compose)
    graph.add_node("style", node_style)

    graph.set_entry_point("plan")
    graph.add_edge("plan", "retrieve")
    graph.add_edge("retrieve", "compose")
    graph.add_edge("compose", "style")
    graph.add_edge("style", END)
    return graph.compile()
