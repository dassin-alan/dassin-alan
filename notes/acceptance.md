# A Completed Task Is Still Waiting

[Profile](../README.md) · [中文主页](../README.zh-CN.md) · [Repository](https://github.com/dassin-alan/agentdeck) · [Source](https://github.com/dassin-alan/agentdeck/blob/main/runtime/ledger.py)

Submit one and a dependent two. At tick 1, finish one with the string report. A dependency check based on process exit would immediately unlock two. A swapped file could now propagate through the run.

The ledger separates delivery from acceptance. It records the digest of the delivered content. At tick 2 the dispatcher returns an empty list, and accepting wrong raises an error. Accepting report at tick 3 makes two eligible at tick 4.

## Reproduce from the repository root

~~~sh
python -m unittest discover -s tests -p test_runtime.py -k receipt -v
~~~

The receipt test checks both rejection and eventual progress. Matching bytes bind this handoff to its result. Scientific quality or editorial approval still require their own review.

## 为什么完成后还需要签收

任务 two 依赖 one。第 1 拍交付 report，如果只看进程退出码，拿错文件也会放行。第 2 拍仍然没有可派任务，拿 wrong 签收会报错。第 3 拍用 report 核对摘要，第 4 拍才能派出 two。这个实验同时验证拒绝与后续放行，摘要相符仍不能证明内容正确。
