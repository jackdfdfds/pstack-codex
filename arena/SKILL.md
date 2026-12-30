---
name: arena
description: 让多个候选方案在相同条件下接受评测，选出合适的基础并验证整合结果。
license: MIT
metadata:
  source: cursor/plugins/pstack
  version: 0.15.51
  adapter: codex-zh
---

# Arena

先按 [Codex 分工规则](../poteto-mode/references/roles.md) 确认执行方式，列出准备、生成、交叉评分、选择、整合和验收阶段。

## Phase A: Frame

Every candidate gets the same prompt, so the prompt is the contract.

1. State the artifact each candidate is producing.
2. Derive the rubric, 3-6 concrete gradeable criteria for what success looks like on *this* task. It is the picker's tool in Phase D. Candidates only see the task.
3. Choose independent attempts against one brief. Use Codex agents only if permitted. Otherwise compare genuinely different approaches locally and label this as a single-agent comparison.
4. Give each candidate an isolated output directory or authorized worktree. Use the platform temporary directory. Do not let competing writes share a checkout.

## Phase B: Fan out

Give each attempt the same inputs and its own output path. Ask for the result, the alternatives considered, and a short design rationale. Keep candidates separate until they finish.

If a candidate produces no output, proceed with N-1 and note the dropout.

## Phase C: Cross-judge

Use an independent read-only judge when permitted and available. Hide model names and order, supply only artifacts and the rubric. Record the judge’s scores and recommendation. If an independent judge is unavailable, state this and keep your own assessment separate.

## Phase D: Pick a base

Read every candidate end to end before picking. Score each against the rubric criterion by criterion, not on holistic feel, and compare with the cross-judge when Phase C ran one. Agreement on the base confirms the pick. Disagreement means one of you is biased or the rubric was ambiguous. Read both rationales before deciding.

Pick the base a future maintainer can extend most easily without breaking invariants. When two feel tied, prefer the cleaner boundary or smaller API, per the Laziness Protocol.

## Phase E: Graft

Walk each losing candidate once more for what is worth porting into the base, usually one or two things per candidate, not most of it. Fold each graft in by hand, per the **redesign-from-first-principles** principle skill, so the result stays coherent under one mental model. Don't paste mechanically.

If the candidates converge on one shape, that is strong agreement. Use the consensus shape. No graft is needed. If they wildly diverge, Phase A was under-specified. Reframe and re-run rather than averaging the divergence.

## Phase F: Verify

Verify the synthesized artifact like any other output, per the **prove-it-works** principle skill. If verification finds a problem the arena missed, either Phase A was wrong (re-frame and re-run) or a candidate caught it and you missed the graft (go back to Phase E). Don't paper over it.

## Outputs

One synthesized artifact, with a short synthesis note alongside naming the base and why, the cross-judge's verdict or that Phase C skipped the judge, each graft with its source candidate, what was rejected and why, any convergence or dropouts, and the verification result.

引用的 pstack 技能按这个文件的相对路径 `../名称/SKILL.md` 按需读取。尊重当前任务的只读、写入与发布范围。
