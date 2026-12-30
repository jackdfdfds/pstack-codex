---
name: setup-pstack
description: 检查或配置 pstack 可用的角色、模型偏好和验证方式，仅用于设置本套工具。
license: MIT
metadata:
  source: cursor/plugins/pstack
  version: 0.15.51
  adapter: codex-zh
---

# 设置 pstack 的执行偏好

仅在用户想检查或配置 pstack 时使用。安装后默认继承当前会话，不要求初始化。先读 [分工规则](../poteto-mode/references/roles.md)。
1. 列出现有偏好和真实可用的委派能力。可用时读取当前提供的模型清单和推理档位。缺少清单就说明仅能确认继承当前模型。没有授权不试调用多个模型。
2. 区分用户想咨询、临时选择和持久化。可以按研究、实现、评审和验证分别指定角色。向用户说明实际支持的选项和成本取舍。缺少指定型号时告知限制，不改默认提供商。
3. 用户要求保存偏好时，只编辑技能根下 `setup-pstack/preferences.json`。允许字段是 `roles`、`max_workers`、`review`。例如 `{"roles":{"implementation":"inherit","review":"inherit"},"max_workers":2,"review":"when-requested"}`。模型值为 inherit 或用户指定且环境支持的模型名，角色键限 investigation、implementation、review、verification。max_workers 取正整数，受本机可用槽位限制，review 可选 when-requested 或 local。保留不涉及的设置。先读取现有文件，格式错误时不覆盖。
4. 解析回读，说明保存位置、生效条件和未满足的偏好。不编辑 Codex 全局配置、规则文件、授权或项目设置。偏好只用于已允许的委派，当前会话限制和用户本次要求优先。
