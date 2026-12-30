---
name: swarm
description: 拆分互不冲突的工作，分配给可用的智能体并汇总验证结果和遗漏。
license: MIT
metadata:
  source: cursor/plugins/pstack
  version: 0.15.51
  adapter: codex-zh
---

# Swarm

## Start

先读 [Codex 分工规则](../poteto-mode/references/roles.md)。按下面四步记录进展。

1. Frame
2. Fan out
3. Aggregate
4. Report

## Phase A: Frame

1. State the done predicate and the artifact or report the swarm must return.
2. Choose the shape. Partition into slices, race N workers on identical briefs, or mix both. For a race or mixed shape, declare `first pass`, `rank all`, or `best-of` before spawning.
3. Use the actual number of slots and authorized model choices. Without delegation, run slices sequentially and identify this as a local check. A local check cannot stand in for a requested independent model race.
4. Give each worker its own writable output when it writes. When workers verify or measure commits, each brief names the exact SHAs. A measurement brief also names the method (sample count, what one sample is, order). The worker records both in its result.

## Phase B: Fan out

Launch authorized Codex workers with non-overlapping output ownership, in batches if needed. Use read-only inputs for checks.

Name the working directory, base revision and relevant uncommitted inputs in each brief. Agents share the filesystem unless explicitly isolated.

Every brief stands alone. Include the goal, scope, exact slice or race arm, how to verify, and what to report. Reports use `PASS`, `ISSUES`, or `BLOCKED` with evidence. A worker that can prove a defect reports `ISSUES` and lists every issue it can prove, not only the first.

If a worker drops out, proceed with N-1 and note it.

## Phase C: Aggregate

Read the terminal results. Drop a result that does not record the SHAs and method its brief names, and retry that slice once within budget. After a second miss, record a gap. A gap does not count as a pass. For coverage, every required slice needs a result. For a race, apply the selection rule declared up front. Use first pass, rank all, or best-of. Do not paste raw worker dumps.

## Phase D: Report

Return one consolidated in-chat report with a result table, issue one-liners, gaps or dropouts, and the race rule when used.

引用的 pstack 技能按这个文件的相对路径 `../名称/SKILL.md` 按需读取。尊重当前任务的只读、写入与发布范围。
