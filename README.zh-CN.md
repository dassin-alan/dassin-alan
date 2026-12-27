# 你好，我是 Dass

[English](README.md) · [精选项目](PROJECTS.zh-CN.md)

我做浏览器里的 3D 世界，也研究程序出错后怎样恢复。你可以开车逛我的作品集，或者从一个迟到的任务回执开始，看看同名进程怎样误认别人的工作。

## 两个可以探索的世界

| [开车逛作品集](https://dassin-alan.github.io/dass-portfolio/world.html) | [跟着橘猫走屋顶](https://dassin-alan.github.io/wutongli/index.html#tour) |
| --- | --- |
| [![山谷公路上的车](images/driving.png)](https://dassin-alan.github.io/dass-portfolio/world.html) | [![从猫的视角看街巷](images/rooftops.png)](https://dassin-alan.github.io/wutongli/index.html#tour) |
| 进六栋建筑看看，或打开[阅读版](https://dassin-alan.github.io/dass-portfolio/) · [29 秒录屏](https://github.com/dassin-alan/dass-portfolio/releases/download/v11.0.0/drive.mp4) | 走过十个地点回到纸箱。按移动键随时接管。 |
| [Dass Portfolio](https://github.com/dassin-alan/dass-portfolio) · [案例](https://github.com/dassin-alan/dass-portfolio/blob/v11.0.0/docs/engineering.md) · [PR](https://github.com/dassin-alan/dass-portfolio/pull/1) · [CI](https://github.com/dassin-alan/dass-portfolio/actions/runs/52057223871) · [v11.0.0](https://github.com/dassin-alan/dass-portfolio/releases/tag/v11.0.0) | [梧桐里](https://github.com/dassin-alan/wutongli) · [案例](https://github.com/dassin-alan/wutongli/blob/v0.5.0/docs/engineering.md) · [PR](https://github.com/dassin-alan/wutongli/pull/1) · [CI](https://github.com/dassin-alan/wutongli/actions/runs/52057879096) · [v0.5.0](https://github.com/dassin-alan/wutongli/releases/tag/v0.5.0) |

## 可靠性与评测

**[Reliable Job Queue](https://github.com/dassin-alan/reliable-job-queue)** · [案例](https://github.com/dassin-alan/reliable-job-queue/blob/v0.2.0/docs/engineering.md) · [PR](https://github.com/dassin-alan/reliable-job-queue/pull/1) · [CI](https://github.com/dassin-alan/reliable-job-queue/actions/runs/52057211524) · [v0.2.0](https://github.com/dassin-alan/reliable-job-queue/releases/tag/v0.2.0)

进程重启后复用了同一个名字，旧回执还能完成新任务吗？用 SQLite 重现这个时序，查看按租约校验的修复和[重试开销](https://github.com/dassin-alan/reliable-job-queue/blob/v0.2.0/docs/benchmark.md)。

**[Agent Workflow Evals](https://github.com/dassin-alan/agent-workflow-evals)** · [案例](https://github.com/dassin-alan/agent-workflow-evals/blob/v0.2.0/docs/engineering.md) · [PR](https://github.com/dassin-alan/agent-workflow-evals/pull/1) · [CI](https://github.com/dassin-alan/agent-workflow-evals/actions/runs/52057204890) · [v0.2.0](https://github.com/dassin-alan/agent-workflow-evals/releases/tag/v0.2.0)

在 45 个固定案例上，严格策略改变了 16 个判断，另有 2 个案例只改变规则顺序。可下载离线报告逐条核对。

## 工程笔记

[画布还在，画面恢复了吗？](notes/render-recovery.md) · 如何用输入回放和像素采样检查 WebGL 恢复。

我在开发中使用 AI 辅助。队列项目基于已有工程基准，[来源与改动](https://github.com/dassin-alan/reliable-job-queue/blob/v0.2.0/PROVENANCE.md)可查。

[查看全部七个精选项目](PROJECTS.zh-CN.md)，包括前端对比评测、科研复现和建模提交检查。
