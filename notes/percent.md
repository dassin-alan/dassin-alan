# A Hundredfold Error in Plain Sight

[Profile](../README.md) · [中文主页](../README.zh-CN.md) · [Repository](https://github.com/dassin-alan/modeling-workflow-skills) · [Source](https://github.com/dassin-alan/modeling-workflow-skills/blob/main/skills/paper-claim-audit/scripts/check.py)

The evidence is 64 hits in 100 trials. The paper stores a fraction of 0.64. Place the marker between that number and a percent sign and the reader sees 0.64%, a fraction of 0.0064.

Inspect both sides of the invisible marker. A number that matches to the left is only a prefix if the next visible characters continue the quantity. Include full-width punctuation, HTML entities, emphasis, digits and exponent suffixes in the regression.

## Reproduce from the repository root

~~~sh
python -m unittest discover -s tests -p test_paper_trace.py -k marker_cannot_split_quantity -v
~~~

The plain fraction passes. Every altered suffix in the test is blocked as display_mismatch. A separate denominator check is still needed when a paper and its ledger agree on the wrong population.

## 一个藏在标记旁的百倍误差

分子 64，分母 100，无量纲结果是 0.64。若把标记插在数字和百分号之间，读者看到的是 0.64%，也就是 0.0064。检查器需要读标记两边。纯小数通过，后接半角或全角百分号、千分号、实体、强调符号包裹的百分号、数字或指数都应拦下。分母是否正确仍需单独复算。
