---
name: poteto-help
description: 根据当前任务推荐一个 pstack 技能，给出可直接复用的中文指令。
license: MIT
metadata:
  source: cursor/plugins/pstack
  version: 0.15.51
  adapter: codex-zh
---

# 选择 pstack 技能

按用户想得到的结果推荐最合适的一个入口、原因和一条可复制的指令。只问用法时不要替用户执行示例。用户界面输入 `$` 后按名称选择，或用自然语言说“用土豆姐模式”。一般任务可直接从 [$poteto-mode](../poteto-mode/SKILL.md) 开始，无需先配置。需要调整本套偏好时用 [$setup-pstack](../setup-pstack/SKILL.md)。
用户没有说清任务时，先判断要理解、改写、实现、验证还是交接。需要示例时读 [中文示例](references/recipes.md)，需要写任务描述时读 [提示词方法](references/prompting.md)。若用户只要一个推荐，不罗列完整清单。
对外只承诺本会话能实际使用的工具。模型、PR 平台、远程执行、图形或证明工具可能不可用。说明不能验证的部分。

## 直接调用

- [`$poteto-mode`](../poteto-mode/SKILL.md)　按任务选择工作流程，先明确目标和验收条件，交付时展示实测证据。
- [`$setup-pstack`](../setup-pstack/SKILL.md)　检查或配置 pstack 可用的角色、模型偏好和验证方式，仅用于设置本套工具。
- [`$architect`](../architect/SKILL.md)　从调用方出发，比较接口与数据结构，确定状态归属和模块边界。
- [`$arena`](../arena/SKILL.md)　让多个候选方案在相同条件下接受评测，选出合适的基础并验证整合结果。
- [`$automate-me`](../automate-me/SKILL.md)　从你确认过的工作习惯里提取重复决策，生成个人 Codex 模式。
- [`$benchmark-checklist`](../benchmark-checklist/SKILL.md)　核对性能测试的工作量、错误率、瓶颈、对照条件和结果是否可重复。
- [`$blast-radius`](../blast-radius/SKILL.md)　用实际调用和运行结果验证小改动会影响哪些使用方与隐含约定。
- [`$bro`](../bro/SKILL.md)　用更少的术语和更短的句子重新解释上一条回复，保留原意。
- [`$correct`](../correct/SKILL.md)　从过去反复出现的错误设计自动检查，验证旧错误会被挡住。
- [`$create-formal-verification-skill`](../create-formal-verification-skill/SKILL.md)　为并发、重试或状态机中的关键性质设计可复查的形式化验证技能。
- [`$create-verification-skill`](../create-verification-skill/SKILL.md)　为当前项目建立可运行的验证技能，记录启动、操作、验收和清理方法。
- [`$figure-it-out`](../figure-it-out/SKILL.md)　为现有流程未覆盖的复杂任务制定验收条件，逐步执行并记录依据。
- [`$how`](../how/SKILL.md)　从入口沿真实调用链解释子系统怎样工作，并标出关键源码位置。
- [`$in-your-own-words`](../in-your-own-words/SKILL.md)　用自己的话说清用户要达到的目标和真正要解决的问题，先校准理解。
- [`$interrogate`](../interrogate/SKILL.md)　对改动做独立审查，复跑并合并能证明的问题，只交付审查结果。
- [`$ketchup`](../ketchup/SKILL.md)　汇总本轮对话里的进展、证据和需要用户决定的事项，只读检查。
- [`$ketchup-video`](../ketchup-video/SKILL.md)　用现有截图和数据制作带字幕的简短进展视频，列明待决定事项。
- [`$maintain-formal-verification-skill`](../maintain-formal-verification-skill/SKILL.md)　核对代码变更与原有模型、证明及假设，重新验证并定位偏差。
- [`$maintain-verification-skill`](../maintain-verification-skill/SKILL.md)　对照源码与实际操作更新项目验证流程，区分文档偏差和产品问题。
- [`$make-bot-ui`](../make-bot-ui/SKILL.md)　为已获授权的 Webhook 设计带服务端转发的操作页面，先用本地模拟验证。
- [`$no-comments`](../no-comments/SKILL.md)　检查改动中的冗余注释、临时绕行和规则豁免，保留必要的约束说明。
- [`$no-prose`](../no-prose/SKILL.md)　找出规则文件中可以自动检查的要求，通过对照测试判断哪些文字有用。
- [`$recall`](../recall/SKILL.md)　从当前项目获准使用的历史和交付记录重建主题进展与待办事项。
- [`$reflect`](../reflect/SKILL.md)　从本次协作中提炼会影响后续决策的经验，并定位可改进的技能。
- [`$reframe`](../reframe/SKILL.md)　找出描述中含混的概念，借助专业术语和相近案例重新表达需求。
- [`$sharpen`](../sharpen/SKILL.md)　用专家方法、原始材料与独立验收标准改写提示词，保持任务范围。
- [`$show-me-your-work`](../show-me-your-work/SKILL.md)　给长任务维护带时间、决策、理由、证据和结果的可复核记录。
- [`$statechart`](../statechart/SKILL.md)　用 TLA+ 或 Lean 4 检查系统性质，生成 Mermaid 图和反例路径。
- [`$swarm`](../swarm/SKILL.md)　拆分互不冲突的工作，分配给可用的智能体并汇总验证结果和遗漏。
- [`$tdd`](../tdd/SKILL.md)　先让回归测试重现用户看到的错误，修复后用相同条件重新验证。
- [`$teach`](../teach/SKILL.md)　结合源码、历史和实例，逐步解释机制、设计原因和关键取舍。
- [`$technical-writing`](../technical-writing/SKILL.md)　按照读者要完成的任务撰写教程、操作指南、参考文档或设计说明。
- [`$typescript-best-practices`](../typescript-best-practices/SKILL.md)　检查 TypeScript 的类型边界、推断与复用方式，减少非法状态。
- [`$unslop`](../unslop/SKILL.md)　保留事实和作者原意，删去套话与空泛修饰，改写成自然的表达。
- [`$why`](../why/SKILL.md)　从提交和讨论还原当时的设计原因，区分直接记录和后续推断。

22 套任务流程和 24 条工程原则见 [主入口索引](../poteto-mode/SKILL.md)。原则也能单独调用，例如 `$principle-prove-it-works` 。
