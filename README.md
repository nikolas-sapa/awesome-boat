# awesome-boat

[![CI](https://github.com/nikolas-sapa/awesome-boat/actions/workflows/ci.yml/badge.svg)](https://github.com/nikolas-sapa/awesome-boat/actions/workflows/ci.yml)
[![Link check](https://github.com/nikolas-sapa/awesome-boat/actions/workflows/link-check.yml/badge.svg)](https://github.com/nikolas-sapa/awesome-boat/actions/workflows/link-check.yml)

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![CI](https://github.com/nikolas-sapa/awesome-boat/actions/workflows/ci.yml/badge.svg)](https://github.com/nikolas-sapa/awesome-boat/actions/workflows/ci.yml)
[![Link check](https://github.com/nikolas-sapa/awesome-boat/actions/workflows/link-check.yml/badge.svg)](https://github.com/nikolas-sapa/awesome-boat/actions/workflows/link-check.yml)

The Boat ([boat.dev](https://boat.dev)) ecosystem in one place. Boat is YC-backed "cloud computers for agents": full root Linux VM sandboxes with integrated coding agents, snapshots, fork, and per-sandbox AI usage. Everything people have publicly built on, measured against, or shipped as part of the platform.

<sub>Author's note: I built limani, forkatlas, and boat-minute-gap. They are listed here exactly like everything else — by category, no placement games. Everything else is the community's work.</sub>

## Ecosystem pulse

<sub>Top 10 GitHub-hosted entries by stars, collected nightly from the GitHub API. As of 2026-12-24; 65 active GitHub-hosted entries in the list.</sub>

| Repository | Stars | Forks |
|---|---:|---:|
| [openclaw/openclaw](https://github.com/openclaw/openclaw) | 396716 | 83278 |
| [apache/airflow](https://github.com/apache/airflow) | 48063 | 18732 |
| [openbot-hub/openbot](https://github.com/openbot-hub/openbot) | 19149 | 1902 |
| [omnigent-ai/omnigent](https://github.com/omnigent-ai/omnigent) | 11924 | 2046 |
| [Anil-matcha/suparagent](https://github.com/Anil-matcha/suparagent) | 7408 | 990 |
| [davidondrej/skills](https://github.com/davidondrej/skills) | 4446 | 628 |
| [zeronsh/zeron](https://github.com/zeronsh/zeron) | 4010 | 422 |
| [onecli/onecli](https://github.com/onecli/onecli) | 3718 | 291 |
| [open-inspect/background-agents](https://github.com/open-inspect/background-agents) | 3597 | 524 |
| [alchemy-run/alchemy](https://github.com/alchemy-run/alchemy) | 2483 | 372 |

## Table of Contents

- [Official](#official) — 10
- [Fleet Managers & Desktops](#fleet-managers--desktops) — 10
- [Harness & Chat Plugins](#harness--chat-plugins) — 9
- [CI & Testing](#ci--testing) — 9
- [Persistence & Lifecycle](#persistence--lifecycle) — 6
- [SDKs & Observability](#sdks--observability) — 9
- [Platform Integrations](#platform-integrations) — 16
- [Demos & Spectacles](#demos--spectacles) — 4
- [Adjacent](#adjacent) — 3

---

## Official

_Maintained by the Boat team (ariana-dot-dev)._

- [agent-server](https://github.com/ariana-dot-dev/agent-server) — The sandbox agent, CLI and SDK releases `agent` `api`
- [battleships](https://github.com/ariana-dot-dev/battleships) — Official comparison of cloud sandbox/VM platforms for agents
- [Boat blog](https://boat.dev/blog) — Canonical writeups: CPU fleets vs rented GPUs, a game QA'd across 1000+ VMs, the OpenFactory issue-to-PR factory, the provider integration benchmark
- [Boat docs](https://docs.boat.dev) — Platform documentation: snapshots, fork, integrated agents, limits, API
- [boat-convex](https://github.com/ariana-dot-dev/boat-convex) — Boat sandboxes (full root Linux VMs) as a Convex component
- [boat-sdk (Python)](https://pypi.org/project/boat-sdk/) — Official Python SDK for the Boat Public API v1 — what Airflow builds on `api`
- [cloud-sandbox-vm-skills](https://github.com/ariana-dot-dev/cloud-sandbox-vm-skills) — Agent skills that rank Boat on skills.sh
- [eve-box](https://github.com/ariana-dot-dev/eve-box) — Adapter for the eve environment framework
- [harbor-box](https://github.com/ariana-dot-dev/harbor-box) — Adapter for the harbor environment framework
- [optibox](https://github.com/ariana-dot-dev/optibox) — Orchestration for consumer agents: instant shared response while a private sandbox starts/resumes; hands work to agents shipped in the sandbox `resume` `agent`

## Fleet Managers & Desktops

_Run and watch many agent sandboxes from one place._

- [Armada](https://www.npmjs.com/package/@the-vibe-company/armada) — Launch Claude Code / Codex / OpenCode agents into Boat / Modal / Docker sandboxes from reusable goldens `snapshot`
- [boatparty](https://github.com/amxv/boatparty) — Code locally, test remotely: builds/tests/dev servers on warm sandboxes
- [flotilla](https://github.com/joseph-lozano/flotilla) — Mac/Linux app: fleet of Claude Code threads, each in its own Boat VM; idle stop, wake on message, prompt to merged PR `resume`
- [flotilla-public](https://github.com/Rystic-Inc/flotilla-public) — Public source companion to flotilla: launch / steer / relay / watch coding agents in Boat sandboxes
- [supercomputer](https://github.com/monotykamary/supercomputer) — Job runner over a warm Boat VM pool; RunPod for GPU, Modal fallback
- [t3boat](https://github.com/trevize-dev/t3boat) — MCP server: T3 Code orchestrator boots Boat sandboxes for subagents, idle-reaper cleanup
- [t3fleet](https://github.com/flemzord/t3fleet) — Go daemon pairing T3 Code with workers on Boat or Namespace
- [t3fleet (Rust)](https://github.com/abaudhuin/t3fleet) — Minimal Rust control plane + CLI for managing Boat sandboxes with T3 Code
- [tender](https://github.com/leynier/tender) — Sleep-aware: pay only while agents work `resume`
- [zuse](https://github.com/swarajbachu/zuse) — Chat-first desktop app for coding agents; migrated its agent cloud hosting to Boat

## Harness & Chat Plugins

_Editors, terminals and chat clients that drive Boat sandboxes._

### Agent skills

- [davidondrej/skills — boat](https://github.com/davidondrej/skills) — Agent skill for managing Boat via API/CLI/SSH: provisioning, secrets, snapshots, stop/resume/fork `fork` `resume` `snapshot`

## CI & Testing

_Ephemeral runners, test fan-out, and measurement of the platform._

### Measurement studies

- [forkatlas](https://github.com/nikolas-sapa/forkatlas) — Measured study: fork a broken sandbox into identical universes, race parallel coding agents, verify in clean forks; open harness + data `fork`

## Persistence & Lifecycle

_Keeping processes alive, resizing, sleeping, waking._

- [boat-build](https://github.com/Hexay/boat-build) — Dockerfile to saved snapshot with step cache `snapshot`
- [boat-estimate](https://github.com/Hexay/boat-estimate) — Cost estimator for Claude Code sessions `usage`
- [boat-keep](https://github.com/pcstyleorg/boat-keep) — CRIU: keep running processes alive across fork, stop, reboot, resize `fork` `resume`
- [boat-nap](https://github.com/Hexay/boat-nap) — Idle auto-stop + SSH wake-on-connect `resume`
- [portside](https://github.com/Chinmay-KB/portside) — Cloud Android emulator on Boat
- [theseus](https://github.com/handlemotion/theseus) — Autoscaler: in-sandbox memory watcher, stop-resume at a different size `resume`

## SDKs & Observability

_Client libraries, protocol bridges, dashboards._

### Observability

- [boat-dashboard](https://github.com/chebykinn/boat-dashboard) — Live spend/limits dashboard, SSE streaming `usage`
- [boat-fleet](https://github.com/alecharmon/boat-fleet) — Pixel-art TUI for sandbox fleets
- [boat-menubar](https://github.com/amxv/boat-menubar) — macOS wallet/sandbox menubar

### Security

- [1claw-boat](https://github.com/1clawAI/1claw-boat) — Key-vault layer: redacts echoed secrets, hash-chained audit log, prompt-injection screening

## Platform Integrations

_Boat as a first-class provider inside other products._

- [agentenv-framework](https://github.com/scaleapi/agentenv-framework/pull/376) — Boat as a managed sandbox provider in Scale's agent-environment eval framework
- [Alchemy](https://github.com/alchemy-run/alchemy) — Infrastructure-as-code framework with Boat sandboxes as a first-class resource (npm @alchemy.run/boat)
- [Apache Airflow](https://github.com/apache/airflow/blob/main/providers/common/ai/src/airflow/providers/common/ai/sandbox/boat.py) — Official Airflow sandbox backend: agent commands run in Boat sandboxes via the official boat-sdk `api`
- [Arkenos](https://arkenos.com/) — Self-improving AI workspace: hundreds of isolated Boat sandboxes in parallel for agent swarms
- [background-agents](https://github.com/open-inspect/background-agents) — Open-source background-agents system; builds and prunes Boat base snapshots from a provider-neutral image bundle `snapshot`
- [Beachside](https://www.npmjs.com/package/@beachside/boat) — Compute platform's full-VM sandbox provider adapter for Boat
- [brain-kit](https://github.com/schlessera/brain-kit) — External compute provider: Boat sandboxes as a built-in transport (@schlessera/brain-compute-boat)
- [ComputeSDK boat adapter](https://github.com/computesdk/computesdk/tree/main/packages/boat) — Official ComputeSDK adapter: Ubuntu sandboxes with streaming, named snapshots and preview URLs `snapshot`
- [notte](https://github.com/nottelabs/notte) — Agent framework with Boat examples (examples/boat/)
- [omnigent](https://github.com/omnigent-ai/omnigent) — Boat provider support (PR #9873)
- [OneCLI](https://github.com/onecli/onecli) — Agent vault: API keys never enter the sandbox; works with sign-in-with-boat
- [OpenBot](https://github.com/openbot-hub/openbot) — Local-first desktop for teams of AI agents; hosted account servers start from named Boat snapshot templates and use Boat webhooks `snapshot` `webhooks`
- [openclaw](https://github.com/openclaw/openclaw) — Agent framework with first-party Boat support (docs/install/boat.md)
- [Sandbox Router (boat)](https://www.npmjs.com/package/@finalai/sandbox-router-boat) — Boat provider for the Sandbox Router over the public REST API `api`
- [Suparagent](https://github.com/Anil-matcha/suparagent) — Open-source AI coworkers with isolated computers and approvals; hosted preview is BYO-Boat-key `api`
- [Zeron](https://github.com/zeronsh/zeron) — Native control plane for Claude Code/Codex/Cursor/Devin; Boat is the default sandbox provider

## Demos & Spectacles

_Things built with Boat that are worth watching._

- [ooz-doom](https://github.com/jb41/ooz-doom) — Doom-style demo on sandboxes
- [sea-trial](https://github.com/Chinteyley/sea-trial) — Agent stress-tests a startup's site claims in its own sandbox
- [shakedown](https://github.com/conrs/shakedown) — AI playtesting crews for web games on Boat desktops
- [Siege of the Citadel](https://boat.dev/game) — Official: an agent playtested, QA'd and filmed a full game across 1000+ VMs

## Adjacent

_Self-hosted alternatives and cross-platform comparisons._

### Coverage

- [Boat setup review (video)](https://www.youtube.com/watch?v=9cIpRtBzrwI) — Third-party setup and honest review: a cloud computer for Claude Code and Codex
- [useago explainer](https://www.useago.com/blog/boat-dev-agent-sandbox-vm/) — Blog explainer: running background agents on boat.dev — pricing and VMs

---

**Adding something?** Open an issue or PR — one line on what it does and a link is enough. See [CONTRIBUTING.md](CONTRIBUTING.md).

<sub>Descriptions are the authors' own, compressed. Snapshot discipline: stats quoted per-entry carry their capture date. Last render: 2026-12-24.</sub>
