# Selected projects

[Back to the profile](README.md) · [简体中文](PROJECTS.zh-CN.md)

## Two worlds to explore

| Project | Try it | Engineering note |
| --- | --- | --- |
| [Dass Portfolio](https://github.com/dassin-alan/dass-portfolio) | [Drive through the valley](https://dassin-alan.github.io/dass-portfolio/world.html) and visit six buildings, or [read the stories](https://dassin-alan.github.io/dass-portfolio/). | [Detecting a blank canvas after WebGL recovery](notes/render-recovery.md) |
| [Wutongli](https://github.com/dassin-alan/wutongli) | [Follow a tabby across the rooftops](https://dassin-alan.github.io/wutongli/index.html#tour). Press a movement key to take over during the ten-stop tour. | [Replaying a route at different frame rates](https://github.com/dassin-alan/wutongli/blob/v0.5.0/docs/engineering.md) |

## Two experiments to reproduce

### [Reliable Job Queue](https://github.com/dassin-alan/reliable-job-queue)

A new process reuses an old worker’s name. Can a late acknowledgement finish the new worker’s job? [Reproduce the race](https://github.com/dassin-alan/reliable-job-queue/blob/v0.2.0/docs/engineering.md) in SQLite and [measure the cost of retries](https://github.com/dassin-alan/reliable-job-queue/blob/v0.2.0/docs/benchmark.md). This project builds on an [existing engineering benchmark](https://github.com/dassin-alan/reliable-job-queue/blob/v0.2.0/PROVENANCE.md).

### [Agent Workflow Evals](https://github.com/dassin-alan/agent-workflow-evals)

If two policies trigger the same rules in a different order, did their decisions change? Compare decisions and rule order separately using [45 fixed synthetic cases](https://github.com/dassin-alan/agent-workflow-evals/blob/v0.2.0/docs/engineering.md). The evaluation runs offline.

## Three local tools

- **[AgentBench Studio](https://github.com/dassin-alan/agentbench-studio)** runs the same Playwright steps against two frontends. One demo deliberately fails so you can trace a recommendation back to logs and screenshots. Adapt selectors and startup ports for your own projects.
- **[Research Workflow](https://github.com/dassin-alan/research-workflow)** records a manifest of raw inputs. Change a synthetic input and check it again. Digests detect changes to files. The conclusions still need human review.
- **[Modeling Workflow Skills](https://github.com/dassin-alan/modeling-workflow-skills)** checks that reported metrics match CSV results and attachments. [Try two conflicting rows](https://github.com/dassin-alan/modeling-workflow-skills/blob/main/docs/engineering.md). Check submission requirements with the organizer separately.

I use AI assistance in development. Check each repository’s provenance and licensing terms before reuse.
