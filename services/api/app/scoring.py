from .models import EvidenceItem
from .schemas import Score, ScoreCard
from statistics import mean

def normalize(value, min_val, max_val):
    return int((value - min_val) / (max_val - min_val) * 100)

def compute_delivery(items: list[EvidenceItem]) -> Score:
    commits = [i for i in items if i.type == "commit"]
    frequency = len(commits)
    score = normalize(frequency, 0, 200)  # simple baseline
    return Score(score=score, evidence=commits[:5])

def build_scorecard(items: list[EvidenceItem]) -> ScoreCard:
    return ScoreCard(
        delivery=compute_delivery(items),
        quality=Score(0, []),   # placeholders for brevity
        learning=Score(0, []),
        teamwork=Score(0, []),
        product=Score(0, []),
        innovation=Score(0, [])
    )
