#!/usr/bin/env python3
"""Render README.md from resources.csv, validating every row against config.yaml.

Usage: python3 generate_readme.py
Fails (exit 1) on: unknown category, duplicate ID, duplicate link, missing fields.
"""
import csv
import datetime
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

FIELDS = ["id", "name", "category", "subcategory", "link", "author", "author_link",
          "active", "date_added", "description"]

def load_config():
    cfg = yaml.safe_load(CONFIG.read_text())
    return cfg["categories"], cfg.get("intro", ""), cfg.get("note", "")

def load_rows():
    with CSV_PATH.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def validate(rows, categories):
    known = {c["name"] for c in categories}
    ids, links = set(), set()
    errors = []
    for i, r in enumerate(rows, 2):
        for f in ("id", "name", "category", "link", "description"):
            if not r.get(f, "").strip():
                errors.append(f"line {i}: empty required field '{f}'")
        if r["category"] not in known:
            errors.append(f"line {i}: unknown category '{r['category']}'")
        if r["id"] in ids:
            errors.append(f"line {i}: duplicate id '{r['id']}'")
        if r["link"] in links:
            errors.append(f"line {i}: duplicate link '{r['link']}'")
        ids.add(r["id"]); links.add(r["link"])
    return errors

def render(rows, categories, intro, note):
    today = datetime.date.today().isoformat()
    lines = ["# awesome-boat", "",
             f"[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)", "",
             intro, "",
             f"<sub>{note}</sub>", "",
             "## Table of Contents", ""]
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
                    lines.append(f"- [{r['name']}]({r['link']}) — {r['description']}")
                lines.append("")
        else:
            for r in sorted(sub, key=lambda x: x["name"].lower()):
                lines.append(f"- [{r['name']}]({r['link']}) — {r['description']}")
            lines.append("")
    lines += ["---", "",
              f"**Adding something?** Open an issue or PR — one line on what it does and a link is enough. See [CONTRIBUTING.md](CONTRIBUTING.md).",
              "", f"<sub>Descriptions are the authors' own, compressed. Snapshot discipline: stats quoted per-entry carry their capture date. Last render: {today}.</sub>", ""]
    return "\n".join(lines)

def main():
    categories, intro, note = load_config()
    rows = load_rows()
    errors = validate(rows, categories)
    if errors:
        print("VALIDATION FAILED:")
        for e in errors: print(" -", e)
        sys.exit(1)
    OUT.write_text(render(rows, categories, intro, note), encoding="utf-8")
    active = sum(1 for r in rows if r["active"].strip().upper() == "TRUE")
    print(f"OK: {active} active of {len(rows)} entries -> README.md")

if __name__ == "__main__":
    main()
