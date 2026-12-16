"""Resolve the conformance run id for the cross-import job and emit RUN_ID=... .

Reads GITHUB_TOKEN, GITHUB_REPOSITORY and (optional) INPUT_RUN_ID from the
environment; prints the line the workflow appends to $GITHUB_ENV.
"""
from __future__ import annotations

import json
import os
import sys
import urllib.request

tok = os.environ.get("GITHUB_TOKEN", "")
repo = os.environ.get("GITHUB_REPOSITORY", "")
rid = (os.environ.get("INPUT_RUN_ID") or "").strip()

if not rid:
    req = urllib.request.Request(
        f"https://api.github.com/repos/{repo}/actions/runs?per_page=30",
        headers={"Authorization": "Bearer " + tok, "Accept": "application/vnd.github+json",
                 "User-Agent": "hermes"})
    with urllib.request.urlopen(req, timeout=60) as r:
        data = json.load(r)
    runs = [x for x in data.get("workflow_runs", [])
            if x.get("name") == "ark-conformance" and x.get("status") == "completed"
            and x.get("conclusion") != "cancelled"]
    if not runs:
        print("no completed ark-conformance run found", file=sys.stderr)
        sys.exit(1)
    rid = str(runs[0]["id"])

print(f"RUN_ID={rid}")
