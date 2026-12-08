import pytest

pytest.importorskip("httpx")
from fastapi.testclient import TestClient

from app import app

client = TestClient(app)

def test_jobs_endpoint_filters_and_sorts():
    body = client.get("/jobs", params={"city": "Pune", "q": "analyst"}).json()
    assert isinstance(body, list) and body
    assert all(j["city"] == "Pune" and "analyst" in j["title"].lower() for j in body)

def test_jobs_endpoint_unfiltered_is_fresher_feed_newest_first():
    body = client.get("/jobs").json()
    dates = [j["posted_on"] for j in body]
    assert len(body) == 164 and dates == sorted(dates, reverse=True)
