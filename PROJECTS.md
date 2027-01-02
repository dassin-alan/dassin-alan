# Seventeen projects to explore

[Back to the profile](README.md) · [简体中文](PROJECTS.zh-CN.md)

The catalog covers the public projects linked from this profile. Use the linked repository for requirements and evidence.

## Interactive projects

### [Dass Portfolio](https://github.com/dassin-alan/dass-portfolio)

Drive through a small town or read the same project stories without WebGL. [Start driving](https://dassin-alan.github.io/dass-portfolio/world.html) · [Open the reader](https://dassin-alan.github.io/dass-portfolio/) · [Watch the drive](https://github.com/dassin-alan/dass-portfolio/releases/download/v11.0.0/drive.mp4)

[Recovering from a blank canvas](notes/render-recovery.md) follows a Chromium test through context loss, a fallback link and a second pixel sample.

### [AgentFlow Studio](https://github.com/dassin-alan/agentflow-studio)

[Open the workspace](https://dassin-alan.github.io/agentflow-studio/) and inspect workflow runs in your browser.

[Protecting saved work when an import fails](notes/preserve-work.md) compares startup recovery with manual import. See when autosave must pause.

## Developer tools and scheduling

### [AgentDeck](https://github.com/dassin-alan/agentdeck)

Inspect overlapping tasks, delivery and acknowledgement. [Build the standalone viewer](https://github.com/dassin-alan/agentdeck#try-it-offline) with Node.js 24. The unofficial [Windows extensions](https://github.com/dassin-alan/agentdeck/blob/main/docs/windows.md) target one specific T3 Code 0.1.18 build.

[Timing the work and tracking receipts](notes/task-receipts.md) shows why accepting the last report leaves elapsed time unchanged.

### [ChronosLab](https://github.com/dassin-alan/chronoslab)

Run `npm start` with Node.js 20 or later. Compare exact search and fast scheduling, then take one instrument offline and trace the downstream impact.

Run `npm test` to check the scheduling rules.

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

## Reproducible checks

### [WorldCheck](https://github.com/dassin-alan/worldcheck)

[Can everyone walk under the new canopy?](notes/clearance.md)

### [Skill Lab](https://github.com/dassin-alan/skill-lab)

[A present skill can still fail to run](notes/skill-portability.md)

### [Creative Pipeline](https://github.com/dassin-alan/short-drama-workflow)

[The first twelve frames are fine](notes/last-frame.md)

## Systems, execution and motion

### [TxnForge](https://github.com/dassin-alan/txnforge)

Find a serial witness for a concurrent history and inspect the durable log prefix.

### [Local Agent Orchestrator](https://github.com/dassin-alan/local-agent-orchestrator)

Run bounded analysis jobs in a local work directory.

### [RunForge](https://github.com/dassin-alan/runforge)

Distinguish a retryable failure from an attempt with an unknown outcome.

### [Project Workflow Skills](https://github.com/dassin-alan/project-workflow-skills)

Check that build and recovery records refer to the same artifact.

### [Concurrent JSON Store](https://github.com/dassin-alan/concurrent-json-store)

Recreate a lost update and compare two increments through a shared lock.

### [2D Rig Production](https://github.com/dassin-alan/2d-rig-production)

Scrub a courier’s eight motion clips and check planted feet and joint limits.

## More engineering notes

- [Where did twenty attempts go?](notes/paper-trace.md)
- [The right reading, the wrong specimen](notes/identity.md)
- [A desktop claim with mobile evidence](notes/evidence.md)
- [A perfect rate on one tenth of the task](notes/coverage.md)

---

I use AI assistance in development. See the [queue’s origins](https://github.com/dassin-alan/reliable-job-queue/blob/main/PROVENANCE.md), [AgentDeck notices](https://github.com/dassin-alan/agentdeck/blob/main/THIRD_PARTY_NOTICES.md) and [portfolio asset notices](https://github.com/dassin-alan/dass-portfolio/blob/main/THIRD_PARTY_NOTICES.md).
