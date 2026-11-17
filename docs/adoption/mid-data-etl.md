# mid-data-etl：只读登记与待采用差异

外层ETL已登记为首个子项目，原址、独立历史、原状态与业务入口保持不变。本次不写ETL，原整合会话正在开发。登记负责人`etl-integrator`表示原整合责任角色，真人映射待补，不冒称已认证。

## 实际边界核查

外层观察提交为`1e926a8813a74f291eed322ea3490232dea1cc81`，分支`feature/integration-testing`，origin与PROJECTS一致。父级快照只从这一提交读取五个登记入口，不用脏工作区补齐，不运行ETL业务。

严格工具检查遇到未知嵌套独立仓后按约定拒绝；主会话与独立Agent只读核对下列Git元数据后，以明确例外人工登记外层项目。没有修改工具以跳过所有.git，也没有把独立clone伪装成worktree或宣称严格register通过。停止点以外并未完成全树自动边界审查，本次仅纳管列出的外层入口。

| 原整合端保留的工作副本 | 观察与处理 |
|---|---|
| `mid-data-console/.fof-local/desktop-fix-integration` | 同仓Git登记的linked worktree，保留 |
| `mid-data-console/.fof-local/desktop-review-195a61b` | 同仓Git登记的linked worktree，保留 |
| `mid-data-console/.fof-local/perf-push/PERF-PUSH-01-clone` | 独立common-dir；同origin、feature/script-performance；HEAD `05721d51023e10f2b63bcbb3fa3d80a511085e15`；1条已跟踪修改、7条未跟踪记录；排除 |
| `mid-data-console/.fof-local/perf-push/PERF-SCOPE-01-clone` | 独立common-dir；同origin、feature/script-performance；HEAD `a698e237be0e7f1cb09357c42b02aa94bbb7c887`；观察时干净；排除 |

两个clone含历史接包、诊断与验证工作，外层Git忽略该区域。SCOPE当前提交不在外层本机对象库，远端保存情况未知，不能把它们当成可删除的临时目录。这里只观察Git元数据，不读其业务正文、不递归登记、不搬迁、不清理；观察SHA不是永不变化的断言，其他未知路径不自动豁免。

## 原整合端可审阅的最小采用改动

以下是待应用内容，不表示已经写进ETL。由原整合端在自己的有效授权与写入窗口执行，保留当时新增规则和未提交工作。先核对父仓版本和原项目约束，按`team-onboard`验证并安装父仓已发布包到ETL；原生发现与实际调用再验，父登记采用版本随后更新。

**AGENTS.md追加治理入口：**

```markdown
## 团队方法接入

本项目在teambuddy父仓（稳定项目ID：team-governance）登记，代码和Git历史继续独立。共同方法按本项目安装的锁定版本使用，项目具体约束和有效授权优先。原docs/00_state/CURRENT.md仍是唯一实时状态入口，原DECISIONS和问题台账继续维护；不另建ai-workplace/work.json或第二CURRENT。

新增AI过程材料按需要进入ai-workplace，稳定工程说明仍按用途保存；旧材料不批量迁移。方法安装、实际采用与团队共享分别核验，例外由父登记引用。
```

**新增ai-workplace/README.md：**

```markdown
# AI过程材料入口

接续仍读[当前状态](../docs/00_state/CURRENT.md)、[决定](../docs/00_state/DECISIONS.md)和[问题台账](../docs/01_logs/联调测试/问题台账.json)。这里仅放以后确需保存的AI过程材料，不维护第二份实时状态。无新认识不建复盘文档；必要证据按用途纳入版本。
```

验证只涉及新入口链接、原CURRENT唯一性、安装包完整性与一次低影响方法调用，无须为治理入口变更运行ETL业务全套。未完成上述动作前保持`registered_readonly_manual_exception`，不能写成ETL已采用十Skill。首次严格register仍会拒绝现场嵌套独立仓；现场整理或未来显式排除机制须由原整合端另行审查，不能为通过工具而删工作副本。
