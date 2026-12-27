# 项目索引

[返回主页](README.zh-CN.md) · [English](PROJECTS.md)

这里保留各个项目的离线入口、实验和原型。项目成熟度各有不同，使用或再分发前请核对相应仓库的来源和许可说明。可靠任务队列、TxnForge、RunForge 和并发 JSON 存储均由工程基准演化而来。

## 离线入门

下载相应仓库后，在支持 WebGL 2 的浏览器中打开前两个项目的本地页面。第三个项目需要 Git 和 Node.js 24 或更高版本。

| 项目 | 动手试试 |
| --- | --- |
| [Dass Portfolio](https://github.com/dassin-alan/dass-portfolio) | 在本地打开 `site/world.html`，开车探访六座建筑。也可以打开 `site/index.html`，直接阅读七个项目的故事。 |
| [Wutongli](https://github.com/dassin-alan/wutongli) | 打开 `index.html`，让橘猫从红凳跳上雨棚，沿屋顶走到广场。 |
| [Local Agent Orchestrator](https://github.com/dassin-alan/local-agent-orchestrator) | 依次运行 `npm ci` 和 `npm test`，跟踪模拟智能体在独立 Git 工作树中的修改、自动检查和只读审查。 |

## 软件工程

- **[TxnForge](https://github.com/dassin-alan/txnforge)** · 让两个事务从同一份快照开始，比较不同隔离级别下哪些写入能提交。
- **[RunForge](https://github.com/dassin-alan/runforge)** · 让任务失败后推进虚拟时钟，观察重试和资源锁如何相互影响。
- **[Concurrent JSON Store](https://github.com/dassin-alan/concurrent-json-store)** · 让多个线程在同一存储实例中更新计数器，观察 JSON 文件如何原子替换。
- **[Reliable Job Queue](https://github.com/dassin-alan/reliable-job-queue)** · 模拟工作进程中断并推进时钟，观察 SQLite 队列如何在租约到期时收回任务。

## AI 智能体与评测

- **[AgentFlow Studio](https://github.com/dassin-alan/agentflow-studio)** · 在浏览器里手动分解任务、记录结果、验证依赖并导入旧记录。工作区本身不调用模型。
- **[AgentBench Studio](https://github.com/dassin-alan/agentbench-studio)** · 对比不同智能体根据同一份需求生成的前端页面。
- **[Agent Workflow Evals](https://github.com/dassin-alan/agent-workflow-evals)** · 用合成案例离线对比两套策略如何处理授权、任务中断和证据缺失。

## 科研与建模

- **[Research Workflow](https://github.com/dassin-alan/research-workflow)** · 跟踪实验方案、结果和归档材料之间的证据关系。
- **[Physics Signal Modeling](https://github.com/dassin-alan/research-workflow/tree/main/skills/physics-signal-modeling)** · 检查 NumPy 数组中的信号饱和、突变和数据泄漏。
- **[Modeling Workflow Skills](https://github.com/dassin-alan/modeling-workflow-skills)** · 核对论文指标与 JSON、CSV 结果，离线检查提交材料和压缩包条目。

## 创意制作

- **[2D Rig Production](https://github.com/dassin-alan/2d-rig-production)** · 检查分层 PNG，跟着机器人示例制作便携式 HTML 动画。
- **[Short Drama Workflow](https://github.com/dassin-alan/short-drama-workflow)** · 用我编写的离线工具预检 30 秒短剧纸面样例。五项上游技能可从 [Drama Skills](https://github.com/zenstory-ai/drama-skills/tree/v0.14.0) 单独获取。

## 更多项目

- **[Project Workflow Skills](https://github.com/dassin-alan/project-workflow-skills)** · 整理项目交接证据，并将恢复的 Git 快照与已审核的文件清单逐项比对。
- **[AAB Agent Skill Pack](https://github.com/dassin-alan/aab-agent-skill-pack)** · 上游技能的三套平台版本，增量集中在索引、只读安装预览和测试。上游正文的再分发许可尚待核实。
- **[ChronosLab](https://github.com/dassin-alan/chronoslab)** · 模拟科研团队同时预约一台设备时的排程冲突。
- **[SignalGrid](https://github.com/dassin-alan/signalgrid)** · 模拟城市应急调度。
- **[GreyZoneFPS](https://github.com/dassin-alan/GreyZoneFPS)** · 体验第一人称射击原型的 Unity 和浏览器演示。

## 其他原型与脚手架

- [ChronicleOps](https://github.com/dassin-alan/chronicleops) · 通过事件记录重建离线项目排期。
- [Feishu Discussion Bot](https://github.com/dassin-alan/feishu-discussion-bot) · 飞书群聊讨论原型，实际运行需要外部服务。
- [Coffee Shop](https://github.com/dassin-alan/coffee-shop) · Google AI Studio 起始项目，保留作实验参考。
