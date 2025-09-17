from dataclasses import dataclass, field
from typing import List, Dict, Optional

@dataclass
class Candidate:
    id: str
    name: Optional[str] = None
    github_url: Optional[str] = None
    usernames: List[str] = field(default_factory=list)
    emails: List[str] = field(default_factory=list)
    domains: List[str] = field(default_factory=list)
    location_hint: Optional[str] = None
    company_hint: Optional[str] = None

@dataclass
class EvidenceItem:
    source: str
    url: str
    date: str
    type: str
    snippet: Optional[str] = None
    metrics: Dict[str, object] = field(default_factory=dict)

@dataclass
class Score:
    score: int
    evidence: List[EvidenceItem]

@dataclass
class ScoreCard:
    delivery: Score
    quality: Score
    learning: Score
    teamwork: Score
    product: Score
    innovation: Score

@dataclass
class Report:
    candidate: Candidate
    scores: ScoreCard
