# A present skill can still fail to run

[Profile](../README.md) · [中文主页](../README.zh-CN.md) · [Skill Lab](https://github.com/dassin-alan/skill-lab)

Two packages can look complete and behave differently on a clean machine. The synthetic library includes a successful self-test, a self-test that exits with an error and packages with missing references.

## Reproduce with synthetic inputs

Run from the linked repository root. This exercise includes a deliberate failure or incomplete result.

~~~sh
python fixtures/generate.py demo
python skills/skill-package-audit/scripts/skill_lab.py verify demo/probe-00 --trusted-test
python skills/skill-package-audit/scripts/skill_lab.py verify demo/probe-08 --trusted-test
~~~

Generate the library in a new directory. Review both scripts before opting in to execution. Probe 00 passes. Probe 08 has an intact entry but fails its copied test. The test copy retains local privileges. Actual agent selection still requires a separate observation.

## 技能装好了，为什么仍然跑不起来？

在新目录生成合成技能库。先阅读两个测试脚本，再运行已知的合成测试。00 通过，08 的入口文件也完整，运行却失败。复制到临时目录不能隔离系统权限。真实任务中模型有没有选对技能，仍需另外验证。
