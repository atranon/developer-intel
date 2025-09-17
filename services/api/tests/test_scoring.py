from app.schemas import EvidenceItem
from app.scoring import compute_delivery

def test_delivery_scoring():
    items = [EvidenceItem(source="github", url="", date="", type="commit", metrics={}) for _ in range(10)]
    score = compute_delivery(items)
    assert 0 <= score.score <= 100
