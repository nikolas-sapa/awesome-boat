# Contributing to awesome-boat

Two ways to add something.

## 1. Open an issue

Use the **Recommend a resource** issue template. Name, link, category, one-two lines on what it does. That's it.

## 2. Open a PR

1. Add one row to `resources.csv`:
   - `id`: short slug, unique (e.g. `fleet-flotilla`)
   - `name`, `category`, `subcategory` (optional), `link`
   - `author`, `author_link`, `active` (`TRUE`/`FALSE`), `date_added` (YYYY-MM-DD)
   - `description`: one or two lines, the author's own words compressed. No marketing adjectives.
2. Run `python3 generate_readme.py` (needs `pip install pyyaml`). It fails loudly on unknown categories, duplicate ids, and duplicate links.
3. Commit both the CSV and the regenerated `README.md`.

## Rules

- Boat-related only: it must run on, target, or measure boat.dev sandboxes/VMs/agents.
- No self-promotion exceptions: your project goes in its functional category like everyone else's.
- Dead links and stale repos get `active=FALSE`, not deleted.
