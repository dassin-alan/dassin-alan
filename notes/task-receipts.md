# Why 130 seconds of work takes 80 seconds

[Profile](../README.md) · [中文主页](../README.zh-CN.md) · [AgentDeck](https://github.com/dassin-alan/agentdeck)

Two questions come up when I look at a task timeline. How much work ran in parallel? Which results did the parent actually accept?

## Move the tests

In the [offline replay](https://github.com/dassin-alan/agentdeck#try-it-offline), set the test start to second 60, then to second 10. The synthetic run contains three tasks.

| Task | Sequential | Overlapping |
| --- | --- | --- |
| Review | 0–60 s | 0–60 s |
| Tests | 60–100 s | 10–50 s |
| Report | 100–130 s | 50–80 s |

Adding the task durations gives 60 + 40 + 30 = 130 seconds in both runs. The [timeline engine](https://github.com/dassin-alan/agentdeck/blob/main/manager/core/timeline145.js) also measures the union of the intervals. In the second run at least one task is active for 80 seconds. A gap with no active tasks would contribute nothing to this measure.

## Accept the report

Select **Accept report**. The count goes from 2/3 to 3/3. Neither duration moves. [Matching the receipt to the right run](https://github.com/dassin-alan/agentdeck/blob/main/docs/architecture.md) matters because delivery alone does not show that the parent accepted the result.

The example uses invented times to demonstrate the arithmetic. It measures no provider or model.

## 130 秒的工作，为什么 80 秒就能完成？

把测试从第 60 秒提前到第 10 秒，三项任务的时长之和仍为 130 秒。把重叠时间只算一次，就有 80 秒至少有一项任务在运行。所有任务都暂停的空档不计入覆盖时长。

再签收报告，计数从 2/3 变为 3/3，两种时长都不变。父任务是否确认收件，需要单独核对回执。演示采用合成时间，不能用来比较模型速度。

[Delivery and acceptance](acceptance.md) also matter when a dependency is waiting.

[下游等待签收](acceptance.md)展示了这个区别怎样影响派发。
