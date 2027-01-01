# 八个精选项目

[返回主页](README.zh-CN.md) · [English](PROJECTS.md)

前两个作品可以在浏览器里直接体验，后六个项目提供本地示例。每一项都附上一个可以自己验证的工程问题。

## 交互世界

### [Dass Portfolio](https://github.com/dassin-alan/dass-portfolio)

开车穿过小镇，或在不支持 WebGL 的设备上阅读同一组项目故事。[进入驾驶版](https://dassin-alan.github.io/dass-portfolio/world.html) · [打开阅读版](https://dassin-alan.github.io/dass-portfolio/) · [看驾驶录屏](https://github.com/dassin-alan/dass-portfolio/releases/download/v11.0.0/drive.mp4)

[怎样确认画布真的恢复了？](notes/render-recovery.md) 跟随 Chromium 测试，触发上下文丢失、检查备用入口，再次采样像素。

### [梧桐里](https://github.com/dassin-alan/wutongli)

从橘猫的视角探索连通的三片街区。[开始屋顶导览](https://dassin-alan.github.io/wutongli/index.html#tour)，按移动键随时接管。

[不同帧率下的路线回放](https://github.com/dassin-alan/wutongli/blob/main/docs/engineering.md) 记录了回程路上的一只箱子如何暴露出路径问题。

## AI 开发工具

### [AgentDeck](https://github.com/dassin-alan/agentdeck)

查看任务重叠、交付和签收。用 Node.js 24 [构建独立回放页面](https://github.com/dassin-alan/agentdeck#try-it-offline)。另有[非官方 Windows 扩展](https://github.com/dassin-alan/agentdeck/blob/main/docs/windows.md)，仅针对特定构建的 T3 Code 0.1.18。

[执行时间和回执怎样分别计算？](notes/task-receipts.md) 签收最后一份报告后，计数增加，执行时间保持不变。

### [AgentBench Studio](https://github.com/dassin-alan/agentbench-studio)

在两个可信的本地前端上执行同一组 Playwright 测试。[运行 Windows 内置示例](https://github.com/dassin-alan/agentbench-studio#使用内置示例)，检查故意设置的详情按钮故障。

[一张截图来自哪个视口？](notes/evidence.md) 两次运行的证据被混用，可能让分数虚高。

## 可靠性与评测

### [Reliable Job Queue](https://github.com/dassin-alan/reliable-job-queue)

用限时租约领取 SQLite 队列里的任务，回收已过期的工作。[运行消费者示例](https://github.com/dassin-alan/reliable-job-queue#try-it) · [对比四组重试实验](https://github.com/dassin-alan/reliable-job-queue/blob/main/docs/benchmark.md)

[一次迟到的回执](notes/late-ack.md) 跟踪同一任务被两个同名进程先后领取的过程。

### [Agent Workflow Evals](https://github.com/dassin-alan/agent-workflow-evals)

用 45 项固定案例与 15 项独立回归案例离线比较工作流策略。[运行合成测试集](https://github.com/dassin-alan/agent-workflow-evals#quick-start)，查看 HTML 报告。

[第 19 项差异藏在哪里？](https://github.com/dassin-alan/agent-workflow-evals/blob/main/docs/engineering.md) 即使最终判定相同，个别规则也可能变得更严格。

## 科研与建模

### [Research Workflow](https://github.com/dassin-alan/research-workflow)

保留研究输入、决策和可复现的运行记录。用 Python 3.10 或更高版本[创建一次性示例研究](https://github.com/dassin-alan/research-workflow#start-an-offline-study)。

[当归档清单把自己也列进去](https://github.com/dassin-alan/research-workflow/blob/main/docs/engineering.md)，用同一路径的两种写法检查更新被拒绝后原文件是否完好。

### [Modeling Workflow Skills](https://github.com/dassin-alan/modeling-workflow-skills)

核对论文结论、JSON 结果、CSV 表格和提交附件。用 Python 3.12 或更高版本[检查示例项目](https://github.com/dassin-alan/modeling-workflow-skills#quick-start)。

[同一个指标出现两个值](https://github.com/dassin-alan/modeling-workflow-skills/blob/main/docs/engineering.md)，为什么重复行应当阻止提交检查通过？

---

**延伸阅读** · [AgentFlow Studio](https://dassin-alan.github.io/agentflow-studio/) 的[导入失败与本地存档保护](notes/preserve-work.md)。

开发中使用了 AI 辅助。各项目的来源和素材范围请参阅[队列项目来源](https://github.com/dassin-alan/reliable-job-queue/blob/main/PROVENANCE.md)、[AgentDeck 第三方声明](https://github.com/dassin-alan/agentdeck/blob/main/THIRD_PARTY_NOTICES.md)和[梧桐里素材说明](https://github.com/dassin-alan/wutongli/blob/main/ASSET_LICENSES.md)。
