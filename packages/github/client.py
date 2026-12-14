"""Aşama 1: Issue oku + repo clone."""
from __future__ import annotations

import os
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path

from github import Auth, Github


@dataclass
class IssueSnapshot:
    number: int
    title: str
    body: str
    labels: list[str]
    html_url: str
    repo_full_name: str
    default_branch: str
    clone_url: str
    head_sha: str


class ForgeGitHub:
    def __init__(self, token: str | None = None, repo_full_name: str | None = None):
        self.token = (token or os.environ["GITHUB_TOKEN"]).strip()
        self.repo_full_name = (repo_full_name or os.environ["FORGE_REPO"]).strip()
        self.gh = Github(auth=Auth.Token(self.token))
        self.repo = self.gh.get_repo(self.repo_full_name)

    def get_issue(self, number: int) -> IssueSnapshot:
        issue = self.repo.get_issue(number)
        branch = self.repo.default_branch
        head = self.repo.get_branch(branch).commit.sha
        # Prefer HTTPS clone with token embedded for private repos
        clone_url = self.repo.clone_url
        if clone_url.startswith("https://") and self.token:
            clone_url = clone_url.replace(
                "https://", f"https://x-access-token:{self.token}@", 1
            )
        return IssueSnapshot(
            number=issue.number,
            title=issue.title or "",
            body=issue.body or "",
            labels=[l.name for l in issue.labels],
            html_url=issue.html_url,
            repo_full_name=self.repo.full_name,
            default_branch=branch,
            clone_url=clone_url,
            head_sha=head,
        )

    def clone_for_issue(self, issue: IssueSnapshot, workspaces: Path) -> Path:
        safe = re.sub(r"[^a-zA-Z0-9_-]+", "-", self.repo_full_name.lower())
        dest = workspaces / f"{safe}-issue-{issue.number}"
        workspaces.mkdir(parents=True, exist_ok=True)
        if dest.exists():
            # refresh
            subprocess.run(
                ["git", "-C", str(dest), "fetch", "--all", "--prune"],
                check=True,
                capture_output=True,
                text=True,
            )
            subprocess.run(
                ["git", "-C", str(dest), "checkout", issue.default_branch],
                check=True,
                capture_output=True,
                text=True,
            )
            subprocess.run(
                ["git", "-C", str(dest), "reset", "--hard", f"origin/{issue.default_branch}"],
                check=True,
                capture_output=True,
                text=True,
            )
            return dest

        subprocess.run(
            [
                "git",
                "clone",
                "--branch",
                issue.default_branch,
                "--single-branch",
                issue.clone_url,
                str(dest),
            ],
            check=True,
            capture_output=True,
            text=True,
        )
        return dest
