# 子项目的更新发现与写回提醒

方法包包含程序，**每个参与者的本地 checkout 还需配置和验证触发**。不需要安装 Thoth 工程。监测核心在父仓 `tools/coordination/` 维护，随不可变方法版本发布；Thoth 的同名 npm 入口使用从该版本导出的生成副本，保留自己的 `.agent-os` 原账。

运行需要 Python 3.10+、Git 和明确可用的 Node 20+（目前实际验证 Node 24）。没有 Node 时报告缺少运行环境，不静默安装，不把其他 Python 检查工具一并判为不可用。`TOOL_ROOT` 是已采用版本包，`PROJECT_ROOT` 是实际子仓根。

## 首次 clone、初始化或换机

先安装并验证方法包。按项目真实记录确定远端、共享分支、工作账及少量关键入口，不能把示例文件名强加给旧仓。新仓先有初始提交和配置好的 remote；缺少时标记待配置，不凭空假设已共享。`.local/` 必须被忽略。

```text
python TOOL_ROOT/tools/coordination.py --repo PROJECT_ROOT setup --node NODE_EXE --remote origin --branch main --ledger ai-workplace/work.json --path ai-workplace/CURRENT.md
```

默认只预演。核对范围后加 `--apply`，在该仓忽略区保存配置与本机 Node 路径；不复制别人的 `.local`。配置已匹配则复用，范围或远端身份变化须明确核对，不覆盖旧回执。注册的是获准关键文件，不扫描所有子仓、所有分支或业务正文。

```text
python TOOL_ROOT/tools/coordination.py --repo PROJECT_ROOT status
python TOOL_ROOT/tools/coordination.py --repo PROJECT_ROOT run check
python TOOL_ROOT/tools/coordination.py --repo PROJECT_ROOT hooks
```

`hooks` 预演 Codex 定义；在已有本机接入授权内加 `--apply`，保留其他 handlers，仅增改登记属于本工具的项。机器路径只留本机，安装器将 `/.codex/hooks.json` 加入本仓 `.git/info/exclude`；已被跟踪的文件、改动过的本工具项、linked worktree 不强覆盖。安装后仍须在实际客户端审阅并信任定义，再实测一次会话事件。**文件存在不等于客户端启用，事件返回不等于 AI 读懂。** 0.4.1的客户端入口每次先核验当前采用包，再选择运行时；回退到不含监测的旧包时返回不可用，不继续运行残留的旧脚本。方法升级后重新 `status`／`hooks` 预演；新路径需客户端重新审阅，旧方法版本保留用于回退。安装中断若文件已写但回执未写，工具拒绝接管无归属的相同项；人工核对文件与预演后处理，不能删除整个 hooks 文件。

已验证的适配事件为 `SessionStart`、`UserPromptSubmit`、`PostToolUse`、`Stop` 的程序输入输出；真实客户端加载／投递另验。WorkBuddy 或其他客户端可调用同一 `run check`，尚无已验证触发器时由开工／阶段收尾 Skill 调用，明确这是工作流程约定，不能宣称有后台自动监控。客户端停止时不会被此工具唤醒。

需要 Codex 同时发现 Thoth 未处理回应时，在本机批准并创建[连接配置](thoth-updates.md)，用该配置作为会话模板。先预演，在已有接入授权内使用下列命令应用。

```text
python TOOL_ROOT/tools/coordination.py --repo PROJECT_ROOT hooks --project-id PROJECT_ID --thoth-context CONTEXT_ID --apply
```

Git 事件沿原检查。`SessionStart` 和 `UserPromptSubmit` 通过实际 checkout 和会话 ID 核验后，在有限预算内追加同一收件程序核实的待处理定位。每个会话有自己的游标，可沿返回的上下文继续处理。需要把某项工作跨会话接续时，在开工／收尾明确使用它原先的工作上下文。缺少可信会话或鉴权失败时显示恢复入口。仅启用 Git 的 checkout 沿原事件行为；用 `hooks --disable-thoth --apply` 可移除本机 Thoth 事件绑定并保留已经接收的定位。定义读回后仍需实际客户端审阅信任并实测。

## 工作时怎么用

开工、接手和阶段收尾运行 `run check`。程序查询登记远端，取得固定 Git 对象，比较登记文件；**不切分支、不 pull、不 merge，也不动工作区、暂存区和 tracking ref**。分支进展可以在代码合并前读取。返回 `unavailable` 就是新鲜度未知，不能说“没有更新”。网络或权限恢复后沿同一本机状态重试。

发现变化后，按返回事件 ID 执行 `run read ID`，读取固定版本的差异。AI 将新安排、要求或结果写回对应原记录，再按事件处理：

```text
python TOOL_ROOT/tools/coordination.py --repo PROJECT_ROOT run resolve ID unchanged REASON
python TOOL_ROOT/tools/coordination.py --repo PROJECT_ROOT run resolve ID deferred REASON
python TOOL_ROOT/tools/coordination.py --repo PROJECT_ROOT run resolve ID recorded REASON FULL_COMMIT
```

`recorded` 会查提交是否可达、原工作账是否与共享版本一致；失败保持未共享／待核对，不以提交成功替代发布。输入只保存指纹和定位，不保存聊天正文；未捕获的线下沟通、检查之间发生又被撤销的变化仍在覆盖范围之外。AI 判断语义，程序只保证可观测步骤和缺口，不自动产生业务决定。

## 与既有检查和 Thoth 的关系

- `project_check.py` 检查项目入口、文件与交付；本地 Git pre-commit hook 在提交时调用它。
- 本工具发现远端登记记录变化并保留输入／写回／发布处置，触发依赖当前机器及客户端。
- Thoth 的既有源读取器把已发布版本更新到页面。本工具不会推进云端服务版本；页面新鲜度需要独立读回。

团队父仓也可配置自己的获准登记记录，依正常巡检协调跨项目问题。子项目的状态仍回自己的原账；跨项目关系仍回父仓唯一记录。以上工具均不授予项目访问权限，不创建第二套工作台账。

## 原生工程的运行时副本

`coordination_export.py --package PACKAGE --output NEW_VERSION_DIR` 从完整、已核验的方法包导出固定三个运行时文件及摘要。消费者固定版本，测试后升级；生成文件不手改，问题回父仓维护源修正。导出不安装 Skill、不改变原生工程的工作账或权限。核心来自 Thoth TD-079 的既有实现，保留 `AGPL-3.0-or-later` 授权及 LICENSE。
