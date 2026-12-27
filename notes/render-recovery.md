# A visible canvas can still be blank

[Portfolio source](https://github.com/dassin-alan/dass-portfolio/tree/v11.0.0) · [Chromium test](https://github.com/dassin-alan/dass-portfolio/blob/v11.0.0/checks/browser/smoke.mjs) · [CI run](https://github.com/dassin-alan/dass-portfolio/actions/runs/52057223871)

The driving view can have a valid canvas element while WebGL has stopped drawing. A DOM test can pass in that state. I wanted to know whether a visitor could drive, lose the graphics context and return to a rendered scene.

## What gets built

~~~mermaid
flowchart LR
  C[Project text and project data] --> V[Validate and escape the shared library]
  V --> R[Reader build]
  V --> T[Town build]
  R --> H[index.html]
  T --> W[world.html]
  W -->|Graphics unavailable| H
  W -->|Context restored| W
~~~

The reader has its own entry point. It can still deliver the project text when the browser cannot start WebGL. Both entry points are built from the [same library](https://github.com/dassin-alan/dass-portfolio/blob/v11.0.0/docs/architecture.md).

## A small rendering probe

The test starts the car and waits for a positive speed. Inside an animation frame it checks WebGL 2, copies the canvas into a 64 × 40 sample and counts distinct pixel values. More than 16 must remain. Next it visits six interiors, reloads and checks that the trip can be resumed.

The browser extension WEBGL_lose_context triggers a controlled failure. The fallback link must lead to the reader. After restoring the context, the test waits until the context is active again and takes a second sample.

| Sample from the hosted build | Distinct values |
| --- | ---: |
| Driving | 1,999 |
| After restoration | 2,040 |

Both samples cleared the threshold in Chromium with software WebGL at 960 × 600. These counts can vary. A colorful error screen could pass a color threshold, so the test also checks movement, room navigation, context state and errors. This test cannot establish image quality or hardware frame rate.

## Reproduce

Follow the [browser setup](https://github.com/dassin-alan/dass-portfolio/blob/v11.0.0/docs/engineering.md) in the tagged checkout. Run `node checks/browser/smoke.mjs` on the standalone build. The hosted run used the same assertions with the URLs changed to the [published pages](https://dassin-alan.github.io/dass-portfolio/).

**中文摘要**　脚本先验证车辆确实移动，再抽样检查画面。主动触发 WebGL 上下文丢失后，先检查阅读入口，再恢复上下文并重新采样。色彩数只能排除一部分空白画面，画面质量和真机帧率还需要单独验证。
