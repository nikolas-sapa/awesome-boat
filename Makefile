.PHONY: render check test golden check-links ticker social

render:            ## regenerate README.md from resources.csv
	python3 generate_readme.py

check:             ## CI-style dry-run: validate + verify README.md is current
	python3 generate_readme.py --check

test:              ## run the pytest suite
	python -m pytest tests/ -q

golden:            ## regenerate tests/golden/README.golden.md (only when the intended output changed)
	python3 -c "import sys, datetime; sys.path.insert(0, '.'); import generate_readme as g; \
cats, intro, note, _, badges = g.load_config(); \
g.load_ticker_top = lambda max_rows=10: ('2026-12-18', [{'repo': 'example/one', 'stars': 5, 'forks': 1, 'url': 'https://github.com/example/one'}]); \
open('tests/golden/README.golden.md', 'w').write( \
g.render(g.load_rows(), cats, intro, note, today=datetime.date(2026, 12, 18), badges=badges))"

check-links:       ## check every link in resources.csv -> data/link-check-latest.json
	python3 scripts/check_links.py

ticker:            ## collect tonight's stars/forks snapshot -> data/ticker.csv
	python3 scripts/update_ticker.py

social:            ## regenerate assets/social-preview.png (1280x640)
	python3 scripts/social-preview.py
