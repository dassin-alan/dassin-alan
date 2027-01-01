# Hi, I’m Dass

[简体中文](README.zh-CN.md) · [All eight projects](PROJECTS.md) · [Portfolio reader](https://dassin-alan.github.io/dass-portfolio/)

I build AI developer tools and interactive 3D worlds. I like chasing bugs that leave everything *looking* fine. A canvas can go blank while the page still works. A worker can finish a task while its result is still waiting for someone to accept it.

## Featured worlds

| [Drive through Dass Portfolio](https://dassin-alan.github.io/dass-portfolio/world.html) | [Follow the cat in Wutongli](https://dassin-alan.github.io/wutongli/index.html#tour) |
| --- | --- |
| [![Driving along a valley road toward the studio](images/driving.png)](https://dassin-alan.github.io/dass-portfolio/world.html) | [![A street in Wutongli from the orange tabby’s point of view](images/rooftops.png)](https://dassin-alan.github.io/wutongli/index.html#tour) |
| Park and walk into six buildings. [Source](https://github.com/dassin-alan/dass-portfolio) | Press a movement key to take over the rooftop tour. [Source](https://github.com/dassin-alan/wutongli) |

## AI developer tools

**[AgentDeck](https://github.com/dassin-alan/agentdeck)** · [Try the offline replay](https://github.com/dassin-alan/agentdeck#try-it-offline)

Move the tests from second 60 to second 10. The same 130 seconds of work now fit into 80 seconds. Accept the last report and watch which counter changes. This unofficial T3 Code demo uses synthetic tasks and runs independently of the app.

**[AgentBench Studio](https://github.com/dassin-alan/agentbench-studio)** · [Run the A/B demo](https://github.com/dassin-alan/agentbench-studio#使用内置示例)

Two local frontends face the same Playwright tests. One has a broken details button. Follow the failure from the assertion to the browser log and screenshot.

## Reliability & evaluation

**[Reliable Job Queue](https://github.com/dassin-alan/reliable-job-queue)** · [Reproduce a late acknowledgement](https://github.com/dassin-alan/reliable-job-queue/blob/main/docs/engineering.md)

A new worker inherits an old worker’s name. SQLite needs one more piece of information to tell their attempts apart.

**[Agent Workflow Evals](https://github.com/dassin-alan/agent-workflow-evals)** · [Compare two policies](https://github.com/dassin-alan/agent-workflow-evals/blob/main/docs/engineering.md)

Across 45 synthetic cases, 16 verdicts change. Two more cases change rule order. A nineteenth difference appears only when you compare each rule’s severity.

## Engineering notes

- [The canvas is still there. Is WebGL drawing?](notes/render-recovery.md)
- [When two workers share a name](notes/late-ack.md)
- [Why 130 seconds of work takes 80 seconds](notes/task-receipts.md)
- [Can a mobile screenshot support a desktop assertion?](notes/evidence.md)

## More projects

[Research records](https://github.com/dassin-alan/research-workflow) · [Modeling submission checks](https://github.com/dassin-alan/modeling-workflow-skills) · [Scheduling experiments](https://github.com/dassin-alan/chronoslab) · [Explore the full selection](PROJECTS.md)

## Development & attribution

I use AI assistance in development and testing. The queue grew out of an [engineering benchmark](https://github.com/dassin-alan/reliable-job-queue/blob/main/PROVENANCE.md). Before reusing code or assets, check each project’s terms, including the [portfolio notices](https://github.com/dassin-alan/dass-portfolio/blob/main/THIRD_PARTY_NOTICES.md) and [Wutongli credits](https://github.com/dassin-alan/wutongli/blob/main/ASSET_LICENSES.md).
