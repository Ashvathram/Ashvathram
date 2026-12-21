"""Rewrite the README's `git log` block with my latest public commits.

Runs daily in .github/workflows/activity.yml. Reads GITHUB_TOKEN from the
environment if present (higher rate limit); works without it locally.
Only the text between the LOG markers changes.
"""

from __future__ import annotations

import json
import os
import re
import sys
import urllib.request
from pathlib import Path

USER = "Ashvathram"
README = Path(__file__).resolve().parent.parent / "README.md"
START, END = "<!--LOG:START-->", "<!--LOG:END-->"
SKIP_REPOS = {USER, "neetcode-submissions"}  # profile repo itself; auto-synced solutions
MAX_REPOS, MAX_LINES, MSG_WIDTH, PER_REPO = 8, 8, 42, 2


def get(url: str):
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json", "User-Agent": "profile-log"})
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def main() -> int:
    repos = get(f"https://api.github.com/users/{USER}/repos?type=owner&sort=pushed&per_page=50")
    repos = [r for r in repos if not r["fork"] and not r["archived"] and r["name"] not in SKIP_REPOS][:MAX_REPOS]

    commits = []
    for r in repos:
        try:
            items = get(f"https://api.github.com/repos/{USER}/{r['name']}/commits?author={USER}&per_page=10")
        except Exception as e:  # empty repo -> 409; keep going
            print(f"skip {r['name']}: {e}", file=sys.stderr)
            continue
        kept = 0
        for c in items:
            msg = c["commit"]["message"].splitlines()[0].strip()
            if msg.lower().startswith("merge "):
                continue
            if kept == PER_REPO:
                break
            kept += 1
            commits.append((c["commit"]["author"]["date"], c["sha"][:7], r["name"], msg))

    commits.sort(reverse=True)
    commits = commits[:MAX_LINES]
    if not commits:
        print("no commits found; leaving README unchanged", file=sys.stderr)
        return 0

    width = max(len(name) for _, _, name, _ in commits)
    lines = []
    for date, sha, name, msg in commits:
        if len(msg) > MSG_WIDTH:
            msg = msg[: MSG_WIDTH - 1].rstrip() + "…"
        lines.append(f"{sha}  {date[:10]}  {name.ljust(width)}  {msg}")
    block = f"{START}\n```console\n$ git log --oneline   # my latest public commits, refreshed daily\n" + "\n".join(lines) + f"\n```\n{END}"

    text = README.read_text(encoding="utf-8")
    new, n = re.subn(re.escape(START) + r".*?" + re.escape(END), lambda _: block, text, flags=re.S)
    if n != 1:
        print("LOG markers not found exactly once", file=sys.stderr)
        return 1
    if new != text:
        README.write_text(new, encoding="utf-8")
        print("README updated")
    else:
        print("no change")
    return 0


if __name__ == "__main__":
    sys.exit(main())
