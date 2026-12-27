# 精选项目

[返回主页](README.zh-CN.md) · [English](PROJECTS.md)

## 可以直接玩的两个世界

| 作品 | 试一试 | 工程案例 |
| --- | --- | --- |
| [Dass Portfolio](https://github.com/dassin-alan/dass-portfolio) | [开车进山谷](https://dassin-alan.github.io/dass-portfolio/world.html)，走进六栋建筑。也可以直接[阅读项目故事](https://dassin-alan.github.io/dass-portfolio/)。 | [WebGL 恢复后，如何识别空白画面](notes/render-recovery.md) |
| [梧桐里](https://github.com/dassin-alan/wutongli) | [跟橘猫上屋顶](https://dassin-alan.github.io/wutongli/index.html#tour)，在十站导览途中按移动键接管。 | [不同帧率下的路线回放](https://github.com/dassin-alan/wutongli/blob/v0.5.0/docs/engineering.md) |

## 两个可复现的工程问题

### [Reliable Job Queue](https://github.com/dassin-alan/reliable-job-queue)

进程退出后，新进程复用了旧名字。旧回执到达时，它还能确认新进程的任务吗？用 SQLite [复现这个时序](https://github.com/dassin-alan/reliable-job-queue/blob/v0.2.0/docs/engineering.md)，再对照[故障注入实验](https://github.com/dassin-alan/reliable-job-queue/blob/v0.2.0/docs/benchmark.md)。该项目从[已有工程基准](https://github.com/dassin-alan/reliable-job-queue/blob/v0.2.0/PROVENANCE.md)演化而来。

### [Agent Workflow Evals](https://github.com/dassin-alan/agent-workflow-evals)

两套策略触发了相同规则，只是顺序不同，算不算行为变化？在 [45 个固定合成案例](https://github.com/dassin-alan/agent-workflow-evals/blob/v0.2.0/docs/engineering.md)上分开检查决策与规则顺序，全程离线。

## 三个本地工具

- **[AgentBench Studio](https://github.com/dassin-alan/agentbench-studio)** · 让 Playwright 对两个前端执行相同步骤。内置示例故意保留了一个失败页面，可用来核对截图、日志和推荐依据。换项目时要按页面调整选择器和启动端口。
- **[Research Workflow](https://github.com/dassin-alan/research-workflow)** · 为原始数据建立文件清单，修改一份合成输入后复查。文件摘要能发现内容变化，研究结论仍需人工评审。
- **[Modeling Workflow Skills](https://github.com/dassin-alan/modeling-workflow-skills)** · [复现重复行导致的指标冲突](https://github.com/dassin-alan/modeling-workflow-skills/blob/main/docs/engineering.md)，检查论文、CSV 和附件是否一致。请另行核对主办方要求。

开发中使用了 AI 辅助。复用前请查看各仓库的来源说明和许可范围。
