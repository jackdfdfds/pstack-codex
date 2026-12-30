# pstack for Codex · 中文适配版

将 [Lauren Tan（@poteto）的 pstack](https://github.com/cursor/plugins/tree/af458a9b16b38f5777f6961c27cd628910380dfa/pstack) 适配到 Codex。保留上游 60 个技能的名称，增加 `$pstack` 中文入口。包含 22 套工作流程和 24 条工程原则，原则已计入这 60 个技能。

## [中文使用手册](USAGE.md)

第一次使用可从[三步实操](USAGE.md#第一次实操)开始，用两行样本练习复算、修复和复核。每个技能都有一条可直接发给 Codex 的指令和对应的验收方法。

| 想做什么 | 直接打开 |
| --- | --- |
| 选对技能，学会提需求 | [场景速查](USAGE.md#场景速查) · [入口与设置](USAGE.md#入口与设置) · [表达需求与理解代码](USAGE.md#表达需求与理解代码) |
| 比较设计，开发和验收 | [设计与协作](USAGE.md#设计与协作) · [开发与审查](USAGE.md#开发与审查) · [项目验证与状态图](USAGE.md#项目验证与状态图) |
| 写文档，交接或复盘 | [写作与交接](USAGE.md#写作与交接) · [沉淀工作方法](USAGE.md#沉淀工作方法) |
| 查完整用法 | [按名称直达示例](USAGE.md#按名称查用法) · [24 条工程原则](USAGE.md#全部工程原则) · [22 套工作流程](USAGE.md#全部工作流程) |
| 照着案例练习，解决使用问题 | [5 组实战配方](USAGE.md#实战配方) · [随附脚本](USAGE.md#随附脚本) · [常见问题](USAGE.md#常见问题) |

## 快速使用

安装后，在 Codex 对话中输入 `$` 选择技能。也可以直接说“用土豆姐模式”并描述要完成的工作。

~~~text
$poteto-mode 导入空文件时程序崩溃。请先复现，再修复，并用同一份输入验证。
~~~

| 需要做什么 | 在 Codex 中输入 |
| --- | --- |
| 选一个合适的技能 | `$poteto-help 我想核对一份性能报告，应该用哪个技能？` |
| 确认需求 | `$in-your-own-words 用自己的话复述我的目标，先不要写代码。` |
| 改写提示词 | `$sharpen 把“优化查询速度”改成有验收标准的任务。` |
| 检查性能数据 | `$benchmark-checklist 核对吞吐量、错误率、时间窗口和重复测量结果。` |
| 审查改动 | `$interrogate 只读审查当前分支，列出能复现的问题和证据。` |
| 消除重复错误 | `$correct 用过去的失败案例验证新增的回归检查。` |
| 比较方案 | `$arena 用同一份输入比较两种缓存方案。` |
| 并行核查 | `$swarm 分模块检查回归测试，给出一份合并后的报告。` |

更多用法见[中文指令示例](poteto-help/references/recipes.md)。想核对具体执行规则，查看[技能索引](poteto-help/SKILL.md)和[主流程定义](poteto-mode/SKILL.md)。

## 安装

把整个仓库放在 Codex 的用户技能目录下，保留技能之间的相对路径。已安装的用户无需重复克隆。这是公开仓库，也可以[下载 ZIP](https://github.com/jackdfdfds/pstack-codex/archive/refs/heads/main.zip)。

### Windows PowerShell

~~~powershell
$codexHome = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $HOME '.codex' }
$target = Join-Path $codexHome 'skills\pstack-codex'
git clone https://github.com/jackdfdfds/pstack-codex.git "$target"
~~~

### macOS 和 Linux

~~~sh
git clone https://github.com/jackdfdfds/pstack-codex.git "${CODEX_HOME:-$HOME/.codex}/skills/pstack-codex"
~~~

也可以下载仓库 ZIP，解压后将包含 `pstack.json` 的目录命名为 `pstack-codex`，放入上述 `skills` 目录。检查 `skills/pstack-codex/poteto-mode/SKILL.md` 存在。在下一轮对话输入 `$pstack`。如果列表尚未刷新，重新打开 Codex。

## 适配说明

- 入口、技能说明和工作流程使用中文，部分专业技能保留上游英文正文。`$pstack` 负责识别中文模式请求，`$setup-pstack` 可检查偏好，其余技能保留上游按需点名的方式。
- 默认继承当前模型。多智能体与独立复核取决于当前会话的工具、权限和并发额度。仅本地检查时会标明范围。
- 只读审查不改源码。提交、推送、发布、合并和外部通信按用户授权执行。
- 日志、工作树盘点和 PR 查询脚本使用 Python 3 标准库。工作树盘点需要 Git，实时 PR 查询还需已登录的 GitHub CLI。`$statechart` 的运行环境和可选工具链见[状态图说明](statechart/SKILL.md)。
- 个人偏好文件 `setup-pstack/preferences.json` 已加入 Git 忽略列表。若通过 Git 克隆，更新前先检查本地改动，再从仓库目录运行 `git pull --ff-only`。

## 来源与许可

本项目是独立的 Codex 适配版。上游为 [cursor/plugins](https://github.com/cursor/plugins/tree/af458a9b16b38f5777f6961c27cd628910380dfa/pstack) 中的 pstack 0.15.51。原作者 Lauren Tan。版本与改动范围见 [pstack.json](pstack.json)，许可见 [MIT License](LICENSE)。
