# Hi, I’m Dass

[简体中文](README.zh-CN.md) · [Project index](PROJECTS.md)

I build 3D worlds in the browser and study how software recovers from failure. You can drive through my portfolio or start with a queue bug where two workers share a name.

## Two worlds to explore

| [Drive through the portfolio](https://dassin-alan.github.io/dass-portfolio/world.html) | [Follow a tabby across the rooftops](https://dassin-alan.github.io/wutongli/index.html#tour) |
| --- | --- |
| [![Driving through the valley](images/driving.png)](https://dassin-alan.github.io/dass-portfolio/world.html) | [![The neighborhood at cat height](images/rooftops.png)](https://dassin-alan.github.io/wutongli/index.html#tour) |
| Visit six interiors or open the [reader](https://dassin-alan.github.io/dass-portfolio/) · [29 s tour](https://github.com/dassin-alan/dass-portfolio/releases/download/v11.0.0/drive.mp4) | Ten stops lead back to the box. Press a movement key to take over. |
| [Dass Portfolio](https://github.com/dassin-alan/dass-portfolio) · [Case](https://github.com/dassin-alan/dass-portfolio/blob/v11.0.0/docs/engineering.md) · [PR](https://github.com/dassin-alan/dass-portfolio/pull/1) · [CI](https://github.com/dassin-alan/dass-portfolio/actions/runs/52057223871) · [v11.0.0](https://github.com/dassin-alan/dass-portfolio/releases/tag/v11.0.0) | [Wutongli](https://github.com/dassin-alan/wutongli) · [Case](https://github.com/dassin-alan/wutongli/blob/v0.5.0/docs/engineering.md) · [PR](https://github.com/dassin-alan/wutongli/pull/1) · [CI](https://github.com/dassin-alan/wutongli/actions/runs/52057879096) · [v0.5.0](https://github.com/dassin-alan/wutongli/releases/tag/v0.5.0) |

## Reliability and transaction isolation

**[Reliable Job Queue](https://github.com/dassin-alan/reliable-job-queue)** · [Case](https://github.com/dassin-alan/reliable-job-queue/blob/v0.2.0/docs/engineering.md) · [PR](https://github.com/dassin-alan/reliable-job-queue/pull/1) · [CI](https://github.com/dassin-alan/reliable-job-queue/actions/runs/52057211524) · [v0.2.0](https://github.com/dassin-alan/reliable-job-queue/releases/tag/v0.2.0)

Can a late acknowledgement finish another worker’s job? Reproduce the race in SQLite, inspect the lease check and [measure retry costs](https://github.com/dassin-alan/reliable-job-queue/blob/v0.2.0/docs/benchmark.md).

**[TxnForge](https://github.com/dassin-alan/txnforge)** · [Case](https://github.com/dassin-alan/txnforge/blob/v1.1.0/docs/engineering.md) · [PR](https://github.com/dassin-alan/txnforge/pull/1) · [CI](https://github.com/dassin-alan/txnforge/actions/runs/52057218314) · [v1.1.0](https://github.com/dassin-alan/txnforge/releases/tag/v1.1.0)

Two people each think the other will stay on call. Replay the same writes under snapshot and serializable isolation, then reverse the commit order.

## Agent workflows and evaluation

**[Agent Workflow Evals](https://github.com/dassin-alan/agent-workflow-evals)** · [Case](https://github.com/dassin-alan/agent-workflow-evals/blob/v0.2.0/docs/engineering.md) · [PR](https://github.com/dassin-alan/agent-workflow-evals/pull/1) · [CI](https://github.com/dassin-alan/agent-workflow-evals/actions/runs/52057204890) · [v0.2.0](https://github.com/dassin-alan/agent-workflow-evals/releases/tag/v0.2.0)

Of 45 fixed cases, 16 changed decisions and two only changed rule order. The downloadable offline report shows which rules fired.

**[AgentFlow Studio](https://github.com/dassin-alan/agentflow-studio)** · [Case](https://github.com/dassin-alan/agentflow-studio/blob/v0.3.0/docs/engineering.md) · [PR](https://github.com/dassin-alan/agentflow-studio/pull/1) · [CI](https://github.com/dassin-alan/agentflow-studio/actions/runs/52057922102) · [v0.3.0](https://github.com/dassin-alan/agentflow-studio/releases/tag/v0.3.0)

[Open the workspace](https://dassin-alan.github.io/agentflow-studio/), record results by hand and try importing an older run. The app makes no model calls.

## Engineering notes

- [A visible canvas can still be blank](notes/render-recovery.md)
- [When rejecting an import still risks losing work](notes/preserve-work.md)

I use AI assistance in development. The queue and TxnForge build on engineering benchmarks. Each featured repository documents its origins, changes and limits. The [project index](PROJECTS.md) also covers research, creative tools and prototypes.
