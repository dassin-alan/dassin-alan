# Project index

[Back to the profile](README.md) · [简体中文](PROJECTS.zh-CN.md)

These are local demos, tools and prototypes at different stages. Check the origin and license in each repository before reuse. Reliable Job Queue, TxnForge, RunForge and Concurrent JSON Store build on engineering benchmarks.

## Local walkthroughs

Download each repository first. Use a WebGL 2 browser for the first two projects and Git with Node.js 24 or later for the third.

| Project | What to try |
| --- | --- |
| [Dass Portfolio](https://github.com/dassin-alan/dass-portfolio) | Open `site/world.html` offline and drive between six buildings. Switch to `site/index.html` to read seven project stories. |
| [Wutongli](https://github.com/dassin-alan/wutongli) | Open `index.html` and guide an orange tabby from the red stool to the awning. Follow the rooftops to the square. |
| [Local Agent Orchestrator](https://github.com/dassin-alan/local-agent-orchestrator) | Run `npm ci` and `npm test` to follow a simulated agent through an isolated Git worktree, automated checks and read-only review. |

## Engineering

- **[TxnForge](https://github.com/dassin-alan/txnforge)** · Start two transactions from one snapshot and compare which writes commit at each isolation level.
- **[RunForge](https://github.com/dassin-alan/runforge)** · Advance a virtual clock after a task fails to see how retries interact with resource locks.
- **[Concurrent JSON Store](https://github.com/dassin-alan/concurrent-json-store)** · Run a shared counter to see how a single store instance coordinates thread updates and replaces its JSON file atomically.
- **[Reliable Job Queue](https://github.com/dassin-alan/reliable-job-queue)** · Stop a worker and advance the clock to see a SQLite queue reclaim a job when its lease expires.

## AI Agents & Evaluation

- **[AgentFlow Studio](https://github.com/dassin-alan/agentflow-studio)** · Plan work manually, attach results and validate older runs in the browser. The workspace makes no model calls.
- **[AgentBench Studio](https://github.com/dassin-alan/agentbench-studio)** · Compare the frontends that different agents build for the same brief.
- **[Agent Workflow Evals](https://github.com/dassin-alan/agent-workflow-evals)** · Compare two policies offline on synthetic cases involving permissions, interrupted work and missing evidence.

## Research & Modeling

- **[Research Workflow](https://github.com/dassin-alan/research-workflow)** · Track research evidence from the first experimental protocol through archival.
- **[Physics Signal Modeling](https://github.com/dassin-alan/research-workflow/tree/main/skills/physics-signal-modeling)** · Check NumPy arrays for saturation, sudden jumps and data leakage.
- **[Modeling Workflow Skills](https://github.com/dassin-alan/modeling-workflow-skills)** · Check reported metrics against JSON and CSV results, then inspect submission files and ZIP entries offline.

## Creative Production

- **[2D Rig Production](https://github.com/dassin-alan/2d-rig-production)** · Check layered PNG files and turn the sample robot into a portable HTML animation.
- **[Short Drama Workflow](https://github.com/dassin-alan/short-drama-workflow)** · Try my offline preflight tool on a 30-second paper example. Five upstream skills are available separately from [Drama Skills](https://github.com/zenstory-ai/drama-skills/tree/v0.14.0).

## More Projects

- **[Project Workflow Skills](https://github.com/dassin-alan/project-workflow-skills)** · Prepare a handoff and compare a restored Git snapshot with an approved file manifest.
- **[AAB Agent Skill Pack](https://github.com/dassin-alan/aab-agent-skill-pack)** · The index, read-only installation preview and tests cover three platform variants. Redistribution rights for the upstream skill texts remain unconfirmed.
- **[ChronosLab](https://github.com/dassin-alan/chronoslab)** · Explore what happens when researchers compete for equipment reservations.
- **[SignalGrid](https://github.com/dassin-alan/signalgrid)** · Simulate emergency dispatch across a city.
- **[GreyZoneFPS](https://github.com/dassin-alan/GreyZoneFPS)** · Try a first-person shooter prototype in Unity or a browser.

## Other prototypes and starter projects

- [ChronicleOps](https://github.com/dassin-alan/chronicleops) · Rebuild an offline project schedule from its event history.
- [Feishu Discussion Bot](https://github.com/dassin-alan/feishu-discussion-bot) · A chat prototype for group discussions. Running it requires external services.
- [Coffee Shop](https://github.com/dassin-alan/coffee-shop) · A Google AI Studio starter kept for experimentation.
