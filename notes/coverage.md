# A perfect pass rate on one tenth of the task

[Profile](../README.md) · [中文主页](../README.zh-CN.md) · [Delivery Evidence Evals](https://github.com/dassin-alan/agent-workflow-evals)

An evaluator runs one of ten equally weighted checks. It passes. The tested pass rate is 100%, while coverage is 10%. Multiplying both quantities yields an effective score of 10/100.

## Reproduce with synthetic inputs

Run from the linked repository root. This exercise includes a deliberate failure or incomplete result.

~~~sh
python -m agent_evals delivery score examples/delivery/one-of-ten.json
python -m agent_evals delivery explain examples/delivery/wrong-viewport.json
~~~

Now inspect a desktop assertion linked to a mobile artifact. Even when its bytes are unchanged, the viewport differs. The must requirement stays blocked. Compare scores only when the requirements and scoring policies match.

## 通过率 100%，为什么只得 10 分？

十项等权需求只测了一项，已测通过率是 100%，覆盖率仅 10%，有效得分为 10。第二组案例把移动端证据绑定给桌面端断言，即使文件摘要正确，关键需求仍然阻断。跨方案比较之前还要核对相同需求和评分规则。

[Recheck the two examples](passing-score.md) with verified weight. The incorrect viewport has a legacy score of 80 and a verified score of zero.

[复核两份样例](passing-score.md)。视口不匹配时，旧分为 80，核验分为零。
