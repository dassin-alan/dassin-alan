# The right measurement on the wrong specimen

[Profile](../README.md) · [中文主页](../README.zh-CN.md) · [Evidence Guard](https://github.com/dassin-alan/research-workflow)

Two specimens of the same alloy both measure 3.5 ± 0.1 mm. Replacing one citation with the other leaves the numeric comparison unchanged. A sample ID carries information that the measurement cannot recover.

## Reproduce with synthetic inputs

Run from the linked repository root. This exercise includes a deliberate failure or incomplete result.

~~~sh
python skills/evidence-guard/scripts/check.py --root examples/evidence-guard/materials --challenge
python skills/evidence-guard/scripts/check.py --root examples/evidence-guard/materials
~~~

The challenge points to E2. Check the reported sample and the record locator. The corrected reference points to E1. Even a correct match requires a reviewer to verify the original labels and the choice of specimen.

## 数字正确，引用的却是另一批样本

两批合金的厚度都是 3.5 ± 0.1 mm，换掉引用后数值仍然正确。第一条命令把报告中的 A 批指向 E2 的 B 批记录，第二条改回 E1。编号与定位能发现串样，但还要人工核实原始标签，不能从相同的测量值倒推出样本身份。
