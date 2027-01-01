# Eight projects to explore

[Back to the profile](README.md) · [简体中文](PROJECTS.zh-CN.md)

The first two run in a browser. The other six have local examples. Each entry points to a specific behavior you can check.

## Interactive worlds

### [Dass Portfolio](https://github.com/dassin-alan/dass-portfolio)

Drive through a small town or read the same project stories without WebGL. [Start driving](https://dassin-alan.github.io/dass-portfolio/world.html) · [Open the reader](https://dassin-alan.github.io/dass-portfolio/) · [Watch the drive](https://github.com/dassin-alan/dass-portfolio/releases/download/v11.0.0/drive.mp4)

[Recovering from a blank canvas](notes/render-recovery.md) follows a Chromium test through context loss, a fallback link and a second pixel sample.

### [Wutongli](https://github.com/dassin-alan/wutongli)

Explore three connected blocks at cat height. [Join the rooftop tour](https://dassin-alan.github.io/wutongli/index.html#tour) and take over with a movement key.

[Replaying the route at different frame rates](https://github.com/dassin-alan/wutongli/blob/main/docs/engineering.md) explains how a crate on the return path exposed a routing problem.

## AI developer tools

### [AgentDeck](https://github.com/dassin-alan/agentdeck)

Inspect overlapping tasks, delivery and acknowledgement. [Build the standalone viewer](https://github.com/dassin-alan/agentdeck#try-it-offline) with Node.js 24. The unofficial [Windows extensions](https://github.com/dassin-alan/agentdeck/blob/main/docs/windows.md) target one specific T3 Code 0.1.18 build.

[Timing the work and tracking receipts](notes/task-receipts.md) shows why accepting the last report leaves elapsed time unchanged.

### [AgentBench Studio](https://github.com/dassin-alan/agentbench-studio)

Compare two trusted local frontends under the same Playwright steps. [Run the Windows demo](https://github.com/dassin-alan/agentbench-studio#使用内置示例) with its intentionally broken details button.

[Checking the viewport behind a screenshot](notes/evidence.md) shows how evidence from two runs can inflate a score.

## Reliability & evaluation

### [Reliable Job Queue](https://github.com/dassin-alan/reliable-job-queue)

Claim SQLite jobs under time-limited leases and recover expired work. [Run the workers](https://github.com/dassin-alan/reliable-job-queue#try-it) · [Compare four retry workloads](https://github.com/dassin-alan/reliable-job-queue/blob/main/docs/benchmark.md)

[The late acknowledgement](notes/late-ack.md) follows one job through two claims by workers with the same name.

### [Agent Workflow Evals](https://github.com/dassin-alan/agent-workflow-evals)

Compare offline workflow policies on 45 fixed cases and 15 separate regressions. [Run the synthetic suite](https://github.com/dassin-alan/agent-workflow-evals#quick-start) and inspect the HTML report.

[Finding a nineteenth difference](https://github.com/dassin-alan/agent-workflow-evals/blob/main/docs/engineering.md) explains how a rule can become stricter while the final verdict stays the same.

## Research & modeling

### [Research Workflow](https://github.com/dassin-alan/research-workflow)

Keep a record of study inputs, decisions and reproducible runs. [Create a disposable study](https://github.com/dassin-alan/research-workflow#start-an-offline-study) with Python 3.10 or later.

[When an archive lists itself](https://github.com/dassin-alan/research-workflow/blob/main/docs/engineering.md) uses two spellings of one file path to check that the previous manifest survives a failed update.

### [Modeling Workflow Skills](https://github.com/dassin-alan/modeling-workflow-skills)

Compare claims in a paper with JSON results, CSV rows and submission files. [Check the sample project](https://github.com/dassin-alan/modeling-workflow-skills#quick-start) with Python 3.12 or later.

[Two values for one metric](https://github.com/dassin-alan/modeling-workflow-skills/blob/main/docs/engineering.md) explains why duplicate rows should stop a submission check.

---

**Another engineering note** · [Protecting saved work when an import fails](notes/preserve-work.md) in [AgentFlow Studio](https://dassin-alan.github.io/agentflow-studio/).

I use AI assistance in development. See the [queue’s origins](https://github.com/dassin-alan/reliable-job-queue/blob/main/PROVENANCE.md), [AgentDeck notices](https://github.com/dassin-alan/agentdeck/blob/main/THIRD_PARTY_NOTICES.md) and [game asset credits](https://github.com/dassin-alan/wutongli/blob/main/ASSET_LICENSES.md) for project-specific context.
