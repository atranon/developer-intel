from celery import Celery
from .connectors.github import fetch_github_activity

celery_app = Celery(__name__, broker="redis://redis:6379/0")

@celery_app.task
def ingest_github(handle: str):
    return [e.__dict__ for e in asyncio.run(fetch_github_activity(handle))]
