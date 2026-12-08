"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}
DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "jobs.json"

def load(path=DATA_PATH):
    with open(path, encoding="utf-8", newline="") as f:
        return json.load(f)

def normalize_city(city):
    c = " ".join(city.split())
    return CITY_ALIASES.get(c.lower(), c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(map(int, nums)) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def _norm(text):
    return " ".join(text.split()).casefold()

def canonical_url(url):
    """Drop query string and fragment (utm_* tracking etc.) and trailing slash."""
    s = urlsplit(url.strip())
    return urlunsplit((s.scheme.lower(), s.netloc.lower(), s.path.rstrip("/"), "", ""))

def dedupe(jobs):
    """Remove the same post listed twice: same company + title + city (any case/spacing/alias)
    or the same URL once tracking params are stripped. Keeps the first occurrence."""
    seen, out = set(), []
    for j in jobs:
        keys = {("post", _norm(j["company"]), _norm(j["title"]), normalize_city(j["city"]))}
        if j.get("url"):
            keys.add(("url", canonical_url(j["url"])))
        if not keys & seen:
            seen |= keys
            out.append(j)
    return out

def _clean(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs)]

def fresher_feed(jobs):
    return [j for j in _clean(jobs) if is_fresher(j)]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Cleaned feed filtered by city (alias/case aware) and title substring, newest first."""
    pool = fresher_feed(jobs) if fresher_only else _clean(jobs)
    if city and city.strip():
        pool = [j for j in pool if j["city"] == normalize_city(city)]
    if role_contains and role_contains.strip():
        q = _norm(role_contains)
        pool = [j for j in pool if q in _norm(j["title"])]
    return sorted(pool, key=lambda j: j.get("posted_on", ""), reverse=True)
