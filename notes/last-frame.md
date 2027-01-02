# The first twelve frames are fine

[Profile](../README.md) · [中文主页](../README.zh-CN.md) · [Creative Pipeline](https://github.com/dassin-alan/short-drama-workflow)

A two-second geometric test clip contains 48 frames. Its truncated copy retains enough container metadata to look plausible. A half-second sample can see twelve healthy frames.

## Reproduce with synthetic inputs

Run from the linked repository root. This exercise includes a deliberate failure or incomplete result.

~~~sh
python examples/export-check/generate.py media
python skills/production-audit/scripts/audit.py examples/export-check/manifest.json media/tail.mp4 --mode sample
python skills/production-audit/scripts/audit.py examples/export-check/manifest.json media/tail.mp4 --mode full
~~~

With FFmpeg and FFprobe installed, generate the fixtures locally. Compare coverage and technical_export_verified. The first sample covers the opening alone. A full pass has to decode to the declared frame count. Replace tail.mp4 with ok.mp4 for the control.

## 前 12 帧正常，片尾却已损坏

两秒的几何测试片共 48 帧。截掉片尾后，开头半秒仍可读出 12 帧。用 FFmpeg 和 FFprobe 运行下面的例子，观察覆盖范围与成片验收标记。将 tail.mp4 换成 ok.mp4 后再对照全片结果。技术检查不评价剪辑和叙事。

Run the container matrix with `python -m unittest discover -s tests -p test_export.py`. A shared demuxer name can describe MP4, MOV and 3GP. The audit also reads the primary brand.

同一解复用器能识别多种容器。测试逐一核对主品牌与申报容器，并拦截音轨提前结束的样片。
