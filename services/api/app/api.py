from fastapi import APIRouter, Depends
from .schemas import Candidate, Report
from .scoring import build_scorecard
from .connectors.github import fetch_github_activity

router = APIRouter()

@router.post("/ingest", response_model=list)
async def ingest(candidate: Candidate):
    items = await fetch_github_activity(candidate.github_url.split("/")[-1])
    return [i.__dict__ for i in items]

@router.post("/score", response_model=Report)
async def score(candidate: Candidate):
    items = await fetch_github_activity(candidate.github_url.split("/")[-1])
    scores = build_scorecard(items)
    return Report(candidate=candidate, scores=scores)
