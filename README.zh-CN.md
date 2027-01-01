# 你好，我是 Dass

[English](README.md) · [十一个精选项目](PROJECTS.zh-CN.md) · [直接阅读作品集](https://dassin-alan.github.io/dass-portfolio/)

我做 AI 开发工具、科研基础设施和交互式三维世界。我关心一件事。换了执行者、样本或场景以后，原来的证据还能支持结论吗？

## 走进作品集

[![沿山谷公路驶向工作室](images/driving.png)](https://dassin-alan.github.io/dass-portfolio/world.html)

[开车逛小镇](https://dassin-alan.github.io/dass-portfolio/world.html)，停好车就能走进六栋建筑。也可以看 [Dass Portfolio 源码](https://github.com/dassin-alan/dass-portfolio)。

## 六个可复现的工程案例
| 项目 | 问题 |
| --- | --- |
| [Paper Trace](https://github.com/dassin-alan/modeling-workflow-skills) | [论文和台账都写着 80%，另外 20 次尝试去哪了？](notes/paper-trace.md) |
| [Evidence Guard](https://github.com/dassin-alan/research-workflow) | [数字正确，引用的却是另一批样本](notes/identity.md) |
| [WorldCheck](https://github.com/dassin-alan/worldcheck) | [换了雨棚，谁还能走过去？](notes/clearance.md) |
| [Skill Lab](https://github.com/dassin-alan/skill-lab) | [技能装好了，为什么仍然跑不起来？](notes/skill-portability.md) |
| [Creative Pipeline](https://github.com/dassin-alan/short-drama-workflow) | [前 12 帧正常，片尾却已损坏](notes/last-frame.md) |
| [Delivery Evidence Evals](https://github.com/dassin-alan/agent-workflow-evals) | [通过率 100%，为什么只得 10 分？](notes/coverage.md) |

## AI 开发工具

**[AgentDeck](https://github.com/dassin-alan/agentdeck)** · [试试离线回放](https://github.com/dassin-alan/agentdeck#try-it-offline)

把测试从第 60 秒提前到第 10 秒，130 秒的工作就能在 80 秒内完成。再签收最后一份报告，看看哪个数字变了。这套非官方 T3 Code 扩展的演示使用合成任务，可以脱离宿主运行。

[回放一次调度器重启](https://github.com/dassin-alan/agentdeck/blob/main/docs/runtime.md)，检查过期尝试能否提交结果。

**[AgentFlow Studio](https://github.com/dassin-alan/agentflow-studio)** · [打开工作台](https://dassin-alan.github.io/agentflow-studio/)

旧版客户端读不懂新版存档。怎样避免空白工作区自动覆盖它？[跟踪一次导入失败](notes/preserve-work.md)。

## 可靠性与评测

**[Reliable Job Queue](https://github.com/dassin-alan/reliable-job-queue)** · [复现一次迟到的回执](https://github.com/dassin-alan/reliable-job-queue/blob/main/docs/engineering.md)

新进程沿用了旧进程的名字。SQLite 还需要哪条信息，才能分清两次领取？

**[Agent Workflow Evals](https://github.com/dassin-alan/agent-workflow-evals)** · [比较两套策略](https://github.com/dassin-alan/agent-workflow-evals/blob/main/docs/engineering.md)

45 个合成场景里，16 项最终判定变化，另有 2 项规则顺序变化。逐条对照规则的严重程度，才能看见第 19 项差异。

**[ChronosLab](https://github.com/dassin-alan/chronoslab)**

实验设备临时停机后，哪些任务必须推迟？调整设备可用时段，检查人员冲突和前置依赖，再撤销改动。

## 工程笔记

- [画布还在，WebGL 还在绘制吗？](notes/render-recovery.md)
- [两个进程用了同一个名字](notes/late-ack.md)
- [130 秒的工作，为什么 80 秒就能完成？](notes/task-receipts.md)
- [移动端截图能为桌面端断言作证吗？](notes/evidence.md)

## 更多项目

[科研记录](https://github.com/dassin-alan/research-workflow) · [建模与论文检查](https://github.com/dassin-alan/modeling-workflow-skills) · [查看完整精选目录](PROJECTS.zh-CN.md)

## 开发与来源

我在开发和测试中使用 AI 辅助。可查阅[队列项目来源](https://github.com/dassin-alan/reliable-job-queue/blob/main/PROVENANCE.md)和[作品集第三方声明](https://github.com/dassin-alan/dass-portfolio/blob/main/THIRD_PARTY_NOTICES.md)。
