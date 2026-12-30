# pstack for Codex · 中文适配版

将 [Lauren Tan（@poteto）的 pstack](https://github.com/cursor/plugins/tree/af458a9b16b38f5777f6961c27cd628910380dfa/pstack) 适配到 Codex。保留上游 60 个技能的名称，增加 `$pstack` 中文入口。包含 22 套工作流程和 24 条工程原则，原则已计入这 60 个技能。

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

更多示例见[中文任务示例](poteto-help/references/recipes.md)。[技能索引](poteto-help/SKILL.md)和[工作流程与工程原则](poteto-mode/SKILL.md)列出了可直接读取的文件。

## 安装

把整个仓库放在 Codex 的用户技能目录下，保留技能之间的相对路径。已安装的用户无需重复克隆。私有仓库需要先在 Git 中登录有读取权限的 GitHub 账号。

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
