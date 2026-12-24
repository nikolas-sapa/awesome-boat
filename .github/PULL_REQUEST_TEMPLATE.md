<!-- Title: one line — what changed, e.g. "feat: render boat-primitives per entry" -->

## What

<!-- What this PR changes. One paragraph. -->

## Why

<!-- Link the issue: "Closes #N". If there is no issue, say why in a sentence. -->

## How verified

<!-- Evidence, not intention: test output, `make check` result, a workflow run URL. -->
- [ ] `make test` passes
- [ ] `make check` (README render dry-run) passes
- [ ] CSV rows validated against config.yaml (generator fails loudly otherwise)

## Registry checklist (only if resources.csv changed)

- [ ] New `id` unique; `link` not already listed
- [ ] `category` exists in config.yaml
- [ ] Description is the project's own, compressed — with a capture date if it quotes stats
