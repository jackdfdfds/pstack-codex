---
name: principle-guard-the-context-window
description: 分批处理大量输入，保留关键证据的位置和必要的结论。
license: MIT
metadata:
  source: cursor/plugins/pstack
  version: 0.15.51
  adapter: codex-zh
---

# 控制上下文

先定位索引、符号、测试和时间窗口，再按批次读必要片段。把大文件转换为本地可查询的结果，只保留结论、证据位置和未决问题。需要并行且获准时参考 [分工规则](../poteto-mode/references/roles.md)。保留能重现结论的路径和操作，敏感内容不要复制进长期记录。
