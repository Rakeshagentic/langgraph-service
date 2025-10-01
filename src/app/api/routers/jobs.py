# src/app/api/routers/jobs.py
from fastapi import APIRouter, Depends, HTTPException
from app.models.requests import StartJobRequest
from app.models.responses import StartJobResponse, JobResult
from app.models.state import JobState, SectionSpec
from app.services.job_store import InMemoryJobStore
from app.services.idgen import new_job_id
from app.api.deps import get_graph, get_store
from app.logging.logger import with_ctx

router = APIRouter()

@router.post("/jobs", response_model=StartJobResponse)
def start_job(req: StartJobRequest, graph=Depends(get_graph), store: InMemoryJobStore=Depends(get_store)):
    job_id = new_job_id()
    state = JobState(
        job_id=job_id,
        user_question=req.user_question,
        section=SectionSpec(title=req.section_title, focus=req.focus, notes=req.notes),
        stores=req.stores,
    )
    store.put(state)
    log = with_ctx(job_id)
    log.info({"event":"job_received"})
    out = graph.invoke(state)
    store.put(out)
    return StartJobResponse(job_id=job_id, status=out.phase)

@router.get("/jobs/{job_id}", response_model=JobResult)
def get_job(job_id: str, store: InMemoryJobStore=Depends(get_store)):
    state = store.get(job_id)
    if not state:
        raise HTTPException(status_code=404, detail="job not found")
    return JobResult(
        job_id=job_id,
        status=state.phase,
        section_text=state.styled_section or state.draft_section,
        citations=state.citations
    )
