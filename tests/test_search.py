from jobfeed.feed import search

JOBS = [
    {"id": "1", "company": "A", "title": "Data Analyst", "city": "PUNE", "experience": "0-2 yrs", "posted_on": "2026-11-01", "url": "https://x/1"},
    {"id": "2", "company": "B", "title": "Business Analyst", "city": "Pune", "experience": "Fresher", "posted_on": "2026-11-20", "url": "https://x/2"},
    {"id": "3", "company": "C", "title": "Senior Analyst", "city": "Pune", "experience": "3-5 years", "posted_on": "2026-11-25", "url": "https://x/3"},
    {"id": "4", "company": "D", "title": "Data Analyst", "city": "bangalore", "experience": "Internship", "posted_on": "2026-11-10", "url": "https://x/4"},
    {"id": "5", "company": "A", "title": "data analyst", "city": "pune", "experience": "0-2 yrs", "posted_on": "2026-11-01", "url": "https://x/1?utm_source=feed"},
]

def ids(rows):
    return [r["id"] for r in rows]

def test_search_city_and_role_newest_first():
    assert ids(search(JOBS, city="pune", role_contains="ANALYST")) == ["2", "1"]

def test_search_city_alias_and_normalized_output():
    rows = search(JOBS, city="Bengaluru")
    assert ids(rows) == ["4"] and rows[0]["city"] == "Bengaluru"

def test_search_fresher_only_false_includes_senior():
    assert ids(search(JOBS, city="Pune", fresher_only=False)) == ["3", "2", "1"]

def test_search_no_filters_returns_deduped_fresher_feed():
    assert ids(search(JOBS)) == ["2", "4", "1"]
