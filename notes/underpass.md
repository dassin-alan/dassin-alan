# Walking Under a Bridge

[Profile](../README.md) · [中文主页](../README.zh-CN.md) · [Repository](https://github.com/dassin-alan/worldcheck) · [Source](https://github.com/dassin-alan/worldcheck/blob/main/src/core.ts)

A road at height zero runs from x = −4 to 4. A shorter deck at height three covers its middle. At x = 0 both surfaces contain the same plan coordinate. Picking the highest surface would teleport a walker upward.

Carry the previously supported height forward. Admit only reachable steps, then test overhead clearance independently. The underside can block a tall walker even when selecting the lower road was correct.

## Reproduce from the repository root

~~~sh
npm ci --ignore-scripts
npm test
node --test tests/layers.test.mjs
~~~

The regression reverses both traversal direction and floor order. Every standard-profile sample stays at zero. A changed route or a different actor cannot be compared as though the building alone changed. These are sampled paths over synthetic boxes.

## 为什么角色会瞬移到桥面

道路高度为零，桥面高度为三，路线从横坐标 −4 到 4。只取最高面会让桥下的人瞬移。先按上一步的支撑高度判断台阶能否到达，再独立检查头顶净空。反转路线和楼层输入顺序，普通角色每一步都在零高度。身高变化也会改变通行结果，所以不能把不同角色的差异归因于建筑改动。
