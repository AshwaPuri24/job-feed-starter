# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
Run the tests: `pip install pytest && pytest -q`. See `ISSUE.md` and `NOTES.md`.

## API (backend track)
Live: https://job-feed-starter-green.vercel.app/jobs?city=Pune&q=analyst (Swagger UI at `/docs`)
```
pip install fastapi uvicorn
uvicorn app:app --reload
curl "http://127.0.0.1:8000/jobs?city=Pune&q=analyst"
```
Query params: `city` (alias/case aware, e.g. `bangalore` -> Bengaluru), `q` (title substring), `fresher_only` (default `true`). Returns `{"count": n, "jobs": [...]}` newest first.
