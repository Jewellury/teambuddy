# 项目工具契约

`tools/projects.py` 使用 Python 3.10+ 标准库和 Git CLI。所有写操作默认预演，显式 `--apply` 才执行；输出 UTF-8 JSON，成功退出0，失败或不完整快照退出1。帮助输出为命令说明。工具不推送、不创建托管远端、不安装依赖、不运行项目业务，不改全局 Git 配置。

## 统一入口与命令

父仓是同事首先 clone 的入口。新子项目优先外置并用 `register --path` 登记；现有 `init`／`obtain` 工具仍采用父内 `projects/<project_id>/` 默认，尚无外置目标参数，只有明确采用该布局时使用。各子仓保持独立 Git，父仓忽略其源码。既有外部项目通过 `.local/checkouts.json` 映射保留原址。父仓必须已是 Git 仓，忽略 `.local/` 和 `projects/*`，且没有跟踪这些本机状态或子源码。需要当前调用包内的 `tools/work.py` 和 `VERSION` 才可创建新项目，工作记录格式由工作工具独立维护；不会退回父仓维护源或其他checkout寻找替代版本。

以下 `PARENT`、`CHILD` 是业务目录占位符，`TOOL_ROOT` 是实际调用的锁定发布包根，例如子仓的 `.team-governance/versions/<version>`；维护源也可作为明确选择的工具版本。工具包与业务父仓不是同一概念，`--parent` 只指定登记和本机映射的数据目标。`project_id` 使用字母、数字和短横线，既有ID保留原大小写；新建项目仍只接受小写。登记和本机映射拒绝仅大小写不同的重复身份，查询须使用原登记拼写，拼写不一致返回规范ID而不创建别名；负责人 `owner` 是可核对的成员声明，不等于认证。

```text
python TOOL_ROOT/tools/projects.py inspect --path CHILD
python TOOL_ROOT/tools/projects.py init --parent PARENT --id example-app --name 示例项目 --owner member-a
python TOOL_ROOT/tools/projects.py init --parent PARENT --id example-app --name 示例项目 --owner member-a --apply
python TOOL_ROOT/tools/projects.py register --parent PARENT --record existing-project.json --path CHILD --apply
python TOOL_ROOT/tools/projects.py snapshot --parent PARENT
python TOOL_ROOT/tools/projects.py snapshot --parent PARENT --id example-app --include-content
python TOOL_ROOT/tools/projects.py obtain --parent PARENT --id example-app --apply
python TOOL_ROOT/tools/projects.py recover --parent PARENT --transaction TRANSACTION_ID --apply
```

- `inspect --path`：只读确认子仓根、HEAD、分支、状态摘要、同仓合法内部 linked worktree、未跟随链接及扫描范围。可用 `--max-entries N` 调整目录枚举上限，默认250000；超限返回失败，不把未检查部分说成已通过。只枚举目录元数据，不读业务文件。
- `init`：可额外指定 `--remote URL`、`--branch main`；默认分支main。只允许不存在的新目标，生成独立 Git、README、AGENTS、`.gitignore`、`.gitattributes`、`ai-workplace/README.md`、CURRENT、DECISIONS及`ai-workplace/project-check.json`，并调用同包工作工具生成唯一 `ai-workplace/work.json`，最后完成父登记和本机映射。检查profile引用同包版本；`.gitattributes`保留安装版本包的原始字节。生成配置不代表方法已安装或钩子已启用，入场Skill负责本机核验与接续。remote可留空；有URL仅配置origin，不连接或新建远端。目标已存在时拒绝，不按新项目覆盖；旧项目用register，未完事务用recover。
- `register`：读取一个完整项目记录与既有 Git 根；只写父登记、父级本机映射和恢复记录，绝不修改子仓。`--record` 是单项对象，不是整个PROJECTS文件。相同登记和路径可重复；同ID不同登记、不同本机路径或同目录重复ID均拒绝，交整合者审查差异。旧ID以README中的规范 `project_id:` 声明辅助核对；无声明不擅自补写。可用 `--max-entries N` 调整边界检查限额。
- `snapshot`：无 `--id` 时观察全部登记，有ID只看所选项目。每子仓只解析一次登记 `read_ref` 到自己的提交SHA，随后所有入口从该提交读取，输出blob、SHA256、大小和发现。默认不输出正文；`--include-content` 才输出已登记入口的UTF-8正文。不是远端新鲜度核验，不fetch，不以脏工作区补足提交中缺失的文件。不递归复制全部文档和历史，不以结构齐全替代内容正确或用户验收。legacy省略work时，快照在`entries.work`返回`{"path":null,"status":"not_registered"}`，在`unknowns`记录`WORK_ENTRY_NOT_REGISTERED`，汇总状态为`observed_with_unknowns`；已登记入口读取完整可退出0，但这不代表正式工作状态已知。
- `obtain`：只有显式调用并带 `--apply` 才联网clone所选项目；不会连带获取其他项目。按登记地址和ref在父级本机暂存区clone、核对、落到 `projects/id` 并写映射。没有远端地址时明确失败。已有映射则只读检查并返回 `already_mapped`，不pull或覆盖；存在未映射目标时拒绝，须先显式register核对归属。新clone不递归获取submodule。
- `recover`：无apply展示指定事务；带apply继续同一事务，不换ID重新创建。完成事务仅核对登记/映射，没有重建模板或覆盖后续成果。缺失依赖、未知改动或归属冲突仍失败并保留现场。

## 共享登记与本机映射

根 `PROJECTS.json` 遵循 `team-projects/v2`，`parent_project_id` 标识父项目，`projects` 数组中的项目ID按大小写不敏感比较保持唯一，但保存和引用时保留原拼写。记录样例：

```json
{
  "project_id": "example-app",
  "display_name": "示例项目",
  "remote_url": "",
  "read_ref": "refs/heads/main",
  "owner": "member-a",
  "entries": {
    "readme": "README.md",
    "rules": "AGENTS.md",
    "current": "ai-workplace/CURRENT.md",
    "decisions": "ai-workplace/DECISIONS.md",
    "work": "ai-workplace/work.json"
  },
  "authority": {"mode": "git", "status": "local_candidate", "branch": "refs/heads/main", "remote": null},
  "adoption": {"version": "0.1.0", "status": "pending", "exceptions": []},
  "checkout_rel": "projects/example-app"
}
```

`read_ref` 必须为完整 `refs/heads/...`、`refs/tags/...` 或40位提交SHA，不接受含糊HEAD。`checkout_rel` 固定为 `projects/<project_id>`；ETL等本机原址例外放 `.local/checkouts.json`，不把某人的绝对目录共享给其他电脑。entries可指定既有项目入口，但必须在子仓内，不能指向Git元数据或越界。`git`／`thoth`模式必须保留五个入口；`legacy`没有独立工作正文时允许省略`work`键（不用空字符串或null），其余四个入口仍须真实登记。CURRENT及设计导航不能为凑齐字段冒充工作正文。注册不重写已有入口、旧ID、ITBUG、DEC或历史任务格式。

本机映射为 `{"schema":"checkout-map/v1","paths":{"example-app":"本机绝对路径"}}`。`remote_url` 支持不含连接凭据的HTTP(S)、SSH及用于明确本机Git测试的file地址；无地址用空字符串。已有origin与登记URL不一致时拒绝，不擅自换remote。共享登记不包含token/密码。

ETL登记采用 `authority.mode=legacy`，`status=local_candidate`，entries指向原README、AGENTS、`docs/00_state/CURRENT.md`、原DECISIONS与问题台账；保持实际原项目ID和原整合责任。工具不把它改造成新工作账。项目例外与后续缺失字段策略见旧项目适配约定。

## 事务、失败与归属

创建之前先检查父仓忽略边界、登记冲突和所需工作工具。真正写入时取得父级 `.local/projects.lock`，先保存 `.local/project-operations/<transaction_id>.json`，再执行新建/clone、工作记录初始化、父登记和本机映射；最后回读两者一致才返回 `registration_complete=true`。跨文件没有声称操作系统原子事务：任何中断都保留待恢复记录，命令返回非零及 `TRANSACTION_INCOMPLETE`、原因和recover入口。注册和映射分步写入发生失败时，恢复保留其他项目已完成的登记。

新项目目标和clone暂存使用本事务归属标记；恢复不认领无标记的意外目录。文件已经被改成非模板内容时报告冲突，不覆盖。clone的暂存放 `.local/project-clones/`，限制Windows Git自身的仓根长度；本工具文件系统读写使用Windows扩展路径，原子写临时文件和pack文件超过传统260字符限制也可处理，不修改系统长路径策略。Git、共享登记和可读输出仍使用普通路径。未完成clone或Git元数据损坏无法继续时，保留明确位置，由整合者先核对归属和修复，不通过自动删除未知目录重来。

错误回执带当前stage；IO失败的cause_details包含原因、异常类型、errno/winerror及相关文件路径。事务记录保留历次attempt_errors，恢复失败不会只留下笼统IO_ERROR；强制终止没有返回回执时，可从本机project-operations目录查找pending/needs_attention事务。文件不存在、权限错误或更深的Git限制都不得被当作初始化成功。

父级锁只约束遵守协议的本地工具，不能排除其他编辑器或不同电脑的操作。同checkout仍须单一整合写端。进程被强制终止留下锁时，先核对没有原写入端，再由整合者处理该明确锁文件；工具不会自动抢锁。事务日志是恢复依据，不是另一本正式任务账。

工作工具调用契约：

```text
python TOOL_ROOT/tools/work.py init --file CHILD/ai-workplace/work.json --project-id ID --owner MEMBER --apply
```

有远端时另传 `--remote URL --ref refs/heads/BRANCH`。work.py固定来自当前projects.py的同目录，adoption.version固定读取同包VERSION，不能用业务父仓较新的源文件替代。缺少同包依赖时在创建子仓前失败。本工具不复制工作记录schema；工作工具失败则创建事务保持未完成。

## 证据、完成与回退边界

`registration_complete=true` 只证明本机新建/登记/映射闭环；结果始终标 `shared_verified=false`。工具不自动add、commit或push。新仓最初没有提交，snapshot会明确报REF_UNAVAILABLE；由整合者审查并提交必要成果后，再做固定提交回读。团队共享还需指定远端分支真实核验，本机完成不因此搁置。安装、方法采用、业务验收各自另验，不由目录存在冒充。

内部linked worktree按Git登记和common-dir核对后保留且不遍历；未知下级`.git`拒绝。依赖/忽略目录不是通用免检区，避免藏在node_modules或缓存中的未知仓被吸收；普通链接不跟随，并在报告标明范围。入口快照只接受普通文件blob，拒绝符号链接和submodule入口。

撤销时由整合者对明确归属的父登记/治理改动形成修正；未知文件、已有业务代码、现场和历史不删除，不执行reset/clean。恢复冲突须先解释现状，不删除工作树来通过工具检查。工具没有“自动移入ETL”“一键清场”或隐式迁移命令。

## 验证范围

运行 `python -m unittest discover -s tests -p test_projects.py -v`。测试使用隔离合成Git仓、真实同包work工具、本机file远端，不使用ETL或业务服务；验证旧ID大小写保留及冲突拒绝、legacy缺work的明确未知、初始化profile与包字节规则、新仓父登记闭环、失败恢复、不覆盖用户修改、两个合法内部工作树、未知嵌套仓、独立提交读取、提交缺件及链接拒绝、单项目显式clone和Windows UTF-8输出。额外覆盖比曾失败的集成目录更长的路径、超过260字符的真实原子文件读写、安装包与父源版本不同及包缺依赖不回退。临时目录在测试checkout内，清理前校验归属，以Windows扩展路径处理长文件和Git只读pack，不忽略清理失败。独立开发checkout没有work工具时，测试可显式通过TEAM_PROJECTS_WORK_TOOL指定真实测试依赖；产品代码没有此跨checkout回退。

未据此验证Gitee可用性、用户真实凭据、团队正式共享、生产运行或所有客户端的Skill发现能力。
