---
name: how
description: 从入口沿真实调用链解释子系统怎样工作，并标出关键源码位置。
license: MIT
metadata:
  source: cursor/plugins/pstack
  version: 0.15.51
  adapter: codex-zh
---

# 代码如何运行

只读。用一个具体输入，从真实入口沿调用链到可见结果。标明模块分工、数据形状、关键状态、读写位置、外部依赖和错误分支。按需核实常见误解，给出文件和行号。若问题是改动放哪里，比较现有边界并说明推荐位置。涉及历史动机时读 [$why](../why/SKILL.md)。区分读到的代码、运行证据与未知部分。无需修改源码。
