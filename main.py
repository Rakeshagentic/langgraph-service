# src/app/main.py
import uvicorn
from fastapi import FastAPI
from app.logging.logger import setup_logging
from app.api.routers import health, jobs

def create_app() -> FastAPI:
    setup_logging()
    app = FastAPI(title="LangGraph RFP Section Service", version="1.0.0")
    app.include_router(health.router, prefix="/api")
    app.include_router(jobs.router, prefix="/api")
    return app

app = create_app()

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8080, reload=True)
