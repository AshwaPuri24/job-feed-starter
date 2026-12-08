import pytest

pytest.importorskip("httpx")
from fastapi.testclient import TestClient

from app import app

client = TestClient(app)

def test_jobs_endpoint_filters_and_sorts():
    body = client.get("/jobs", params={"city": "Pune", "q": "analyst"}).json()
    assert body["count"] == len(body["jobs"]) > 0
    assert all(j["city"] == "Pune" and "analyst" in j["title"].lower() for j in body["jobs"])
    dates = [j["posted_on"] for j in body["jobs"]]
    assert dates == sorted(dates, reverse=True)

def test_jobs_endpoint_unfiltered_is_fresher_feed():
    assert client.get("/jobs").json()["count"] == 164
