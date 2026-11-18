---
name: method-release
description: 将共同规范或 Skill 的已验证改动形成自包含版本并验证安装、采用、升级或回退；维护者发布时同步检查26号阅读副本，不把安装成功当成实际采用。
---

# 规范与 Skill 发布、升级、回退

依[版本与接续规范](../../norms/08_方法发布与运行接续.md)及[发布与恢复契约](../../contracts/methods.md)确认维护源、候选差异、验证证据、兼容范围和项目例外。`TOOL_ROOT` 为当前版本包根；下面的父仓、源仓、发布目录及安装目标必须分别指向真实对象，不能因当前目录在包里就修改包自身。

维护者修改正文只能回父级维护源；26号正文则只回研究源。发布前由有源访问条件的维护者执行单向同步及检查：

```text
python "<TOOL_ROOT>/tools/sync_design.py" sync --source-root "<研究源仓>" --target-root "<父仓>"
python "<TOOL_ROOT>/tools/sync_design.py" check --source-root "<研究源仓>" --target-root "<父仓>"
```

检查阅读副本、本地引用闭包和来源版本；目标有人工改动时停止覆盖并处理归属，源更新后必须重新同步。普通采用者不需要取得研究仓；源暂不可达时可继续使用原已验证包，但不能把未核验同步写成新发布已检查。

按实际动作调用：

```text
python "<TOOL_ROOT>/tools/methods.py" build --root "<父仓>" --output "<候选发布目录>"
python "<TOOL_ROOT>/tools/methods.py" verify --package "<发布包>"
python "<TOOL_ROOT>/tools/methods.py" install --package "<发布包>" --target "<实际采用项目>"
python "<TOOL_ROOT>/tools/methods.py" rollback --target "<实际采用项目>" --version "<保留版本>"
```

发布清单须含两主六共用、十 Skill、其工具与引用依赖、来源版本和摘要。检查实际包，不借维护者本机额外文件。安装发现入口及版本包后，在拟采用客户端实际完成发现、调用、写回和读回；未验产品明确标未验证。

升级或回退前，先核对本轮修改并以旧采用版本完成旧轮交付检查，保存原回执。随后切换方法采用及profile中的expected_version；配置改变不能直接用--renew绕过profile漂移，须由整合者核对已关闭旧轮、保留其回执并记录迁移，再以新配置进入。不要用升级掩盖未归属修改。已有本地hook读取采用版本，无须例行重装；按[入场流程](../team-onboard/SKILL.md)预演核验。

同次写回发布、安装、采用或回退记录及项目例外；这些状态分别核实。未知本地改动、依赖缺件或验证失败不覆盖，保留旧版本和接续责任。半安装或半同步留下恢复记录时，按契约核实写入端与前后SHA，再分别使用methods.py的recover或sync_design.py的resume；不反复重跑install/sync。回退要检查项目例外与在途任务，保留旧执行依据及反馈。方法发布不自动授权外部推送或通知团队。
