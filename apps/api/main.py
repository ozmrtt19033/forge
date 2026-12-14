"""forge.miyelin.com API iskeleti — aşama 1: health + manuel clone endpoint."""
from __future__ import annotations

import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
load_dotenv(ROOT / ".env")

from packages.github import ForgeGitHub  # noqa: E402

app = FastAPI(title="Forge", version="0.1.0")


class CloneRequest(BaseModel):
    issue_number: int


@app.get("/health")
def health():
    return {
        "ok": True,
        "service": "forge",
        "host": "forge.miyelin.com",
        "stage": 1,
        "repo": os.getenv("FORGE_REPO"),
    }


@app.post("/v1/clone")
def clone_issue(body: CloneRequest):
    try:
        gh = ForgeGitHub()
        issue = gh.get_issue(body.issue_number)
        workspaces = Path(os.getenv("FORGE_WORKSPACES", str(ROOT / "workspaces")))
        if not workspaces.is_absolute():
            workspaces = ROOT / workspaces
        dest = gh.clone_for_issue(issue, workspaces)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e)) from e

    return {
        "ok": True,
        "issue": {
            "number": issue.number,
            "title": issue.title,
            "url": issue.html_url,
            "labels": issue.labels,
        },
        "workspace": str(dest),
        "sha": issue.head_sha,
    }
