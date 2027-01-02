# Can everyone walk under the new canopy?

[Profile](../README.md) · [中文主页](../README.zh-CN.md) · [WorldCheck](https://github.com/dassin-alan/worldcheck)

Quay 01 has a route up to the studio. Lower the canopy at its entrance to 1.90 m. The small walker is 1.35 m tall. The tall one is 2.04 m. The floor under both feet is identical.

## Reproduce with synthetic inputs

Run from the linked repository root. This exercise includes a deliberate failure or incomplete result.

~~~sh
npm ci --ignore-scripts
npm test
node dist/cli.js low-canopy tall
~~~

Open dist/index.html after the tests and switch walkers under low-canopy. Compare the first blocked tick, the overhead collider and the return route. Changing the geometry invalidates a saved trace. The simulation approximates walls with boxes and samples support beneath the center of the body.

## 换了雨棚，谁还能走过去？

把雨棚降到 1.90 米，1.35 米角色能通过，2.04 米角色会被挡住。运行后打开 dist/index.html，切换 low-canopy 与体型，再反向走一次。检查首次碰撞的位置和对象。场景变更后必须重跑，旧轨迹不能替新场景作证。盒状代理和中心支撑探针有适用边界。

[Follow the road below a bridge](underpass.md) for the separate floor-selection test.

[桥下通行](underpass.md)另行验证重叠楼层的选择。
