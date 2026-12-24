#!/usr/bin/env python3
"""Append tonight's stars/forks snapshot for every GitHub repo in resources.csv.

Writes data/ticker.csv (columns: date, repo, stars, forks), one row per repo
per run, keeping the last 90 days. Idempotent per day: rerunning replaces
that day's rows instead of duplicating them. Exits 0 even when the GitHub
API fails for some repos — the README render must never depend on this.
"""
import csv
import datetime
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSV_PATH = ROOT / "resources.csv"
TICKER = ROOT / "data" / "ticker.csv"
KEEP_DAYS = 90
FIELDS = ["date", "repo", "stars", "forks"]


def github_repos():
    repos = set()
    with CSV_PATH.open(newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            parts = r["link"].strip().rstrip("/").split("//")[-1].split("/")
            if len(parts) >= 3 and parts[0] == "github.com":
                repos.add(f"{parts[1]}/{parts[2]}")
    return sorted(repos)


def fetch(repo):
    p = subprocess.run(["gh", "api", f"repos/{repo}",
                        "--jq", '{"stars": .stargazers_count, "forks": .forks_count}'],
                       capture_output=True, text=True, timeout=60)
    if p.returncode != 0:
        print(f"  skip {repo}: {p.stderr.strip()[:120]}", file=sys.stderr)
        return None
    d = json.loads(p.stdout)
    return int(d["stars"]), int(d["forks"])


def main():
    today = datetime.date.today().isoformat()
    cutoff = (datetime.date.today() - datetime.timedelta(days=KEEP_DAYS)).isoformat()
    old = []
    if TICKER.exists():
        with TICKER.open(newline="", encoding="utf-8") as f:
            old = [r for r in csv.DictReader(f)
                   if r.get("date") and cutoff <= r["date"] < today]
    new = []
    for repo in github_repos():
        got = fetch(repo)
        if got:
            new.append({"date": today, "repo": repo, "stars": got[0], "forks": got[1]})
    rows = sorted(old + new, key=lambda r: (r["date"], r["repo"]))
    TICKER.parent.mkdir(parents=True, exist_ok=True)
    with TICKER.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)
    print(f"ticker: {len(new)} repos on {today} ({len(rows)} rows kept, {KEEP_DAYS}-day window)")


if __name__ == "__main__":
    main()
