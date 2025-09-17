import os
import httpx
from .models import Candidate, EvidenceItem
from datetime import datetime, timezone

GITHUB_API = "https://api.github.com/graphql"
TOKEN = os.getenv("GITHUB_TOKEN")

async def fetch_github_activity(handle: str) -> list[EvidenceItem]:
    """Fetch repos and commits using GitHub GraphQL."""
    headers = {"Authorization": f"Bearer {TOKEN}"}
    query = """
    query($login: String!, $cursor: String) {
      user(login: $login) {
        repositories(first: 50, after: $cursor, orderBy: {field: UPDATED_AT, direction: DESC}) {
          nodes {
            name
            url
            pushedAt
            defaultBranchRef {
              target {
                ... on Commit {
                  history(first: 20) {
                    edges {
                      node { oid committedDate message }
                    }
                  }
                }
              }
            }
          }
          pageInfo { hasNextPage endCursor }
        }
      }
    }"""
    items: list[EvidenceItem] = []
    cursor = None
    async with httpx.AsyncClient(timeout=None) as client:
        while True:
            resp = await client.post(
                GITHUB_API, json={"query": query, "variables": {"login": handle, "cursor": cursor}}, headers=headers
            )
            data = resp.json()["data"]["user"]["repositories"]
            for repo in data["nodes"]:
                for commit in repo["defaultBranchRef"]["target"]["history"]["edges"]:
                    c = commit["node"]
                    items.append(
                        EvidenceItem(
                            source="github",
                            url=repo["url"],
                            date=c["committedDate"],
                            type="commit",
                            snippet=c["message"][:200],
                            metrics={"repo": repo["name"], "oid": c["oid"]},
                        )
                    )
            if not data["pageInfo"]["hasNextPage"]:
                break
            cursor = data["pageInfo"]["endCursor"]
    return items
