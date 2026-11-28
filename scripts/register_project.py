#!/usr/bin/env python3
"""Validate a repository_dispatch payload and update the ULTIMA future-project registry."""
import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EVENT_PATH = Path(os.environ.get("GITHUB_EVENT_PATH", ""))
TARGET = ROOT / "data" / "future_projects.json"
REPO_RE = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")
URL_RE = re.compile(r"^https://[A-Za-z0-9.-]+(?::[0-9]+)?(?:/[^\s]*)?$")

def main():
    if not EVENT_PATH.is_file():
        raise SystemExit("GITHUB_EVENT_PATH is missing")
    event = json.loads(EVENT_PATH.read_text(encoding="utf-8"))
    payload = event.get("client_payload") or {}
    name = str(payload.get("name", "")).strip()
    repository = str(payload.get("repository", "")).strip()
    url = str(payload.get("url", "")).strip()
    category = str(payload.get("category", "Weitere Projekte")).strip() or "Weitere Projekte"
    description = str(payload.get("description", "")).strip()
    branch = str(payload.get("default_branch", "main")).strip() or "main"
    if not name or len(name) > 100:
        raise SystemExit("Invalid project name")
    if not REPO_RE.fullmatch(repository):
        raise SystemExit("Invalid repository; expected owner/name")
    if url and not URL_RE.fullmatch(url):
        raise SystemExit("Website URL must be HTTPS")
    if len(category) > 80 or len(description) > 500:
        raise SystemExit("Category or description is too long")
    data = json.loads(TARGET.read_text(encoding="utf-8")) if TARGET.exists() else {"schema_version": 1, "projects": []}
    projects = data.setdefault("projects", [])
    record = {
        "name": name, "repository": repository, "url": url or None,
        "category": category, "description": description,
        "default_branch": branch, "registered_at": datetime.now(timezone.utc).isoformat()
    }
    for i, current in enumerate(projects):
        if current.get("repository", "").lower() == repository.lower():
            projects[i] = {**current, **record}
            break
    else:
        projects.append(record)
    data["schema_version"] = 1
    data["updated_at"] = datetime.now(timezone.utc).date().isoformat()
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Registered {repository} in ULTIMA UNITY")

if __name__ == "__main__":
    main()
