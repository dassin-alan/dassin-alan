# Can a mobile screenshot support a desktop assertion?

[Profile](../README.md) · [中文主页](../README.zh-CN.md) · [AgentBench Studio](https://github.com/dassin-alan/agentbench-studio)

Imagine a single requirement tested by T1. The desktop run checks the text on a button. The mobile run captures a screenshot. A report grouped only by test ID can find both an assertion and an image, even though nobody captured the desktop result.

| Fixture | Assertion coverage | Strong evidence coverage |
| --- | --- | --- |
| Desktop assertion, mobile screenshot | 100% | 0% |
| Add a screenshot to the desktop execution | 100% | 100% |

Both rows have a single test ID. The [scoring code](https://github.com/dassin-alan/agentbench-studio/blob/main/packages/shared/src/scoring.ts) requires an executed assertion and supporting evidence in the same record. Even then a reviewer needs to check what the image actually shows. A failing test can be well documented.

## Reproduce the distinction

From the repository root, run the [synthetic scoring test](https://github.com/dassin-alan/agentbench-studio/blob/main/packages/shared/src/__tests__/scoring.test.ts).

~~~sh
npm ci --ignore-scripts --no-audit --no-fund
npm test -- packages/shared/src/__tests__/scoring.test.ts
~~~

For a browser example, [run the bundled comparison](https://github.com/dassin-alan/agentbench-studio#使用内置示例). Project B’s details button is deliberately broken. Look for `TEST-004` and the matching console error. The [case study](https://github.com/dassin-alan/agentbench-studio/blob/main/docs/engineering.md) documents the expected results. This fixture exercises the report, without ranking any coding model.

## 移动端截图能为桌面端断言作证吗？

同一个 T1，桌面端检查了按钮文字，移动端只留下截图。按测试编号拼接记录，容易把两次执行误算成一份完整证据。要求断言和证据来自同一条执行记录后，强证据覆盖率是 0%。补上桌面端对应的截图才升到 100%。

这只能确认材料来自同一次执行。截图是否拍到了关键状态，仍要看具体内容。内置示例中 Project B 的详情按钮故意失效，可以沿着 `TEST-004` 检查对应日志。
