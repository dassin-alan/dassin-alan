# Hi, I’m Dass

[简体中文](README.zh-CN.md) · [Selected projects](PROJECTS.md)

I build 3D worlds in the browser and study how software recovers from failure. You can drive through my portfolio or start with a queue bug where two workers share a name.

## Two worlds to explore

| [Drive through the portfolio](https://dassin-alan.github.io/dass-portfolio/world.html) | [Follow a tabby across the rooftops](https://dassin-alan.github.io/wutongli/index.html#tour) |
| --- | --- |
| [![Driving through the valley](images/driving.png)](https://dassin-alan.github.io/dass-portfolio/world.html) | [![The neighborhood at cat height](images/rooftops.png)](https://dassin-alan.github.io/wutongli/index.html#tour) |
| Visit six interiors or open the [reader](https://dassin-alan.github.io/dass-portfolio/) · [29 s tour](https://github.com/dassin-alan/dass-portfolio/releases/download/v11.0.0/drive.mp4) | Ten stops lead back to the box. Press a movement key to take over. |
| [Dass Portfolio](https://github.com/dassin-alan/dass-portfolio) · [Case](https://github.com/dassin-alan/dass-portfolio/blob/v11.0.0/docs/engineering.md) · [PR](https://github.com/dassin-alan/dass-portfolio/pull/1) · [CI](https://github.com/dassin-alan/dass-portfolio/actions/runs/52057223871) · [v11.0.0](https://github.com/dassin-alan/dass-portfolio/releases/tag/v11.0.0) | [Wutongli](https://github.com/dassin-alan/wutongli) · [Case](https://github.com/dassin-alan/wutongli/blob/v0.5.0/docs/engineering.md) · [PR](https://github.com/dassin-alan/wutongli/pull/1) · [CI](https://github.com/dassin-alan/wutongli/actions/runs/52057879096) · [v0.5.0](https://github.com/dassin-alan/wutongli/releases/tag/v0.5.0) |

## Reliability and evaluation

**[Reliable Job Queue](https://github.com/dassin-alan/reliable-job-queue)** · [Case](https://github.com/dassin-alan/reliable-job-queue/blob/v0.2.0/docs/engineering.md) · [PR](https://github.com/dassin-alan/reliable-job-queue/pull/1) · [CI](https://github.com/dassin-alan/reliable-job-queue/actions/runs/52057211524) · [v0.2.0](https://github.com/dassin-alan/reliable-job-queue/releases/tag/v0.2.0)

Can a late acknowledgement finish another worker’s job? Reproduce the race in SQLite, inspect the lease check and [measure retry costs](https://github.com/dassin-alan/reliable-job-queue/blob/v0.2.0/docs/benchmark.md).

**[Agent Workflow Evals](https://github.com/dassin-alan/agent-workflow-evals)** · [Case](https://github.com/dassin-alan/agent-workflow-evals/blob/v0.2.0/docs/engineering.md) · [PR](https://github.com/dassin-alan/agent-workflow-evals/pull/1) · [CI](https://github.com/dassin-alan/agent-workflow-evals/actions/runs/52057204890) · [v0.2.0](https://github.com/dassin-alan/agent-workflow-evals/releases/tag/v0.2.0)

Of 45 fixed cases, 16 changed decisions and two only changed rule order. The downloadable offline report shows which rules fired.

## Engineering note

[A visible canvas can still be blank](notes/render-recovery.md) covers input replay and pixel sampling after WebGL context loss.

I use AI assistance in development. Reliable Job Queue builds on an engineering benchmark. See its [origins and changes](https://github.com/dassin-alan/reliable-job-queue/blob/v0.2.0/PROVENANCE.md).

[Explore all seven selected projects](PROJECTS.md), including tools for comparing frontends, reproducing research and checking modeling submissions.
