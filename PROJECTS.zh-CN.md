# 十七个公开项目

[返回主页](README.zh-CN.md) · [English](PROJECTS.md)

这里收录个人主页之外的公开项目。每个仓库都给出了运行要求与可复核的示例。

## 交互体验

### [Dass Portfolio](https://github.com/dassin-alan/dass-portfolio)

开车穿过小镇，或在不支持 WebGL 的设备上阅读同一组项目故事。[进入驾驶版](https://dassin-alan.github.io/dass-portfolio/world.html) · [打开阅读版](https://dassin-alan.github.io/dass-portfolio/) · [看驾驶录屏](https://github.com/dassin-alan/dass-portfolio/releases/download/v11.0.0/drive.mp4)

[怎样确认画布真的恢复了？](notes/render-recovery.md) 跟随 Chromium 测试，触发上下文丢失、检查备用入口，再次采样像素。

### [AgentFlow Studio](https://github.com/dassin-alan/agentflow-studio)

[打开工作台](https://dassin-alan.github.io/agentflow-studio/)，在浏览器中查看工作流的执行记录。

[导入失败时怎样保护存档？](notes/preserve-work.md) 对比启动加载与手动导入，检查自动保存会不会覆盖旧数据。

## 开发工具与调度

### [AgentDeck](https://github.com/dassin-alan/agentdeck)

查看任务重叠、交付和签收。用 Node.js 24 [构建独立回放页面](https://github.com/dassin-alan/agentdeck#try-it-offline)。另有[非官方 Windows 扩展](https://github.com/dassin-alan/agentdeck/blob/main/docs/windows.md)，仅针对特定构建的 T3 Code 0.1.18。

[执行时间和回执怎样分别计算？](notes/task-receipts.md) 签收最后一份报告后，计数增加，执行时间保持不变。

### [ChronosLab](https://github.com/dassin-alan/chronoslab)

用 Node.js 20 或更高版本运行 `npm start`。比较精确搜索和快速排程，观察临时设备故障会影响哪些后续实验。

运行 `npm test` 检查调度规则。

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

## 可复现实验

### [WorldCheck](https://github.com/dassin-alan/worldcheck)

[换了雨棚，谁还能走过去？](notes/clearance.md)

### [Skill Lab](https://github.com/dassin-alan/skill-lab)

[技能装好了，为什么仍然跑不起来？](notes/skill-portability.md)

### [Creative Pipeline](https://github.com/dassin-alan/short-drama-workflow)

[前 12 帧正常，片尾却已损坏](notes/last-frame.md)

## 系统、执行与动画

### [TxnForge](https://github.com/dassin-alan/txnforge)

为并发历史寻找串行解释，逐条观察日志持久化边界。

### [Local Agent Orchestrator](https://github.com/dassin-alan/local-agent-orchestrator)

在本地工作目录中执行有边界的分析任务。

### [RunForge](https://github.com/dassin-alan/runforge)

区分可以重试的失败和结果未明的执行。

### [Project Workflow Skills](https://github.com/dassin-alan/project-workflow-skills)

核对构建和恢复记录是否指向同一份文件。

### [Concurrent JSON Store](https://github.com/dassin-alan/concurrent-json-store)

复现先读再写的更新丢失，再对照共享锁下的两次递增。

### [2D Rig Production](https://github.com/dassin-alan/2d-rig-production)

拖动时间轴查看信使的八段动作，核对脚底锁定与关节限位。

## 更多工程手记

- [消失的二十次尝试](notes/paper-trace.md)
- [正确的读数，错误的样品](notes/identity.md)
- [用移动端证据支撑桌面主张](notes/evidence.md)
- [只覆盖一成的满分](notes/coverage.md)

---

开发中使用了 AI 辅助。参阅[队列项目来源](https://github.com/dassin-alan/reliable-job-queue/blob/main/PROVENANCE.md)、[AgentDeck 第三方声明](https://github.com/dassin-alan/agentdeck/blob/main/THIRD_PARTY_NOTICES.md)和[作品集素材说明](https://github.com/dassin-alan/dass-portfolio/blob/main/THIRD_PARTY_NOTICES.md)。
