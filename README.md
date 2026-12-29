# awesome-boat

[![CI](https://github.com/nikolas-sapa/awesome-boat/actions/workflows/ci.yml/badge.svg)](https://github.com/nikolas-sapa/awesome-boat/actions/workflows/ci.yml)
[![Link check](https://github.com/nikolas-sapa/awesome-boat/actions/workflows/link-check.yml/badge.svg)](https://github.com/nikolas-sapa/awesome-boat/actions/workflows/link-check.yml)

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

The Boat ([boat.dev](https://boat.dev)) ecosystem in one place. Boat is YC-backed cloud computers for agents: full root Linux VM sandboxes with integrated coding agents, snapshots, fork, and per-sandbox AI usage. This list covers official surfaces and public projects that run on, target, or measure those sandboxes.

<sub>Author's note: I built limani, forkatlas, and boat-minute-gap. They are listed here exactly like everything else — by category, no placement games. Everything else is the community's work.</sub>

## Use this list

Humans can browse the categories below. Agents should start with the machine-readable files, then follow [AGENTS.md](AGENTS.md) before editing.

- Agent index: [llms.txt](https://raw.githubusercontent.com/nikolas-sapa/awesome-boat/main/llms.txt)
- Full agent catalog: [llms-full.txt](https://raw.githubusercontent.com/nikolas-sapa/awesome-boat/main/llms-full.txt)
- Structured entries: [catalog.json](https://raw.githubusercontent.com/nikolas-sapa/awesome-boat/main/catalog.json)
- Official Boat docs for agents: [llms.txt](https://docs.boat.dev/llms.txt), [docs MCP](https://docs.boat.dev/mcp), [use Boat from a coding agent](https://docs.boat.dev/ai-tools)

Primitive tags, used only when the entry itself names them:

- `snapshot`: saved disk state
- `fork`: copy a sandbox from a snapshot
- `resume`: stop and start the same sandbox
- `agent`: runs or drives a coding agent
- `usage`: cost, spend, or limits
- `api`: HTTP API, SDK, or CLI
- `webhooks`: inbound event callbacks

## Table of Contents

- [Official](#official) — 13
- [Fleet Managers & Desktops](#fleet-managers--desktops) — 15
- [Harness & Chat Plugins](#harness--chat-plugins) — 12
- [CI & Testing](#ci--testing) — 9
- [Persistence & Lifecycle](#persistence--lifecycle) — 6
- [SDKs & Observability](#sdks--observability) — 10
- [Platform Integrations](#platform-integrations) — 15
- [Demos & Spectacles](#demos--spectacles) — 6
- [Adjacent](#adjacent) — 2

---

## Official

_Maintained by the Boat team (ariana-dot-dev)._

- [agent-server](https://github.com/ariana-dot-dev/agent-server) — The sandbox agent, CLI and SDK releases `agent` `api`
- [battleships](https://github.com/ariana-dot-dev/battleships) — Official comparison of cloud sandbox/VM platforms for agents
- [Boat blog](https://boat.dev/blog) — Canonical writeups: CPU fleets vs rented GPUs, a game QA'd across 1000+ VMs, the OpenFactory issue-to-PR factory, the provider integration benchmark
- [Boat docs](https://docs.boat.dev) — Platform documentation: snapshots, fork, resume, integrated agents, limits, API `snapshot` `fork` `resume` `agent` `api`
- [boat-convex](https://github.com/ariana-dot-dev/boat-convex) — Boat sandboxes (full root Linux VMs) as a Convex component
- [boat-sdk (Python)](https://pypi.org/project/boat-sdk/) — Official Python SDK for the Boat Public API v1 — what Airflow builds on `api`
- [boat-sdk (TypeScript)](https://docs.boat.dev/sdks/overview) — Official TypeScript SDK for the Boat Public API v1 (@boatdev/sdk) `api`
- [cloud-sandbox-vm-skills](https://github.com/ariana-dot-dev/cloud-sandbox-vm-skills) — Agent skills that rank Boat on skills.sh
- [eve-box](https://github.com/ariana-dot-dev/eve-box) — Adapter for the eve environment framework
- [harbor-box](https://github.com/ariana-dot-dev/harbor-box) — Adapter for the harbor environment framework
- [optibox](https://github.com/ariana-dot-dev/optibox) — Orchestration for consumer agents: instant shared response while a private sandbox starts/resumes; hands work to agents shipped in the sandbox `resume` `agent`

### Agent surfaces

- [Boat docs llms.txt](https://docs.boat.dev/llms.txt) — Machine-readable index of the Boat docs, one line per page
- [Use Boat from a coding agent](https://docs.boat.dev/ai-tools) — How a coding agent drives Boat: CLI login, docs MCP, llms.txt, skills, and an AGENTS.md snippet `agent`

## Fleet Managers & Desktops

_Run and watch many agent sandboxes from one place._

- [Armada](https://www.npmjs.com/package/@the-vibe-company/armada) — Launch Claude Code / Codex / OpenCode agents into Boat / Modal / Docker sandboxes from reusable goldens `snapshot`
- [boat-pool](https://github.com/Thimorrow/boat-pool) — Run coding agents in parallel, each on its own Boat sandbox, and bring their changes back as Git patches. For T3 Code.
- [boatparty](https://github.com/amxv/boatparty) — Code locally, test remotely: builds/tests/dev servers on warm sandboxes
- [flotilla](https://github.com/joseph-lozano/flotilla) — Mac/Linux app: fleet of Claude Code threads, each in its own Boat VM; idle stop, wake on message, prompt to merged PR `resume`
- [flotilla-public](https://github.com/Rystic-Inc/flotilla-public) — Public source companion to flotilla: launch / steer / relay / watch coding agents in Boat sandboxes
- [kifune](https://github.com/Kiriketsuki/kifune) — Offload heavy work from T3 Code to boat.dev sandboxes. Rust CLI with a thin MCP layer.
- [limani](https://github.com/nikolas-sapa/limani) — Unofficial fleet control plane: admission control, kill-switch containment, recovery
- [OpenFactory](https://github.com/kunalm2345/openfactory) — Issue-to-PR software factory featured on the Boat blog: triage, then build and review each change in separate sandbox forks. README still uses the legacy Box and ascii.dev names `fork` `snapshot` `resume`
- [supercomputer](https://github.com/monotykamary/supercomputer) — Job runner over a warm Boat VM pool; RunPod for GPU, Modal fallback
- [t3-boat](https://github.com/rafaelkupper/t3-boat) — MCP bridge that runs native T3 Code delegates on disposable Boat VMs, one coding agent per VM, with follow-ups from T3. Optional web patch for pairing and cleanup. `agent`
- [t3boat](https://github.com/trevize-dev/t3boat) — MCP server: T3 Code orchestrator boots Boat sandboxes for subagents, idle-reaper cleanup
- [t3fleet](https://github.com/flemzord/t3fleet) — Go daemon pairing T3 Code with workers on Boat or Namespace
- [t3fleet (Rust)](https://github.com/abaudhuin/t3fleet) — Minimal Rust control plane + CLI for managing Boat sandboxes with T3 Code
- [tender](https://github.com/leynier/tender) — Sleep-aware: pay only while agents work `resume`
- [zuse](https://github.com/swarajbachu/zuse) — Chat-first desktop app for coding agents; migrated its agent cloud hosting to Boat

## Harness & Chat Plugins

_Editors, terminals and chat clients that drive Boat sandboxes._

- [bb-boat](https://github.com/ai-ecoverse/bb-boat) — bb threads, each on a fresh Boat VM
- [bb-plugin-boat](https://github.com/thelaggingway/bb-plugin-boat) — bb machine-provider: forks a base box per thread as a disposable runner `fork`
- [bb-plugin-boat (scheinriese)](https://github.com/scheinriese/bb-plugin-boat) — Send coding tasks from any chat to Claude Code or Codex in boat.dev cloud sandboxes, then review the pull requests they open.
- [boat-acp](https://github.com/srt54558/boat-acp) — ACP/MCP bridges to sandboxes and their built-in agents
- [boat-acp (JetBrains Air)](https://github.com/ignatov/boat-acp) — ACP bridge for Boat.dev cloud sandboxes: stream remote coding agents in JetBrains Air and other ACP clients
- [boat-openchamber](https://github.com/fahimalizain/boat-openchamber) — Manage boat.dev cloud sandboxes from OpenChamber's Work Status panel.
- [herdr-boat-machines](https://github.com/d4rm5/herdr-boat-machines) — herdr terminal-pane plugin (machines)
- [herdr-boat-sandbox](https://github.com/dmnkgrc/herdr-boat-sandbox) — herdr terminal-pane plugin
- [kimi-box-plugin](https://github.com/ariana-dot-dev/kimi-box-plugin) — Official Kimi Code plugin: 18 skills + slash commands
- [orca-boat-sandbox](https://github.com/codeious/orca-boat-sandbox) — Orca plugin: workspace-per-sandbox, shared team tool snapshots `snapshot`
- [t3-sandboxes](https://github.com/digitalxero/t3-sandboxes) — T3 Code plugin: Docker + Boat providers, snapshots + credential environments `snapshot`

### Agent skills

- [davidondrej/skills — boat](https://github.com/davidondrej/skills) — Agent skill for managing Boat via API/CLI/SSH: provisioning, secrets, snapshots, stop/resume/fork `fork` `resume` `snapshot`

## CI & Testing

_Ephemeral runners, test fan-out, and measurement of the platform._

- [boat-nix-builder](https://github.com/AlecDusheck/boat-nix-builder) — On-demand Nix remote builder on a Boat sandbox
- [boat-skill](https://github.com/barisgit/boat-skill) — Agent skill: builds/tests on VMs forked from a warm snapshot `fork` `snapshot`
- [boatkite](https://github.com/gabrielvfonseca/boatkite) — Buildkite watcher: fresh Boat VM per job
- [dinghy](https://github.com/magndotcc/dinghy) — Ephemeral GitHub Actions runners on Boat VMs
- [Diorama](https://github.com/SunkenInTime/diorama) — Minecraft-mod project runs its whole game-test suite on Boat VMs (CPU rendering); warm snapshot per node and parallel VMs `snapshot`
- [e2e-boat](https://github.com/forever8896/e2e-boat) — Run e2e web tests in Chrome on a Boat sandbox, including against localhost. A browser provider for e2e.
- [test-broker](https://github.com/airstack/test-broker) — Coordinates test runs across Boat/VPS/local

### Measurement studies

- [boat-minute-gap](https://github.com/nikolas-sapa/boat-minute-gap) — Black-box measurement: Boat sandbox forks are seconds-stale disk snapshots; the minute-scale effect is fork availability, not data staleness `fork` `snapshot`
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

- [boat-cli-rs](https://github.com/caelurium/boat-cli-rs) — Independent Rust CLI `api`
- [boat-client-rs](https://github.com/nessalabs/boat-client-rs) — Async Rust client `api`
- [boat-remote-mcp](https://github.com/amxv/boat-remote-mcp) — Self-hosted MCP server for inspecting, stopping and resuming Boat cloud machines `resume`
- [boat-sdk](https://github.com/voxgig-sdk/boat-sdk) — Unofficial SDKs in 6 languages + CLI + MCP server `api`
- [boat-sdk-rs](https://github.com/caelurium/boat-sdk-rs) — Rust SDK `api`
- [executor-app-boat](https://github.com/balasivagn/executor-app-boat) — Executor app for Boat cloud sandboxes: curated tools, full OpenAPI v1 router, and live React dashboard `api`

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
- [OneCLI](https://github.com/onecli/onecli) — Agent vault: API keys never enter the sandbox. Boat is one named sandbox among E2B, Daytona, Modal, and Vercel
- [OpenBot](https://github.com/openbot-hub/openbot) — Local-first desktop for teams of AI agents; hosted account servers start from named Boat snapshot templates and use Boat webhooks `snapshot` `webhooks`
- [openclaw](https://github.com/openclaw/openclaw) — Agent framework with first-party Boat support (docs/install/boat.md)
- [sbx](https://github.com/sbxhq/sbx) — Open-source orchestrator: each branch or coding agent gets a sandbox from a repo recipe. Boat is a named compute provider `agent`
- [Suparagent](https://github.com/Anil-matcha/suparagent) — Open-source AI coworkers with isolated computers and approvals; hosted preview is BYO-Boat-key `api`
- [Zeron](https://github.com/zeronsh/zeron) — Native control plane for Claude Code/Codex/Cursor/Devin; Boat is the default sandbox provider

## Demos & Spectacles

_Things built with Boat that are worth watching._

- [Duck.Sale](https://github.com/jacobwell/Duck.Sale) — Boatduck: parallel marketplace search with Boat.dev, Context.dev, and private search.
- [ooz-doom](https://github.com/jb41/ooz-doom) — Doom-style demo on sandboxes
- [sea-trial](https://github.com/Chinteyley/sea-trial) — Agent stress-tests a startup's site claims in its own sandbox
- [shakedown](https://github.com/conrs/shakedown) — AI playtesting crews for web games on Boat desktops
- [shirudo-codex-poc](https://github.com/zozo123/shirudo-codex-poc) — eBPF instrumentation for AI coding agents and a Codex npm supply-chain gym on Boat sandboxes `agent`
- [Siege of the Citadel](https://boat.dev/game) — Official: an agent playtested, QA'd and filmed a full game across 1000+ VMs

## Adjacent

_Third-party reviews and explainers of Boat._

### Coverage

- [Boat setup review (video)](https://www.youtube.com/watch?v=9cIpRtBzrwI) — Third-party setup and honest review: a cloud computer for Claude Code and Codex
- [useago explainer](https://www.useago.com/blog/boat-dev-agent-sandbox-vm/) — Blog explainer: running background agents on boat.dev — pricing and VMs

---

**Adding something?** Open a [resource issue](https://github.com/nikolas-sapa/awesome-boat/issues/new?template=recommend-resource.yml) or a PR. One line on what it does and a link is enough. See [CONTRIBUTING.md](CONTRIBUTING.md).

<sub>Descriptions are the authors' own, compressed. Snapshot discipline: stats quoted per-entry carry their capture date. 88 active entries. Last render: 2026-12-29.</sub>
