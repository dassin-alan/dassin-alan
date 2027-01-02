# Recovering After the Scheduler Dies

[Profile](../README.md) · [中文主页](../README.zh-CN.md) · [Repository](https://github.com/dassin-alan/agentdeck) · [Source](https://github.com/dassin-alan/agentdeck/blob/main/runtime/ledger.py)

An analyst holds a four-tick lease. A reviewer awaits approval and an unrelated task fails. Close the SQLite connection after approval, reopen it and resubmit study. A naive restart might manufacture a second copy or forget the first lease.

Use a stable task ID, record expiry and bind completion to the live attempt. The stale-result test separately submits a late result at expiry and again after attempt two is issued. Both attempts to publish the old result must fail.

## Reproduce from the repository root

~~~sh
python -m unittest discover -s tests -p test_runtime.py -v
~~~

The replay ends with accepted, delivered and failed, and exactly one expiry. Running it in a second directory yields the same events. This tests close and reopen with synthetic time. It does not reproduce sudden power loss during a disk write.

## 调度器重启后如何拒收迟到结果

分析员持有四拍租约，审核任务等待批准，另一个任务失败。批准后关闭连接，重开 SQLite，再提交 study。稳定的任务编号避免重建，完成事件还要核对当前租约和尝试编号。另一项测试在租约到期和二次派发后分别提交旧结果，两次都拒收。两个新目录回放一致，只有一次过期。模拟关闭重开无法覆盖断电时的磁盘行为。
