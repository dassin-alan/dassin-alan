# When two workers share a name

[Profile](../README.md) · [中文主页](../README.zh-CN.md) · [Reliable Job Queue](https://github.com/dassin-alan/reliable-job-queue)

A worker named `reader` takes job 42, calls a slow service and stops responding. Its lease expires. After recovery and backoff a replacement process starts with the same name and claims job 42. Just then, the first request returns.

| Event | What the queue sees |
| --- | --- |
| First claim | Job 42, owner `reader`, attempt A |
| Replacement claim | Job 42, owner `reader`, attempt B |
| Late success **or** failure from A | Reject the old receipt. B still owns the job. |
| B finishes before its deadline | Only B can acknowledge this claim. |

Checking the name and deadline alone would let A borrow B’s fresh deadline. The [queue update](https://github.com/dassin-alan/reliable-job-queue/blob/main/src/jobqueue/queue.py) also checks the identifier returned by `claim_with_lease`. The legacy `claim` API still relies on unique worker names.

## Try the race

After [installing the package](https://github.com/dassin-alan/reliable-job-queue#try-it), run this from the checkout.

~~~sh
python -m unittest tests.test_lease_identity tests.test_process_recovery -v
~~~

The [regression test](https://github.com/dassin-alan/reliable-job-queue/blob/main/tests/test_lease_identity.py) checks both ways the old worker might finish. Rejecting its database write cannot undo a payment or a message that already went out. Give the destination a stable job ID for deduplication across attempts.

## 两个进程用了同一个名字

旧进程和新进程都叫 `reader`，任务编号也相同。只检查名字和截止时间，旧进程就能借用新进程的有效期。每次领取都有自己的标识，旧回执无论报告成功还是失败，都不能更改新一轮领取。上面的回归测试覆盖了两种情况。

队列可以拒绝旧回执，却无法撤回已经发出的消息。外部服务需要用跨重试保持不变的任务编号去重。
