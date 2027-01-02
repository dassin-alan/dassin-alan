# Two documents agree on 80%. Where did the other 20 attempts go?

[Profile](../README.md) · [中文主页](../README.zh-CN.md) · [Paper Trace](https://github.com/dassin-alan/modeling-workflow-skills)

The report counts 64 successes in 80 attempts. Both the paper and the ledger agree. The source rows contain 30 successes in 50 attempts and 34 in another 50. Dropping twenty attempts changes the research question.

## Reproduce with synthetic inputs

Run from the linked repository root. This exercise includes a deliberate failure or incomplete result.

~~~sh
python skills/paper-claim-audit/scripts/check.py --root examples/paper-trace/wrong-denominator
python skills/paper-claim-audit/scripts/check.py --root examples/paper-trace/reproducible-paper
~~~

In the first run inspect C1, line 5 and data rows 1 and 2. The display and source bytes match but the denominator fails. The second run includes four recomputed claims and the figure inputs. For a longer study, count matched text, available sources and recomputed statistics independently.

## 论文和台账都写着 80%，另外 20 次尝试去哪了？

正文和台账同时用了 64/80。源表两行分别记录了 50 次中的 30 次和 50 次中的 34 次。分母少了 20 次，论文讨论的总体也随之改变。检查 C1 的第 5 行，再看源表第 1、2 条记录。修正后的报告还能复算中位数、均值和分位数。面对更多主张时，应分别统计正文吻合、来源可得和复算成功的数量。

[Check the unit beside the marker](percent.md) after the denominator matches.

分母一致后还要核对[标记旁的单位](percent.md)。
