# When rejecting an import still risks losing work

[AgentFlow Studio](https://github.com/dassin-alan/agentflow-studio/tree/v0.3.0) · [Protocol](https://github.com/dassin-alan/agentflow-studio/blob/v0.3.0/docs/agent-protocol.md) · [CI run](https://github.com/dassin-alan/agentflow-studio/actions/runs/52057922102)

Suppose a newer client wrote a run into browser storage. An older client opens the same site. It rejects the unfamiliar record, creates an empty workspace and starts autosaving. The parser made the right decision and the writer still destroyed the only copy.

## Check two entry points

| Starting state | Action | Evidence required |
| --- | --- | --- |
| Unreadable or future run at startup | Load the workspace | Preserve the original bytes, pause autosave and show the export warning |
| Valid work in the current tab | Try to import an unknown version | Record the failed attempt, reload and compare the active run with the previous export |
| A legacy step omits dependencies | Import the older record | Rebuild the step from its task, preserving task dependencies |

The [runtime test](https://github.com/dassin-alan/agentflow-studio/blob/v0.3.0/tests/local-runtime.test.js) places a synthetic v9 record in an isolated storage double. It asserts byte equality after startup. This isolates the writer from the browser UI. The [browser test](https://github.com/dassin-alan/agentflow-studio/blob/v0.3.0/checks/browser/smoke.mjs) then exercises an actual file input in a temporary Chromium profile.

The browser imports the example, exports a snapshot, tries an unsupported schema and waits for the failure event. After reload it compares the run ID, goal, tasks and outputs. The failure itself belongs in the log, so comparing the entire export would reject a useful audit entry.

## Reproduce without personal records

Use a clean checkout of v0.3.0 and the [browser setup](https://github.com/dassin-alan/agentflow-studio/blob/v0.3.0/docs/engineering.md). Run `node tests/local-runtime.test.js`, then `node checks/browser/smoke.mjs`. Both use synthetic data. The browser blocks external styling and diagram scripts during this check. It verifies the local workflow only.

**中文摘要**　导入失败和启动时遇到未知版本是两条不同的路径。前者要在刷新后保留原任务和结果，后者还要暂停自动保存，避免把旧客户端看不懂的记录覆盖掉。测试只使用合成数据。
