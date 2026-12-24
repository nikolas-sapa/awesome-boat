#!/usr/bin/env python3
"""Render README.md from resources.csv, validating every row against config.yaml.

Usage:
  python3 generate_readme.py          # render README.md
  python3 generate_readme.py --check  # validate + compare rendered output to README.md; exit 1 if it differs

Fails (exit 1) on: unknown category, duplicate ID, duplicate link, missing fields.
"""
import csv
import datetime
import difflib
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    print("pip install pyyaml", file=sys.stderr)
    sys.exit(1)

ROOT = Path(__file__).parent
CSV_PATH = ROOT / "resources.csv"
CONFIG = ROOT / "config.yaml"
OUT = ROOT / "README.md"
TICKER = ROOT / "data" / "ticker.csv"
FIELDS = ["id", "name", "category", "subcategory", "link", "author", "author_link",
          "active", "date_added", "description"]

def load_config():
    cfg = yaml.safe_load(CONFIG.read_text())
    return cfg["categories"], cfg.get("intro", ""), cfg.get("note", ""), cfg.get("primitives", []), cfg.get("badges", [])

def load_rows():
    with CSV_PATH.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def validate(rows, categories, primitives=()):
    known = {c["name"] for c in categories}
    allowed = set(primitives)
    ids, links = set(), set()
    errors = []
    for i, r in enumerate(rows, 2):
        for f in ("id", "name", "category", "link", "description"):
            if not r.get(f, "").strip():
                errors.append(f"line {i}: empty required field '{f}'")
        if r["category"] not in known:
            errors.append(f"line {i}: unknown category '{r['category']}'")
        for p in [p.strip() for p in r.get("primitives", "").split(",") if p.strip()]:
            if p not in allowed:
                errors.append(f"line {i}: unknown primitive '{p}' (allowed: {sorted(allowed)})")
        if r["id"] in ids:
            errors.append(f"line {i}: duplicate id '{r['id']}'")
        if r["link"] in links:
            errors.append(f"line {i}: duplicate link '{r['link']}'")
        ids.add(r["id"]); links.add(r["link"])
    return errors

def load_ticker_top(max_rows=10):
    """Return (as_of_date, [rows]) for the newest ticker snapshot, or None when absent/empty."""
    if not TICKER.exists():
        return None
    with TICKER.open(newline="", encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if r.get("date") and r.get("repo")]
    if not rows:
        return None
    latest = max(r["date"] for r in rows)
    snap = [r for r in rows if r["date"] == latest]
    snap.sort(key=lambda r: int(r.get("stars") or 0), reverse=True)
    return latest, snap[:max_rows]

def render_pulse(ticker):
    as_of, snap = ticker
    github_entries = 0
    with CSV_PATH.open(newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if "github.com" in r.get("link", "") and r.get("active", "").strip().upper() == "TRUE":
                github_entries += 1
    lines = ["## Ecosystem pulse", "",
             f"<sub>Top {len(snap)} GitHub-hosted entries by stars, collected nightly from the "
             f"GitHub API. As of {as_of}; {github_entries} active GitHub-hosted entries in the list.</sub>",
             "", "| Repository | Stars | Forks |", "|---|---:|---:|"]
    for r in snap:
        lines.append(f"| [{r['repo']}](https://github.com/{r['repo']}) | {r['stars']} | {r['forks']} |")
    lines.append("")
    return lines

def entry_line(r):
    """One list line: name, description, then primitives as inline-code chips."""
    tags = " ".join(f"`{p}`" for p in r.get("primitives", "").split(",") if p.strip())
    return f"- [{r['name']}]({r['link']}) — {r['description']}" + (f" {tags}" if tags else "")

def render(rows, categories, intro, note, today=None, badges=None):
    if today is None:
        today = datetime.date.today()
    badges = badges if badges is not None else []
    lines = ["# awesome-boat", ""]
    lines += [b for b in badges]
    if badges:
        lines.append("")
    lines += [f"[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)", "",
             intro, "",
             f"<sub>{note}</sub>", ""]
    ticker = load_ticker_top()
    if ticker:
        lines += render_pulse(ticker)
    lines += ["## Table of Contents", ""]
    for c in categories:
        n = sum(1 for r in rows if r["category"] == c["name"] and r["active"].strip().upper() == "TRUE")
        lines.append(f"- [{c['name']}](#{c['name'].lower().replace(' ', '-').replace('&', '').replace(',', '')}) — {n}")
    lines += ["", "---", ""]
    for c in categories:
        sub = [r for r in rows if r["category"] == c["name"] and r["active"].strip().upper() == "TRUE"]
        if not sub:
            continue
        lines += [f"## {c['name']}", ""]
        if c.get("description"):
            lines += [f"_{c['description']}_", ""]
        subs = sorted({r["subcategory"] for r in sub if r.get("subcategory", "").strip()})
        if subs:
            for s in subs:
                lines += [f"### {s}", ""]
                for r in [x for x in sub if x["subcategory"] == s]:
                    lines.append(entry_line(r))
                lines.append("")
        else:
            for r in sorted(sub, key=lambda x: x["name"].lower()):
                lines.append(entry_line(r))
            lines.append("")
    lines += ["---", "",
              f"**Adding something?** Open an issue or PR — one line on what it does and a link is enough. See [CONTRIBUTING.md](CONTRIBUTING.md).",
              "", f"<sub>Descriptions are the authors' own, compressed. Snapshot discipline: stats quoted per-entry carry their capture date. Last render: {today.isoformat()}.</sub>", ""]
    return "\n".join(lines)

def main():
    categories, intro, note, primitives, badges_cfg = load_config()
    rows = load_rows()
    errors = validate(rows, categories, primitives)
    if errors:
        print("VALIDATION FAILED:")
        for e in errors: print(" -", e)
        sys.exit(1)
    output = render(rows, categories, intro, note, badges=badges_cfg)
    if "--check" in sys.argv[1:]:
        current = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
        if output != current:
            diff = "\n".join(difflib.unified_diff(
                current.splitlines(), output.splitlines(),
                fromfile="README.md (committed)", tofile="README.md (rendered)", lineterm=""))
            print("README.md is out of date; run `make render` and commit:\n" + diff)
            sys.exit(1)
        print("OK: README.md matches the registry render")
        return
    OUT.write_text(output, encoding="utf-8")
    active = sum(1 for r in rows if r["active"].strip().upper() == "TRUE")
    print(f"OK: {active} active of {len(rows)} entries -> README.md")

if __name__ == "__main__":
    main()
