# What Does a Passing Benchmark Prove?

[Profile](../README.md) · [中文主页](../README.zh-CN.md) · [Repository](https://github.com/dassin-alan/agent-workflow-evals) · [Source](https://github.com/dassin-alan/agent-workflow-evals/blob/main/skills/delivery-evidence-audit/scripts/delivery.py)

Ten equally weighted requirements. Run one and pass it. A pass rate among tested checks gives 100%, yet nine requirements have no observation. Now run every check but present a mobile artifact for a desktop claim.

Count only passing weight with evidence bound to the right run, requirement and viewport. Preserve the legacy figure for readers of older reports. Check the verdict and comparison eligibility separately from the process exit code.

## Reproduce from the repository root

~~~sh
python -m agent_evals delivery explain examples/delivery/one-of-ten.json
python -m agent_evals delivery explain examples/delivery/wrong-viewport.json
~~~

The sparse example gives 10 verified points and REVIEW. The mismatched viewport gives legacy 80, verified 0 and BLOCKED. Neither report is eligible for comparison. Correctly evaluating an incomplete delivery can still exit successfully.

## 一个通过的评测到底证明了什么

十项等权需求只测一项，已测通过率 100%，核验分只有 10，状态为 REVIEW。另一个样例覆盖率为一，却把移动端产物当成桌面证据，旧分 80，核验分 0，状态 BLOCKED。两份报告都不可用于排名。评测命令正常退出只说明完成了计算。
