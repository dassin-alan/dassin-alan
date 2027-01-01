# 你好，我是 Dass

[English](README.md) · [八个精选项目](PROJECTS.zh-CN.md) · [直接阅读作品集](https://dassin-alan.github.io/dass-portfolio/)

我做 AI 开发工具，也做可以自由探索的三维世界。我喜欢追查那些一眼看不出来的故障。页面能操作，画布却一片空白。子任务已经跑完，结果却还在等人签收。

## 两个可以探索的世界

| [开车逛 Dass Portfolio](https://dassin-alan.github.io/dass-portfolio/world.html) | [跟着橘猫逛梧桐里](https://dassin-alan.github.io/wutongli/index.html#tour) |
| --- | --- |
| [![沿山谷公路驶向工作室](images/driving.png)](https://dassin-alan.github.io/dass-portfolio/world.html) | [![从橘猫的视角看梧桐里的街巷](images/rooftops.png)](https://dassin-alan.github.io/wutongli/index.html#tour) |
| 停车后，走进六栋建筑看看。[源码](https://github.com/dassin-alan/dass-portfolio) | 屋顶导览途中，按移动键就能接管橘猫。[源码](https://github.com/dassin-alan/wutongli) |

## AI 开发工具

**[AgentDeck](https://github.com/dassin-alan/agentdeck)** · [试试离线回放](https://github.com/dassin-alan/agentdeck#try-it-offline)

把测试从第 60 秒提前到第 10 秒，130 秒的工作就能在 80 秒内完成。再签收最后一份报告，看看哪个数字变了。这套非官方 T3 Code 扩展的演示使用合成任务，可以脱离宿主运行。

**[AgentBench Studio](https://github.com/dassin-alan/agentbench-studio)** · [运行双项目示例](https://github.com/dassin-alan/agentbench-studio#使用内置示例)

让两个本地前端跑同一组 Playwright 测试。其中一个详情按钮故意做坏了。沿着失败的断言，找到对应的浏览器日志和截图。

## 可靠性与评测

**[Reliable Job Queue](https://github.com/dassin-alan/reliable-job-queue)** · [复现一次迟到的回执](https://github.com/dassin-alan/reliable-job-queue/blob/main/docs/engineering.md)

新进程沿用了旧进程的名字。SQLite 还需要哪条信息，才能分清两次领取？

**[Agent Workflow Evals](https://github.com/dassin-alan/agent-workflow-evals)** · [比较两套策略](https://github.com/dassin-alan/agent-workflow-evals/blob/main/docs/engineering.md)

45 个合成场景里，16 项最终判定变化，另有 2 项规则顺序变化。逐条对照规则的严重程度，才能看见第 19 项差异。

## 工程笔记

- [画布还在，WebGL 还在绘制吗？](notes/render-recovery.md)
- [两个进程用了同一个名字](notes/late-ack.md)
- [130 秒的工作，为什么 80 秒就能完成？](notes/task-receipts.md)
- [移动端截图能为桌面端断言作证吗？](notes/evidence.md)

## 更多项目

[科研记录](https://github.com/dassin-alan/research-workflow) · [建模提交检查](https://github.com/dassin-alan/modeling-workflow-skills) · [排程实验](https://github.com/dassin-alan/chronoslab) · [查看完整精选目录](PROJECTS.zh-CN.md)

## 开发与来源

我在开发和测试中使用 AI 辅助。队列项目源自[工程基准](https://github.com/dassin-alan/reliable-job-queue/blob/main/PROVENANCE.md)。复用代码或素材前，请核对各项目的许可范围，包括[作品集第三方声明](https://github.com/dassin-alan/dass-portfolio/blob/main/THIRD_PARTY_NOTICES.md)和[梧桐里素材来源](https://github.com/dassin-alan/wutongli/blob/main/ASSET_LICENSES.md)。
