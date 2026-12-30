---
name: principle-explain-the-number
description: 说明指标测到了什么、受什么限制，排除错误测量造成的差异。
license: MIT
metadata:
  source: cursor/plugins/pstack
  version: 0.15.51
  adapter: codex-zh
---

# Explain the Number

- **Write the decision before you run.** Name the result that would change it, and the noise floor. Stop when the run-to-run spread is larger than the effect.
- **Ask "why not double?"** Name the resource or code path that bounds the result, from a profile or counters taken during a run. A guess from reading the code is not a limiter.
- **List what else the number could be measuring** (errors, skipped or cached work, code that never ran, an untuned side, noise, a piece too small to matter) and rule out each one with evidence.
- **Keep the run count, the spread, and the limiter with the number.**

For a performance number, run the [benchmark-checklist](../benchmark-checklist/SKILL.md) skill. For an eval result, ask whether every run did the task, whether the gap holds across trials and models, and whether the scenario matters.

引用的 pstack 技能按这个文件的相对路径 `../名称/SKILL.md` 按需读取。尊重当前任务的只读、写入与发布范围。
