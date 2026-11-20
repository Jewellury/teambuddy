# 本地提交触发契约

`tools/project_hook.py` 把已采用方法版本的 `project_check.py gate` 接到普通 `git commit` 的 `pre-commit`。人或 AI 完成进入、工作和收口后，先以实际暂存内容运行 `save --delivery index`；提交时由 Git 自动复核该回执，缺少成功回执或内容已经变化就拒绝提交。hook 本身只检查，不进入、修复、暂存、提交或接管既有修改。

这是一项显式的本地采用动作。安装成功不表示团队所有机器均已启用；克隆仓库不会复制 `.git` 下的配置和 hook。只在已授权的项目安装；register和methods install命令本身不启用hook。初始化与成员入场Skill在同次工作中另行预演、安装及核验，不把登记授权扩大为改动旧仓的权限。

接入时机：新项目初始化；首次clone／换机／首次进入已有项目；work-resume在可写项目接续时兜底核验。`already_installed`直接复用，不重复安装或要求人确认。单纯git clone没有提醒能力，尚未经过入场的人工提交也可能漏检；实际触发能力与Skill调用分别验收。

## 命令与输出

```text
python TOOL_ROOT/tools/project_hook.py install --repo ROOT --profile REL [--python ABSOLUTE_EXE] [--apply] [--expect-baseline SHA256] [--format json|text]
```

- `ROOT` 必须是项目 Git 根目录；`REL` 是项目内 profile 的相对路径，使用 `/`。
- 默认只预演，返回 `preview`、将修改的项目、本机解释器、方法版本和 `baseline`；不创建文件、目录或修改 Git 配置。
- `--apply` 才执行安装。每次写入前都重新核对本次预演基线；可用 `--expect-baseline` 同时约束先前单独预演的结果。基线变化时重新查看预演，不静默覆盖。
- `--python` 必须是现存 Python 可执行文件的绝对路径，工具实际探测 Python 3.10 及以上，与方法包最低版本一致。省略时使用运行安装器的 `sys.executable`，不猜测 PATH 中的 `python`。Windows 建议使用当前已经验证可运行的解释器启动安装器或显式传入它。
- 默认输出 JSON，`--format text` 供人阅读。返回码 `0` 表示预演完成、安装完成或已经安装；返回码 `2` 表示配置、校验或安装失败。`installed` 与 `already_installed` 都经过读回核验；后者不改文件和配置。

## 安装位置与冲突

固定脚本写入 `.git/hooks/pre-commit`；本机解释器保存在 Git **local** 配置 `teamGovernance.python`，profile 相对路径保存在 `teamGovernance.profile`。不修改全局 Git 配置，不将个人盘符写入共享项目文件。保留其他种类的 hooks。

以下情况拒绝安装，并报告具体冲突：

- 任意生效配置层有 `core.hooksPath`，包括已有空值；不自行改道或取消用户配置。
- 已有 `pre-commit` 不是本工具逐字节一致的固定脚本。只有注释标记相同也不算自有文件。
- `.git`、hooks 目录、hook、配置、采用文件、profile 或包内路径使用符号链接或 Windows reparse point，或路径越界。
- linked worktree、外置 Git 目录、主工作树还有其他已登记 worktree。hooks 可能共享，需先由整合者处理工作树安排；工具不删除或摘除 worktree。
- 残留未知本地配置、其他安装写端锁或尚未核对的失败安装状态。

本工具不提供通用 hook 合并、升级旧脚本或删除用户 hook 的功能。已有其他 pre-commit 管理器的项目，需另行设计明确集成，不能靠本工具覆盖。

## 每次提交怎样选择和检查版本

hook 先读取本地解释器和 profile，再运行固定的标准库 Python 引导代码。引导代码从 `.team-governance/adoption.json` 读取 `version`，仅接受方法包的版本格式和 `.team-governance/versions/<version>` 路径。它核对采用记录中的发布清单摘要、清单 schema/version、`VERSION`、清单所列每个文件摘要，以及缺失/额外文件和链接；校验不通过则停止，不执行包中代码。

校验成功后只调用：

```text
SELECTED_PYTHON -B TOOL_ROOT/tools/project_check.py gate --repo ROOT --profile REL --format text
```

参数以参数列表传递，不接收任意 shell 片段。Python 引导使用 `-I -B`；调用 checker 时去掉 `PYTHONPATH`、`PYTHONHOME` 并关闭字节码写入，避免核验过程产生包内 `__pycache__`。gate 返回码原样阻断或放行 Git。升级或回退采用版本后，下一次提交自动选择该版本；新版本缺少 checker 或旧回执不能匹配时拒绝提交。

gate 的回执、输入和索引判断属于 `project_check.py` 的契约。hook 不制造成功回执，也不改变 gate 的要求。普通提交通过后仍按保存流程核对实际提交；hook 放行本身不表示最终交付已完成。

## 中断与恢复边界

安装使用带本次随机 token 的 `.git/team-governance-hook.lock` 防止本工具并发写入，写入前创建 `.git/team-governance-hook-install.json` 保存预演基线与预期脚本摘要；配置和脚本读回成功后删除本次状态文件。预演、重复安装及提交均拒绝其他安装写端锁；安装器只识别并清理自己持有的锁。异常时保留 `incomplete` 状态与错误，下一次安装和提交拒绝继续，避免把部分配置当成功。

整合者先核对错误、锁的写端、本地配置以及 hook 实际内容，再决定恢复；不要直接重复 `--apply`。若确认只有本次部分写入，可按状态记录恢复原配置、保留并核对 hook，再清理本次状态文件重新预演。工具不会自动回退未知更改，也不为了继续安装删除用户文件。

## 已验证范围与限制

`tests/test_project_hook.py` 使用临时合成发布包和可控 gate stub，实际执行普通 `git commit`，验证缺回执拒绝、同版本 save 后放行、暂存/profile 变化拒绝、采用版本变化和包摘要错误拒绝；另验证预演无写入、重复安装不变、既有 hook/config 保留、worktree 冲突和安装中断。

这些测试证明 Git 触发和调用边界；真实 checker 的回执语义还需其自身测试及整合验证。Windows 的可执行属性与 POSIX 不同，安装器不依赖 Python 暴露的 POSIX 位，实际 Git for Windows 提交测试验证 shebang hook 被执行。Windows junction 另有 hooks 目录与运行时包路径实物反例；符号链接创建权限不足的机器会跳过对应实物测试，并在测试结果中显示。

本地 hook 是防止遗漏的工作触发点，不是防篡改或服务器权限边界。`git commit --no-verify`、另设 `core.hooksPath`、删除本地 hook 或直接构造 Git 对象能够绕过；本工具不声称禁止这些操作，也不替代服务端验收。验收时应分别记录方法包已采用、hook 已安装、真实 gate 已验证和实际交付版本。
