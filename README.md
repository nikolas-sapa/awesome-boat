# awesome-boat

The Boat (boat.dev) ecosystem in one place. Boat is YC-backed "cloud computers for agents": full root Linux VM sandboxes with integrated coding agents, snapshots, fork, and per-sandbox AI usage.

**Scope:** everything people have publicly built on, measured against, or shipped as part of the Boat platform. Official projects first, community projects by category. Stars and dates are as of the 2026-12-17/18 snapshot — check live values before quoting.

> **Author's note:** I built limani, forkatlas, and boat-minute-gap. They are listed here exactly like everything else — by category, no placement games. Everything below is the community's work.

---

## Official

| Project | What it does |
|---|---|
| [optibox](https://github.com/ariana-dot-dev/optibox) | Orchestration for consumer agents: instant shared response while a private sandbox starts/resumes; hands work to agents shipped in the sandbox |
| [agent-server](https://github.com/ariana-dot-dev/agent-server) | The sandbox agent, CLI and SDK releases |
| [boat-convex](https://github.com/ariana-dot-dev/boat-convex) | Boat sandboxes (full root Linux VMs) as a Convex component |
| [battleships](https://github.com/ariana-dot-dev/battleships) | Official comparison of cloud sandbox/VM platforms for agents |
| [eve-box](https://github.com/ariana-dot-dev/eve-box) / [harbor-box](https://github.com/ariana-dot-dev/harbor-box) | Adapters for eve / harbor environment frameworks |
| [cloud-sandbox-vm-skills](https://github.com/ariana-dot-dev/cloud-sandbox-vm-skills) | Agent skills that rank Boat on skills.sh |

**Canonical reading:** [CPU fleets vs rented GPUs](https://boat.dev/blog/cpu-vs-gpu-rendering) · [making a game with 1000+ VMs](https://boat.dev/blog/making-a-game-with-boat) + [boat.dev/game](https://boat.dev/game) · [OpenFactory, the issue-to-PR factory](https://boat.dev/blog/software-factory) · [provider integration benchmark](https://boat.dev/blog/integration-benchmark) · [docs](https://docs.boat.dev)

## Fleet managers & desktop apps

| Project | Stars* | What it does |
|---|---|---|
| [flotilla](https://github.com/joseph-lozano/flotilla) | 23 | Mac/Linux app: fleet of Claude Code threads, each in its own Boat VM; idle stop, wake on message, prompt→merged-PR |
| [supercomputer](https://github.com/monotykamary/supercomputer) | 5 | Job runner over a warm Boat VM pool; RunPod for GPU, Modal fallback |
| [t3fleet](https://github.com/flemzord/t3fleet) | 2 | Go daemon pairing T3 Code with workers on Boat or Namespace |
| [t3boat](https://github.com/trevize-dev/t3boat) | 6 | MCP server: T3 Code orchestrator boots Boat sandboxes for subagents, idle-reaper cleanup |
| [tender](https://github.com/leynier/tender) | 1 | Sleep-aware: pay only while agents work |
| [boatparty](https://github.com/amxv/boatparty) | — | Code locally, test remotely: builds/tests/dev servers on warm sandboxes |
| [zuse](https://github.com/swarajbachu/zuse) | — | Chat-first desktop app for coding agents; migrated its agent cloud hosting to Boat |

## Harness & chat plugins

| Project | Stars* | What it does |
|---|---|---|
| [bb-plugin-boat](https://github.com/thelaggingway/bb-plugin-boat) | 7 | bb machine-provider: forks a base box per thread as a disposable runner |
| [t3-sandboxes](https://github.com/digitalxero/t3-sandboxes) | 4 | T3 Code plugin: Docker + Boat providers, snapshots + credential environments |
| [bb-boat](https://github.com/ai-ecoverse/bb-boat) | 1 | bb threads, each on a fresh Boat VM |
| [orca-boat-sandbox](https://github.com/codeious/orca-boat-sandbox) | 1 | Orca plugin: workspace-per-sandbox, shared team tool snapshots |
| [herdr-boat-sandbox](https://github.com/dmnkgrc/herdr-boat-sandbox) / [herdr-boat-machines](https://github.com/d4rm5/herdr-boat-machines) | 0 | herdr terminal-pane plugins |
| [boat-acp](https://github.com/srt54558/boat-acp) | 0 | ACP/MCP bridges to sandboxes and their built-in agents |
| [kimi-box-plugin](https://github.com/ariana-dot-dev/kimi-box-plugin) | 0 | Official Kimi Code plugin: 18 skills + slash commands |

## CI, testing & benchmarks

| Project | What it does |
|---|---|
| [boatkite](https://github.com/gabrielvfonseca/boatkite) | Buildkite watcher → fresh Boat VM per job |
| [dinghy](https://github.com/magndotcc/dinghy) | Ephemeral GitHub Actions runners on Boat VMs |
| [boat-skill](https://github.com/barisgit/boat-skill) | Agent skill: builds/tests on VMs forked from a warm snapshot |
| [test-broker](https://github.com/airstack/test-broker) | Coordinates test runs across Boat/VPS/local |
| [hpc-sandbox-benchmarks](https://github.com/starslingdev/hpc-sandbox-benchmarks) | Cross-provider sandbox benchmark suite with a public leaderboard |
| [ci-router.com](https://ci-router.com/providers) | Third-party CI/sandbox provider rankings |
| [forkatlas](https://github.com/nikolas-sapa/forkatlas) | Measured study: fork a broken sandbox into identical universes, race parallel coding agents, verify in clean forks. Open harness + data |
| [boat-minute-gap](https://github.com/nikolas-sapa) | Sandbox start-latency decomposition, measured with raw receipts |

## Persistence, lifecycle & devices

| Project | Stars* | What it does |
|---|---|---|
| [boat-keep](https://github.com/pcstyleorg/boat-keep) | 11 | CRIU: keep running processes alive across fork, stop, reboot, resize |
| [theseus](https://github.com/handlemotion/theseus) | 0 | Autoscaler: in-sandbox memory watcher, stop→resume at a different size |
| [boat-nap](https://github.com/Hexay/boat-nap) | — | Idle auto-stop + SSH wake-on-connect |
| [boat-build](https://github.com/Hexay/boat-build) | — | Dockerfile → saved snapshot with step cache |
| [boat-estimate](https://github.com/Hexay/boat-estimate) | — | Cost estimator for Claude Code sessions |
| [portside](https://github.com/Chinmay-KB/portside) | — | Cloud Android emulator on Boat |

## SDKs, MCP & observability

| Project | What it does |
|---|---|
| [boat-sdk](https://github.com/voxgig-sdk/boat-sdk) | Unofficial SDKs in 6 languages + CLI + MCP server |
| [boat-client-rs](https://github.com/nessalabs/boat-client-rs) | Async Rust client |
| [boat-sdk-rs](https://github.com/caelurium/boat-sdk-rs) / [boat-cli-rs](https://github.com/caelurium/boat-cli-rs) | Second Rust SDK + independent CLI |
| [boat-mcp](https://github.com/amitray007/boat-mcp) | MCP server wrapping the Boat API |
| [1claw-boat](https://github.com/1clawAI/1claw-boat) | Key-vault layer: redacts echoed secrets, hash-chained audit log, prompt-injection screening |
| [boat-dashboard](https://github.com/chebykinn/boat-dashboard) | Live spend/limits dashboard, SSE streaming |
| [boat-fleet](https://github.com/alecharmon/boat-fleet) | Pixel-art TUI for sandbox fleets |
| [boat-menubar](https://github.com/amxv/boat-menubar) | macOS wallet/sandbox menubar |

## Platform integrations

- [openclaw](https://github.com/openclaw/openclaw) — first-party Boat support (`docs/install/boat.md`)
- [notte](https://github.com/nottelabs/notte) — Boat examples (`examples/boat/`)
- [scaleapi/agentenv-framework PR #376](https://github.com/scaleapi/agentenv-framework/pull/376) — Boat as a managed sandbox provider
- [omnigent PR #9873](https://github.com/omnigent-ai/omnigent) — Boat provider support
- Community products with BYO-Boat: Capy alternative (@shujanshaikh), rakazobot (@elie2222)

## Demos & spectacles

- **[Siege of the Citadel](https://boat.dev/game)** — official: agent playtested, QA'd and filmed a full game across 1000+ VMs ([writeup](https://boat.dev/blog/making-a-game-with-boat))
- 32-VM Blender mascot render, 900 frames, zero local compute (@garrrikkotua)
- 38 VMs × 152 CPU workers → 38,912 parametric trophy designs, 1.5M simulations (@TravLauren, BoatHackathon)
- [shakedown](https://github.com/conrs/shakedown) — AI playtesting crews for web games on Boat desktops
- [sea-trial](https://github.com/Chinteyley/sea-trial) — agent stress-tests a startup's site claims in its own sandbox
- [ooz-doom](https://github.com/jb41/ooz-doom) — doom-style demo on sandboxes

## Not-on-Boat but adjacent

- [raft](https://github.com/Microck/raft) (32★) — self-hosted open-source Boat alternative (Incus), snapshots+forks parity
- [battleships](https://github.com/ariana-dot-dev/battleships) — the official cross-platform comparison

---

*Stars/dates: 2026-12-17/18 snapshot. Descriptions are the authors' own, compressed. Missing something? PRs welcome — one line about what it does and a link is enough.*
