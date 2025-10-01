from app.logging.logger import with_ctx
from app.models.state import JobState
from agents.planner_agent import run_planner
from agents.retriever_agent import run_retriever
from agents.composer_agent import run_composer
from agents.stylist_agent import run_stylist
from retrievers.in_memory import InMemoryRetriever
from retrievers.base import Doc

def node_plan(state: JobState) -> JobState:
    log = with_ctx(state.job_id)
    log.info({"event":"node_start","node":"plan"})
    ns = run_planner(state)
    log.info({"event":"node_end","node":"plan","planned":len(ns.planned_queries)})
    return ns

def node_retrieve(state: JobState, adapters) -> JobState:
    log = with_ctx(state.job_id)
    log.info({"event":"node_start","node":"retrieve"})
    ns = run_retriever(state, adapters)
    log.info({"event":"node_end","node":"retrieve","relevant":len(ns.relevant)})
    return ns

def node_compose(state: JobState) -> JobState:
    log = with_ctx(state.job_id)
    log.info({"event":"node_start","node":"compose"})
    ns = run_composer(state)
    log.info({"event":"node_end","node":"compose","len":len(ns.draft_section or '')})
    return ns

def node_style(state: JobState) -> JobState:
    log = with_ctx(state.job_id)
    log.info({"event":"node_start","node":"style"})
    ns = run_stylist(state)
    log.info({"event":"node_end","node":"style","citations":len(ns.citations)})
    return ns
