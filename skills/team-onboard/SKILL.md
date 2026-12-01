---
name: team-onboard
description: 为新成员、换机或更换 Agent 客户端建立团队方法与参与项目的工作入口，核实发现、调用和写回能力；不批量拉取全部业务仓。
---

# 成员与工具入场

先从已 clone 的父仓读取登记与方法版本，再读[身份责任](../../norms/03_身份责任与交接.md)和[发现及版本约定](../../norms/08_方法发布与运行接续.md)。所需信息是实际成员、当前角色、客户端及版本、本次参与项目和已有权限，能从当前任务查明的不要重问。

1. 只处理参与项目。检查 `.local/checkouts.json` 的本机映射，已有 checkout 保留原址。没有 checkout 时按[项目契约](../../contracts/projects.md)预演 `obtain --parent "<父仓>" --id "<ID>" --path "<外置绝对目录>"`，在授权内加 `--apply`。只读参考沿原登记入口阅读，保持取得的仓原样，不需要安装写入门禁。
2. 核对登记入口、写入责任和采用版本；纳管登记本身不授予旧仓安装权限。安装先验证包，再向当前需要发现方法且本次可写的父仓或子仓安装：

```text
python "<TOOL_ROOT>/tools/methods.py" verify --package "<发布包>"
python "<TOOL_ROOT>/tools/methods.py" install --package "<发布包>" --target "<实际项目>"
```

3. 安装位置与业务操作位置分开。独立子仓要有自己的发现入口；保留完整版本包的相对依赖。Codex 使用安装器生成的入口后仍要实测；WorkBuddy／Claude 未实测前显式读取版本包中的 `SKILL.md`。
4. 新建项目、首次clone、换机或首次接手旧仓时，按[本地触发契约](../../contracts/project-hook.md)检查这个checkout的hook。先确认已采用方法、Python和项目profile；旧仓没有profile时，按真实入口准备最小配置，缺失工作账不伪造。只读参与不安装。

```text
python "<TOOL_ROOT>/tools/project_hook.py" install --repo "<实际项目>" --profile "<项目内profile>"
```

返回`already_installed`就复用，不反复询问；返回`preview`时，在本次已授权的初始化／开发接入范围内加`--apply --expect-baseline <预演baseline>`，再读回核验。既有未知hook、hooksPath或共享worktree冲突保持原样，记录未接入和明确处理者，继续不受影响的工作。升级方法版本会由现有hook读取新采用记录，无须例行重装；更换Python或profile须重新核验，不能强覆盖配置。

5. 按[远端记录发现契约](../../contracts/coordination.md)给这个 checkout 配置登记远端、共享分支与原工作账。新仓尚无提交或远端时保留待配置。用已安装包内的 `coordination.py setup` 预演并在接入授权内应用，随后在开工／收尾用 `project_check enter/save --observe-remote` 验证。需要接收 Thoth 批注时，在[本机工作上下文](../../contracts/thoth-updates.md)配置连接，凭据由进程私密注入，同一检查入口传 `--thoth-context ID`。已获准接入 Codex 事件时，可给 `coordination.py hooks` 明确传 `--project-id` 和 `--thoth-context` 作为会话模板；先预演，安装后在真实客户端验证信任与投递。WorkBuddy 沿开工／收尾显式调用，记录实际验过的触发。

6. 用获准的合成或低影响任务实际检查“发现 → 读取正式入口 → 调用方法 → 写回 → 读回”。不以目录存在宣布所有客户端兼容。

写回成员关联、本机映射、采用版本和本客户端实际验证结果；共享材料不含私人绝对路径或凭据。共享账号不替代成员声明，工位不充当认证。若连接、权限或工具缺失，保留具体未完成项、责任和可继续范围，不能将未知客户端标为通过，也不改个人全局配置。
