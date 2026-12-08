"""HTTP API for the job feed. Run locally: uvicorn app:app --reload"""
from fastapi import FastAPI, Query

from jobfeed.feed import load, search

JOBS = load()
app = FastAPI(title="Pehla Kadam job feed")


@app.get("/")
def root():
    return {"try": "/jobs?city=Pune&q=analyst", "docs": "/docs"}


@app.get("/jobs")
def jobs(
    city: str | None = None,
    q: str | None = Query(None, description="Case-insensitive substring of the job title"),
    fresher_only: bool = True,
):
    results = search(JOBS, city=city, role_contains=q, fresher_only=fresher_only)
    return {"count": len(results), "jobs": results}
