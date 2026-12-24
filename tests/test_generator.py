"""Tests for generate_readme.py: validation rules, TOC counts, pulse section, golden render."""
import csv
import datetime
import sys
from pathlib import Path

import pytest
import yaml

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))

import generate_readme as gen  # noqa: E402

FIXED_DATE = datetime.date(2026, 12, 18)


def make_rows(**overrides):
    """A minimal valid row; keyword args override fields (suffix _2 for a second row)."""
    base = {
        "id": "entry-1", "name": "Entry One", "category": "Official", "subcategory": "",
        "link": "https://github.com/example/entry-one", "author": "Example",
        "author_link": "https://github.com/example", "active": "TRUE",
        "date_added": "2026-12-18", "description": "Does a thing.",
    }
    base.update(overrides)
    return [base]


def two_rows():
    r1 = make_rows()
    r2 = make_rows(id="entry-2", name="Entry Two",
                   link="https://github.com/example/entry-two",
                   description="Does another thing.")
    return r1 + r2


@pytest.fixture(scope="module")
def config():
    cats, intro, note, primitives, badges = gen.load_config()
    return cats, intro, note, primitives, badges


VOCAB = ["snapshot", "fork", "resume", "agent", "usage", "api", "webhooks"]


# ---------------------------------------------------------------- validation

def test_validate_accepts_valid_rows(config):
    cats, _, _, _, _ = config
    assert gen.validate(make_rows(), cats) == []


def test_validate_catches_unknown_category(config):
    cats, _, _, _, _ = config
    rows = make_rows(category="Not A Category")
    errors = gen.validate(rows, cats)
    assert any("unknown category" in e for e in errors)


def test_validate_catches_duplicate_id(config):
    cats, _, _, _, _ = config
    errors = gen.validate(two_rows() + make_rows(), cats)
    assert any("duplicate id 'entry-1'" in e for e in errors)


def test_validate_catches_duplicate_link(config):
    cats, _, _, _, _ = config
    rows = two_rows()
    rows[1]["link"] = rows[0]["link"]
    errors = gen.validate(rows, cats)
    assert any("duplicate link" in e for e in errors)


@pytest.mark.parametrize("field", ["id", "name", "category", "link", "description"])
def test_validate_catches_empty_required_field(config, field):
    cats, _, _, _, _ = config
    rows = make_rows()
    rows[0][field] = "  "
    errors = gen.validate(rows, cats)
    assert any(f"empty required field '{field}'" in e for e in errors)


# ------------------------------------------------------------------ rendering

def test_render_toc_counts_match_active_rows(config):
    cats, intro, note, _, badges = config
    rows = two_rows()
    rows[1]["active"] = "FALSE"  # inactive entries must not be counted
    text = gen.render(rows, cats, intro, note, today=FIXED_DATE, badges=badges)
    official = next(line for line in text.splitlines() if line.startswith("- [Official]"))
    assert official == "- [Official](#official) — 1"


def test_render_excludes_inactive_entries(config):
    cats, intro, note, _, badges = config
    rows = two_rows()
    rows[1]["active"] = "FALSE"
    text = gen.render(rows, cats, intro, note, today=FIXED_DATE, badges=badges)
    assert "Entry Two" not in text
    assert "Entry One" in text


def test_render_pulse_section(config, tmp_path, monkeypatch):
    cats, intro, note, _, badges = config
    monkeypatch.setattr(gen, "TICKER", tmp_path / "ticker.csv")
    with (tmp_path / "ticker.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["date", "repo", "stars", "forks"])
        w.writerow(["2026-12-23", "example/big", "900", "20"])
        w.writerow(["2026-12-23", "example/small", "10", "1"])
        w.writerow(["2026-12-22", "example/old", "5000", "99"])  # older snapshot: ignored
    text = gen.render(two_rows(), cats, intro, note, today=FIXED_DATE)
    assert "## Ecosystem pulse" in text
    assert "example/big" in text and "900" in text
    assert "example/old" not in text  # stale snapshot must not leak in
    assert "As of 2026-12-23" in text


def test_render_skips_pulse_without_ticker(config, tmp_path, monkeypatch):
    cats, intro, note, _, badges = config
    monkeypatch.setattr(gen, "TICKER", tmp_path / "missing.csv")
    text = gen.render(two_rows(), cats, intro, note, today=FIXED_DATE)
    assert "Ecosystem pulse" not in text


def test_render_renders_subcategories(config):
    cats, intro, note, _, badges = config
    rows = make_rows(subcategory="Runners")
    text = gen.render(rows, cats, intro, note, today=FIXED_DATE, badges=badges)
    assert "### Runners" in text


# ---------------------------------------------------------------- golden file

def test_render_golden_file(config, monkeypatch):
    """Full render of the committed registry against a committed golden file.

    The Ecosystem pulse section renders live ticker data, which the PR merge
    ref (main's nightly ticker commit merged in) can legitimately differ on —
    so the golden test pins the ticker to a committed fixture and tests the
    rest of the render deterministically. Pulse itself is covered separately
    by test_render_includes_pulse.
    Regenerate with:  make golden  (only when the intended output changed).
    """
    cats, intro, note, _, badges = config
    monkeypatch.setattr(
        gen, "load_ticker_top",
        lambda max_rows=10: ("2026-12-18", [{"repo": "example/one", "stars": 5, "forks": 1, "url": "https://github.com/example/one"}]),
    )
    rows = gen.load_rows()
    text = gen.render(rows, cats, intro, note, today=FIXED_DATE, badges=badges)
    golden = (REPO / "tests" / "golden" / "README.golden.md").read_text(encoding="utf-8")
    assert text == golden, "rendered README drifted from the golden file; run `make golden` if intentional"


def test_committed_csv_passes_validation(config):
    """The registry itself must always pass validation."""
    cats, _, _, primitives, _ = config
    assert gen.validate(gen.load_rows(), cats, primitives) == []


# ---------------------------------------------------------------- primitives

def test_validate_catches_unknown_primitive(config):
    cats, _, _, _, _ = config
    rows = make_rows(primitives="snapshot,bogus")
    errors = gen.validate(rows, cats, VOCAB)
    assert any("unknown primitive 'bogus'" in e for e in errors)


def test_validate_accepts_vocabulary_primitives(config):
    cats, _, _, _, _ = config
    rows = make_rows(primitives="snapshot, fork")
    assert gen.validate(rows, cats, VOCAB) == []


def test_validate_empty_primitives_is_fine(config):
    cats, _, _, _, _ = config
    assert gen.validate(make_rows(primitives=""), cats, VOCAB) == []


def test_render_appends_primitive_tags(config):
    cats, intro, note, _, badges = config
    rows = make_rows(primitives="snapshot,fork")
    text = gen.render(rows, cats, intro, note, today=FIXED_DATE, badges=badges)
    line = next(l for l in text.splitlines() if l.startswith("- [Entry One]"))
    assert line.endswith(" `snapshot` `fork`")


def test_render_untagged_entry_unchanged(config):
    cats, intro, note, _, badges = config
    rows = make_rows(primitives="")
    text = gen.render(rows, cats, intro, note, today=FIXED_DATE, badges=badges)
    line = next(l for l in text.splitlines() if l.startswith("- [Entry One]"))
    assert line == "- [Entry One](https://github.com/example/entry-one) — Does a thing."
