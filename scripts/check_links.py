#!/usr/bin/env python3
"""Check every link in resources.csv.

GitHub links are resolved with `gh api` (reliable, no bot-walls); everything
else over HTTPS. Results go to data/link-check-latest.json. When dead links
exist, one open tracking issue ("Link check: N dead") is created or updated.

Dead means 404/410. Rate-limited or blocked responses (403/429/999) and
network errors are reported as "error", not dead — a checker must never
accuse a live link.
"""
import csv
import datetime
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSV_PATH = ROOT / "resources.csv"
OUT = ROOT / "data" / "link-check-latest.json"
UA = "awesome-boat-link-checker"
TIMEOUT = 25


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, timeout=TIMEOUT + 15)


def gh_repo_info(owner_repo):
    """Return (status, archived) for 'owner/repo' via gh api, or ('error', None)."""
    p = run(["gh", "api", f"repos/{owner_repo}"])
    if p.returncode == 0:
        data = json.loads(p.stdout)
        return "ok", data.get("archived", False)
    if "404" in p.stderr or "Not Found" in p.stderr:
        return "dead", None
    return "error", None


def check_http(link):
    """Best-effort HTTP status via curl, following redirects."""
    for method in ("HEAD", "GET"):  # some servers reject HEAD
        p = run(["curl", "-sS", "-o", "/dev/null", "-w", "%{http_code}", "-L",
                 "-A", UA, "--max-time", str(TIMEOUT), "-X", method, link])
        if p.returncode == 0 and p.stdout.strip().isdigit():
            return p.stdout.strip()
    return "error"


def check_link(link):
    parsed = link.split("//", 1)[-1].split("/")
    if parsed and parsed[-1] == "":
        link = link.rstrip("/")
        parsed = link.split("//", 1)[-1].split("/")
    if len(parsed) >= 3 and parsed[0] == "github.com":
        owner_repo = f"{parsed[1]}/{parsed[2]}"
        status, archived = gh_repo_info(owner_repo)
        verdict = "ok" if status == "ok" else ("dead" if status == "dead" else "error")
        # archived repos stay "ok" (the link is alive) but are surfaced in the
        # JSON's "archived" list for the stale-entry review.
        return {"link": link, "repo": owner_repo, "status": status,
                "archived": archived, "verdict": verdict}
    status = check_http(link)
    if status in ("404", "410"):
        verdict = "dead"          # definitively gone
    elif status.startswith(("2", "3")):
        verdict = "ok"
    else:
        # 403/429/999 = bot-walls, 5xx = transient, "error" = network failure.
        # Never counted as dead.
        verdict = "error"
    return {"link": link, "status": status, "verdict": verdict, "archived": None}


def main():
    links = sorted({r["link"].strip() for r in csv.DictReader(CSV_PATH.open(newline="", encoding="utf-8"))})
    results = [check_link(link) for link in links]
    for r in results:
        print(f"  {r['verdict']:5s} {r['link']}", file=sys.stderr)
    dead = [r for r in results if r["verdict"] == "dead"]
    errored = [r for r in results if r["verdict"] == "error"]
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    OUT.parent.mkdir(parents=True, exist_ok=True)

    # Write only when the result sets change: an unchanged checked_at keeps the
    # file stable across runs, so bot commits never churn over timestamps.
    def fingerprint(d):
        return (sorted(x["link"] for x in d["dead"]),
                sorted(x["link"] for x in d["error"]),
                sorted(d["archived"]))
    if OUT.exists():
        try:
            prev = json.loads(OUT.read_text(encoding="utf-8"))
            if fingerprint(prev) == (fingerprint({"dead": dead, "error": errored,
                                                  "archived": [r["repo"] for r in results if r.get("archived")]})):
                print(f"{len(results)} links checked: {len(dead)} dead, {len(errored)} error, "
                      f"{len(results) - len(dead) - len(errored)} ok (unchanged since {prev.get('checked_at')})")
                return
        except (json.JSONDecodeError, KeyError):
            pass  # unreadable previous file: overwrite
    OUT.write_text(json.dumps({
        "checked_at": now,
        "total": len(results),
        "dead": dead,
        "error": errored,
        "archived": [r["repo"] for r in results if r.get("archived")],
    }, indent=2) + "\n", encoding="utf-8")
    print(f"{len(results)} links checked: {len(dead)} dead, {len(errored)} error, "
          f"{len(results) - len(dead) - len(errored)} ok -> {OUT.relative_to(ROOT)}")

    token = os.environ.get("GITHUB_TOKEN")
    env = os.environ.copy()
    if not token:
        print("GITHUB_TOKEN not set; skipping tracking-issue update", file=sys.stderr)
        return
    if not dead:
        print("No dead links; no tracking issue needed.", file=sys.stderr)
        return
    title = f"Link check: {len(dead)} dead"
    q = subprocess.run(["gh", "issue", "list", "--state", "open", "--json", "number,title"],
                       capture_output=True, text=True, env=env)
    body = [f"Automated link check on {now} found **{len(dead)} dead** "
            f"of {len(results)} links.", "",
            "| Link | Status |", "|---|---|"]
    for r in dead:
        body.append(f"| {r['link']} | {r['status']} |")
    if errored:
        body += ["", f"_{len(errored)} link(s) could not be checked (blocked or rate-limited); "
                     "not counted as dead._"]
    body += ["", "Dead links are **not** auto-removed: they get `active=FALSE` "
              "by human decision. Assign a fix or archive the entry."]
    if q.returncode == 0:
        existing = [i for i in json.loads(q.stdout) if i["title"].startswith("Link check:")]
        if existing:
            subprocess.run(["gh", "issue", "edit", str(existing[0]["number"]),
                            "--title", title, "--body", "\n".join(body)], env=env)
            print(f"updated tracking issue #{existing[0]['number']}", file=sys.stderr)
            return
    subprocess.run(["gh", "issue", "create", "--title", title,
                    "--body", "\n".join(body)], env=env)
    print("created tracking issue", file=sys.stderr)


if __name__ == "__main__":
    main()
