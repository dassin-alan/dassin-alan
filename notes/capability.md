# When Greedy Scheduling Wastes a Worker

[Profile](../README.md) · [中文主页](../README.zh-CN.md) · [Repository](https://github.com/dassin-alan/agentdeck) · [Source](https://github.com/dassin-alan/agentdeck/blob/main/runtime/matching.py)

Two jobs arrive in order. Study needs reading, review needs review. A can do either, B can only read. If the first job takes A, the second waits while B sits idle.

Start at the unmatched review. Follow its edge to A, follow the occupied edge back to study, then move study to B. Reversing that alternating path raises the assignment count from one to two without losing an earlier job.

## Reproduce from the repository root

~~~sh
python -m unittest discover -s tests -p test_matching.py -v
~~~

The test independently branches over eligible workers and the choice to leave a task unmatched. On 1,000 small rosters it checks the size of both maximum and weighted matchings. Equal size says nothing about optimal cost or fairness across time.

## 贪心分配为什么会浪费一名执行者

先来一份阅读任务，再来一份审核任务。A 两项都会，B 只会阅读。先把阅读交给 A，审核就只能等，B 也在等。沿着“审核、A、阅读、B”这条交替路径改派，两个任务就能同时开始。测试对一千组小实例独立枚举分配与跳过两种决定，核对最大匹配和加权策略的匹配数。数量最优不能推出长期公平或总成本最优。
