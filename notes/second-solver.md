# Proving an Optimum with a Second Solver

[Profile](../README.md) · [中文主页](../README.zh-CN.md) · [Repository](https://github.com/dassin-alan/chronoslab) · [Source](https://github.com/dassin-alan/chronoslab/blob/main/reference/check.py)

Consider two schedules that both fit all mandatory experiments. One makes an important sample late. Comparing only the first objective declares a tie before checking the remaining objectives.

The reference constructs independent placement choices for two to four tasks in a one-hour window. CP-SAT enumerates feasible assignments. Ranking first maximizes mandatory count, priority and value, then minimizes weighted delay, makespan, idle fragments and the deterministic tie key.

## Reproduce from the repository root

~~~sh
python -m pip install -r reference/requirements.txt
python reference/check.py
~~~

In a separate virtual environment the script reports 100 calendars agreeing on seven levels. The exact solver must report OPTIMAL for this run. The comparison covers these finite calendars only. A budget cutoff in a larger search cannot certify optimality.

## 如何用第二个求解器复核最优解

两张表都排完必做实验，但其中一张让高优先级样品迟到。只看第一目标会误判平局。参考脚本在一小时窗口独立建立二到四项任务的候选位置，用 CP-SAT 枚举可行解，再依次比必做数、优先级、价值、加权延误、完工时间、碎片和确定性排序键。请在独立虚拟环境运行。一百组七级结果一致，结论只适用于这些单日实例。
