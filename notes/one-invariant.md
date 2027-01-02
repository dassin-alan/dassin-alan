# Two Valid Transactions, One Broken Invariant

[Profile](../README.md) · [中文主页](../README.zh-CN.md) · [Repository](https://github.com/dassin-alan/txnforge) · [Source](https://github.com/dassin-alan/txnforge/blob/main/tests/serial-oracle.test.ts)

Two people are on call. Each sees the other on duty and updates only their own key. Both writes can commit under snapshot isolation. A final count of zero is incompatible with any serial execution of that decision rule.

The generated analogue starts with absent keys. Every participant reads a neighbor and publishes its own ID. If all reads return absence, the last writer in any complete serial order contradicts the trace. Aborting one participant breaks the ring.

## Reproduce from the repository root

~~~sh
npm ci
npm test -- tests/serial-oracle.test.ts
~~~

An independent map tries every candidate order of surviving transactions. The test spans 608 histories, two isolation levels and two to five actors. The witness concerns a small point-read family. It cannot establish general serializability or physical crash safety.

## 两笔合法事务如何破坏一个约束

两人值班，每个人都看到对方在岗，然后只改自己的键。快照隔离允许两次提交，最终无人值班。测试把它抽象为读邻居、写自己的环。若所有键原先都不存在，完整串行顺序中的最后一个写者必然看见邻居。回滚一人就打断了环。独立映射为 608 条历史搜索串行解释，覆盖两种隔离级别和二至五名参与者，范围限于这组点读写。
