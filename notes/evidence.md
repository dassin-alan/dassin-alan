# Can a mobile screenshot support a desktop assertion?

[Profile](../README.md) · [中文主页](../README.zh-CN.md)

A desktop run checks the label on a button. A mobile run captures an image. Both use test ID T1. If we group only by test ID, the report finds an assertion and a screenshot even though nobody captured the desktop result.

| Fixture | Assertion coverage | Same-execution evidence |
| --- | --- | --- |
| Desktop assertion, mobile screenshot | 100% | 0% |
| Add a screenshot to the desktop execution | 100% | 100% |

## Reproduce the distinction

Run this synthetic example with Python 3. It models one requirement, with a separate record per execution. Each screenshot belongs to the run and viewport that produced it.

~~~python
rows = [
    dict(test="T1", run=1, viewport="desktop", assertion=True, screenshot=False),
    dict(test="T1", run=2, viewport="mobile", assertion=False, screenshot=True),
]
# Matching only on T1 produces a false positive.
assert any(r["assertion"] for r in rows) and any(r["screenshot"] for r in rows)


def supported():
    return any(r["assertion"] and r["screenshot"] for r in rows)


assert not supported()
rows[0]["screenshot"] = True
assert supported()
print("Same-execution evidence 0% -> 100%")
~~~

This establishes where the screenshot came from. A reviewer still has to check what it shows. A failing test can be well documented.

## 移动端截图能为桌面端断言作证吗？

同一个 T1，桌面端检查按钮文字，移动端只留下截图。按测试编号拼接记录，容易把两次执行误算成一份完整证据。

用 Python 3 运行上面的合成示例。要求同一次执行同时包含断言和截图后，证据覆盖率为 0%。给桌面端那次执行补上截图，覆盖率才升到 100%。截图是否拍到了关键状态，仍需人工核对。
