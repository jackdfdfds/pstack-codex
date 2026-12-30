---
name: architect
description: 从调用方出发，比较接口与数据结构，确定状态归属和模块边界。
license: MIT
metadata:
  source: cursor/plugins/pstack
  version: 0.15.51
  adapter: codex-zh
---

# Architect

Before writing code, trace every system the change touches, then sketch two different shapes for it (types, signatures, module boundaries) and pick the one where each piece of state has one owner, each task has one way to do it, and callers need to know least. Redesign instead of patching if workarounds repeat.

For a large or contested design, run the **arena** skill instead of sketching alone.

引用的 pstack 技能按这个文件的相对路径 `../名称/SKILL.md` 按需读取。尊重当前任务的只读、写入与发布范围。
