# 共同工作记录与动作工具

`tools/work.py` 使用 Python 3.10+ 标准库和 Git CLI。一个项目只登记一个工作入口；新项目默认 `ai-workplace/work.json`。同一文件承载要求、决定、执行、交接、成果、检查、验收、反馈和操作回执。CURRENT 及父级总览引用它，不复制另一套状态。旧项目先按[旧项目适配](旧项目适配.md)登记原入口，不自动建立平行工作账。

工具写入全部是 **`local_candidate` 本地候选**。没有远端、用户尚未手工推送、或远端暂不可达时，可以完整开展本地建设与演练，不能把它写成团队已共享。工具不会 commit、push、启动执行器、发送通知或访问业务系统。只有 `verify-shared` 显式读取登记的远端分支；测试使用合成本地 bare 仓。

## 命令与最小样例

以下 `python` 指项目可用的 Python；路径含空格时按所用 shell 加引号。JSON 文件为 UTF-8，可含中文；CLI 标准输出为可直接解析的 JSON，非 ASCII 字符使用 JSON 转义，避免 Windows 控制台编码丢失。错误返回非零状态和 `error.code/message`；帮助输出例外。

```text
python tools/work.py init --file ai-workplace/work.json --project-id sample --owner alice
python tools/work.py init --file ai-workplace/work.json --project-id sample --owner alice --apply
python tools/work.py apply --file ai-workplace/work.json --operation .local/create-work.json
python tools/work.py apply --file ai-workplace/work.json --operation .local/create-work.json --apply
python tools/work.py query --file ai-workplace/work.json
python tools/work.py query --file ai-workplace/work.json --work-id W-1
python tools/work.py query --file ai-workplace/work.json --operation-id create-W-1
python tools/work.py verify-shared --file ai-workplace/work.json --repo . --operation-id create-W-1
```

`init`、`apply` 缺少 `--apply` 时仅预演，不写文件。`init` 可同时带 `--remote URL --ref refs/heads/BRANCH`；必须成对出现，使用仓库 URL 或绝对本地合成仓路径，不用 `origin` 别名。无远端配置也可初始化本地候选。已存在的同项目、同负责人、同配置初始化返回 `already_initialized`，不覆盖内容；不同配置拒绝。后续登记远端由整合者核对项目登记并审查修改 `authority.remote/ref`，不通过再次初始化覆盖工作历史。

`.local/create-work.json` 的完整例子：

```json
{
  "operation_id": "create-W-1",
  "expected_revision": 0,
  "action": "create",
  "work_id": "W-1",
  "actor": {"member_id": "alice", "kind": "ai", "tool": "Codex", "run_id": "session-1-turn-1"},
  "authorization_ref": "conversation:用户要求整理接口说明",
  "payload": {"title": "整理接口说明", "owner": "alice", "requirement": "列明接口、示例及未覆盖事项"}
}
```

`authorization_ref` 指向本动作已有的用户安排、有效决定或授权，不能填成“调用了 Skill 所以有权限”。`actor.member_id` 是本动作所代表成员的声明，`kind` 为 `human/ai`，`tool/run_id` 标明真实工具及运行。它用于归因，**不是身份认证**；不建立重型权限矩阵，不声称防止恶意伪造。执行、交接发起、结果提交等动作核对当前执行者；承接/退回核对指定接手人。审查、合并、联调、验收可以由不同成员承担，各自保存归因及授权依据。

## 动作与字段

每项动作均含上述公共字段。`expected_revision` 是整个项目工作账的业务并发修订号；任何成功新动作加一。`payload.requirement_revision` 是单项工作的有效要求版本；仅 `change` 增加它，交接不增加它。新动作前先 `query`，不要猜修订号。

| action | payload 必填及含义 |
|---|---|
| `create` | `title, owner, requirement`；可选 `next_action`。创建 R1、状态 ready |
| `start` | `requirement_revision, context_ref`；当前执行者记录开工/新运行依据，进入 running |
| `decision` | `text`；`kind=decision/suggestion`，默认 decision。记录取舍本身不改要求 |
| `change` | `requirement_revision, requirement, impact, decision_id`；须引用当前要求下的正式 decision，suggestion 不可生效。保存 R2 等新版本；既有执行/交付进入 needs_rework，暂停保持暂停 |
| `handoff` | `to, context_ref, next_action`；当前执行者指定下一位。同一工作最多一项 offered；提出后原执行者仍负责 |
| `accept_handoff` | `handoff_id, requirement_revision`；指定接手者承接，责任才转移。交接后要求已变则拒绝，先退回并整理更新交接 |
| `return_handoff` | `handoff_id, reason`；指定接手者退回，原执行者继续负责；原执行者可以重新发起 |
| `result` | `requirement_revision, summary, evidence`；当前执行者提交具体成果版本，进入 submitted；必须已经开工 |
| `check` | `result_id, stage, outcome, reason`；stage 为 review/merge/integration；outcome 为 passed/failed/not_applicable。通过或失败都须 `evidence`；不适用须具体理由。失败另需 `next_action`，工作回到 needs_rework，由当前执行者承担返工 |
| `accept` | `requirement_revision, result_id, summary, evidence`；成果要求版本必须等于当前版本，且该成果的 review/merge/integration 各有通过或说明不适用。进入 accepted |
| `feedback` | `text, evidence, next_owner, next_action`；保存试用/后续反馈及接续责任，不能仅留没人处理的建议 |
| `pause` | `reason`；当前执行者记录工作安排暂停，不表示工具已停止本机进程 |
| `resume` | `requirement_revision, context_ref`；当前执行者从 paused 恢复，取消待确认时拒绝 |
| `cancel_request` | `reason`；记录 cancellation=requested，保留原工作状态，不声称执行已停止 |
| `confirm_stopped` | `evidence`；当前执行者提供停止证据，才记录 confirmed_stopped/cancelled；工具不自行杀进程，也不独立验证证据内容 |
| `archive` | `summary, evidence`；仅 accepted 或 confirmed_stopped/cancelled 可归档；归档只读，后续工作新建关联事项 |

`evidence` 是至少一个非空引用的数组，应指向可复核提交、产物和检查记录，不把一句“测试通过”当证据。工具检验引用存在于记录中，不替代阅读真实产物、运行检查或验收人的判断。纯研究/文档工作可以说明工程合并或联调不适用，不机械要求运行无关测试。

交接例子：动作 `handoff` 的 `operation_id=handoff-W-1-to-bob`，`payload={"to":"bob","context_ref":"ai-workplace/交接说明.md","next_action":"检查接口示例"}`。小王的 AI 使用成员声明 `member_id=bob`，读当前修订，提交 `accept_handoff`，`payload={"handoff_id":"handoff-W-1-to-bob","requirement_revision":1}`。人说“交给小王”“我来接着做”即可作为自然动作依据，不再另造签收表。

验收拒绝通过失败的 review/check 保存理由、证据和返工动作；重新提交一个结果，再记录相应检查。要求变更后的旧结果不会因为传入新 `requirement_revision` 就变成新成果；旧结果本身绑定的要求版本也会核对。旧证据可否复用须由执行者重新判断，并在新成果记录中说明。

## 并发、重试与正式共享

工具在同一文件旁使用排他 `.lock`，在锁内重读、检查修订并原子替换文件。临时文件与原文件同目录；不会自动抢占疑似遗留锁。每次写入与共享核验都会重放全部操作历史，拒绝与历史不一致的手改状态或拼接出两次成功承接的 Git 文本合并。初期工作账规模较小，采用全量重放保持实现可检查，不另建服务或数据库。

- 已记录的同 `operation_id`、同完整内容重试返回原回执，不重复生效；同号异内容返回 `operation_conflict`。对象键顺序不影响内容指纹。
- 过期 `expected_revision` 返回 `revision_conflict`。先查当前状态，重新判断该动作还应不应该发生；若形成新决定，使用新操作号并引用原候选，不修改已生效操作。
- 本地没有操作返回 `not_found_locally`，不是“远端未发生”。结果未知先以原号 `verify-shared`；远端不可达时保留原候选、责任人和查询待办，不能换号盲目重做。
- 两个进程同时承接最多一个写入成功；不同 checkout 的候选各自可写，但正式分支只由登记整合者串行处理。整合者在最新共享版本重放候选；非 fast-forward 或记录变化后重查业务条件，不能只解文本冲突。工具不自动合入、推送或仲裁人与人争议。
- `verify-shared` 使用登记 URL/完整 ref，在临时独立 bare 仓实际 fetch 并再核对远端 ref，读取该提交中的相同入口文件，重放历史，核对同操作完整内容及回执。不会相信本地 HEAD 或缓存 tracking ref。成功返回 `shared_verified + remote_commit + request_sha256`；这是该次观察提交的证明，之后远端变化须重新读取。
- 共享核验不写回账内回执，避免“证明自己的提交”循环；原回执仍标本地候选。查询和父级投影须同时引用此次核验提交，不能沿用过期共享标记。远端同号不同内容拒绝；远端缺失该号仍待整合。

测试中的双 checkout 场景包含真实 Git 非 fast-forward 拒绝，再将失败候选置于胜出后的最新业务状态复查，闭合交接不能二次承接。仓库权限、正式分支保护和串行整合约定仍是团队责任；本工具不阻止绕过流程的强推或手工伪造授权。

## Thoth、恢复与未覆盖边界

本机记录 `authority.mode=thoth` 时所有 Git 动作（包括旧号重试）拒绝；远端已是 Thoth 时，共享核验也拒绝旧 Git 入口。`query` 可以读取历史，不表示仍可修改。暂时断线不自动切回 Git。当前没有 Thoth 迁移/导入客户端，也没有对旧客户端实施远端写权限封锁的后台；真正切换仍须停写、对账、配置核验、停用旧正式写入口并演练晚到动作。这些不能用本地模式拒绝测试冒充已完成。

原子替换失败不会产生成功回执；保留操作 JSON，查账后使用原号重试。若进程异常留下 `.lock`，先核对锁中 PID、对应执行端和文件状态，确认没有写端后仅移除该已核实锁；不自动按等待时长抢锁。锁是本机协作锁，不保证网盘/网络盘的跨机器文件锁语义；每台机器使用独立 checkout，跨机器由 Git 整合保证串行。

本文件不是第二个实时状态源。方法修正、教练案例等成篇材料由相应 Skill 写入登记位置；正式工作动作引用它们，避免给每个 Skill 另起状态表。无远端时交付措辞为“本地启动包/候选完成，共享待用户推送并核验”，而不是“团队已上线”。

## 验证

```text
python -m unittest discover -s tests -p test_work.py -v
```

测试覆盖本地预演、归因缺失、幂等/冲突/过期、两个进程争接、退回、R1→R2、建议不自动生效、暂停/取消分离、成果检查/验收/反馈/归档，以及真实合成 Git 的未推送、缓存误导、未知成功、远端不可达、非 fast-forward、非法双承接文本合并和模式变化；另测中文/emoji 路径及 JSON 输出。未测试外部 Gitee 权限、真实成员客户端、Thoth 迁移或任何 ETL 业务。
