"""Aşama 1 demo: Issue numarası ver → snapshot yazdır → clone et."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from dotenv import load_dotenv

load_dotenv(ROOT / ".env")

from packages.github import ForgeGitHub  # noqa: E402


def main() -> int:
    if len(sys.argv) < 2:
        print("Kullanim: python scripts/clone_from_issue.py <issue_number>")
        return 2

    number = int(sys.argv[1])
    workspaces = Path(
        __import__("os").environ.get("FORGE_WORKSPACES", str(ROOT / "workspaces"))
    )
    if not workspaces.is_absolute():
        workspaces = ROOT / workspaces

    gh = ForgeGitHub()
    issue = gh.get_issue(number)
    print("=== ISSUE ===")
    print(
        json.dumps(
            {
                "repo": issue.repo_full_name,
                "number": issue.number,
                "title": issue.title,
                "labels": issue.labels,
                "url": issue.html_url,
                "branch": issue.default_branch,
                "sha": issue.head_sha,
                "body_preview": (issue.body or "")[:400],
            },
            ensure_ascii=False,
            indent=2,
        )
    )

    dest = gh.clone_for_issue(issue, workspaces)
    print("=== CLONE ===")
    print(str(dest))
    print("Aşama 1 tamam: Issue okundu + repo indirgendi.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
