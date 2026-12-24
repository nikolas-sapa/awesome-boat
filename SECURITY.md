# Security Policy

## Scope

This is a catalog repository: CSV data, a README generator, and link/stats workflows.
It ships no runtime software, so there is no production attack surface to report there.

## Where real issues live

- **A vulnerable project listed here** is that project's problem — report it to the
  project's own maintainers, not to this repo. Open an issue here only if the entry
  itself misdescribes the project.
- **A dead or malicious link** (entry replaced by squatter content, repo renamed and
  taken over): open an issue immediately. Those entries get `active=FALSE` fast.

## CI safety

Workflows use the repository `GITHUB_TOKEN` with least-privilege scopes and no
secrets. The link checker only ever reads public URLs. Do not submit PRs that
add network calls to unlisted hosts in CI.
