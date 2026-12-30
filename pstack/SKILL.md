---
name: pstack
description: 用户要求用“土豆姐模式”、poteto-mode 或 pstack 做任务、选技能或查看用法时，进入本机 Codex 版 pstack。一般编程、同名 Linux 命令和安装请求不触发。
license: MIT
metadata:
  source: cursor/plugins/pstack
  version: 0.15.51
  adapter: codex-zh-entry
---

# pstack · Codex 中文入口

当用户要求按土豆姐的方法完成具体任务时，读取 [主流程](../poteto-mode/SKILL.md)，按该任务需要使用相应步骤。如果用户只问怎么用、有哪些技能或用哪个，读取 [帮助](../poteto-help/SKILL.md)，不开展实现。如果点名专项技能，直接读同级目录中的相应 SKILL.md，尊重其只读、只复述或只改写等边界。
使用用户的语言。用户只输入工具箱名时，给一条与当前工作相关的调用例子。不要把此模式写入项目常驻规则。
