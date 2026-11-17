# CURRENT

project_id: team-governance
status: local_ready_shared_pending
baseline_commit: 6238b5990227f4de8f8a14d2f1e471c016d45a62
active_task: 同步26号认知流动与两种执行共存的设计澄清，维护父项目阅读入口
last_completed: 26号十四视角及其直接依赖已从研究源同步，来源提交0a1e43f8bfa892621b10dc96a4a92e3fef1562b5；sync/check通过，README同步核心表达。本轮仅文档，未改方法包、程序或正式工作账。此前启动包验证继续保留。
next_action: 本机Git取得teambuddy远端访问权限后，按用户已有推送授权核对远端历史、普通推送main并核验共享分支和正式工作回执。ETL原整合端按采用说明安排自己的方法安装，真实成员与其他客户端逐个入场验证。
blocked_by: 远端读取及普通push均返回403 Access denied，当前未推送，不能称团队已启用；ETL有活跃写端和保留的嵌套独立工作副本，方法尚未采用。

## 本次26号共创同步

用户确认：围绕真实问题，让不同人的判断、AI的执行和实践反馈不断汇合，形成组织可以继续使用的共同认识。个人桌面客户端与Thoth内CLI／Provider执行可以共存；未来按模型、工具及任务能力选择，保留同一事项、有效依据与人的责任。下一步行动可以由同一人继续，有实际交接才登记下一接手者。

26号保留诉求逐步澄清的来由，新增第12—14视角；Wiki文档与表格、未来权限预留为用户提出方向，具体工作区映射、授权实现和接口仍为建议。源端独立审查、30个本地引用及三种宽度布局检查通过；父仓六份阅读文件由既有工具同步，来源与摘要见SOURCE.json。本次不改规范、Skill、工具和0.1.0包；双路执行与共享身份未验收，也未重新尝试推送，远端403恢复事项仍保留。

## 唯一入口与边界

- [项目登记](../PROJECTS.json)保存平级子项目关系；本机checkout映射在忽略的`.local/checkouts.json`。
- 父级自己的工作记录在[work.json](work.json)；各子项目继续使用登记的状态、决定与工作入口，不在父级抄第二份任务状态。
- 初期工作模式为Git本地候选；是否已共享以远端指定分支的实际核验为准，不能拿本机commit替代。
- `mid-data-etl`是既有独立子仓；原址/历史/业务入口/当前修改均保留。父级当前只读纳管，原整合端负责业务和入口改动。
- [26号副本](../docs/design/26_协同平台一页纸_架构与待讨论问题.html)来自研究源，来源与校验在同目录SOURCE.json；理念更新从源端开始。

此前用户要求远端不通则先完成本地、后续手工push；本轮已进一步授权AI尝试推送，结果及恢复条件见下方。本入口的完成情况不等于已经通知团队使用或所有客户端已通过。

## 交付与验证入口

- [启动包验证](evidence/启动包验证.json)、[自动化检查](evidence/自动化检查.txt)、[实际Codex发现](evidence/Codex发现.json)：本地代码、文件链与合成情境证据；不代表真实多人效果。
- [ETL采用说明](../docs/adoption/mid-data-etl.md)、[固定入口快照](evidence/ETL入口快照.json)：严格inspect拒绝嵌套独立仓，人工仅登记外层固定入口并明确排除；没有改ETL工作区。
- [来源清单](../docs/design/SOURCE.json)：26源提交与副本摘要，后续修改继续单向同步。
- [使用与手工推送](../docs/使用与发布.md)：远端若有历史先整合，不强推。WorkBuddy／Claude、Thoth云端、Wiki与企微尚未接通。

GOV-START-01成果提交供用户审阅；技术检查与用户接受分开，未代作验收。下一负责人仍是项目发起人，ETL具体采用由其原整合端承担。

## 26号设计原则与真实沟通

26号已累计十一视角：首页与原点视角突出共同原则，会议为主要线下信息来源，工作群、口头与电话安排均可作为AI登记依据。人已经沟通并明确承接的，直接按事实记录，不为了系统再通知或确认；缺少系统回执不能推断现实没有沟通。来源提交及同步摘要见docs/design/SOURCE.json。

本轮同步更新README和设计规则入口；工具与0.1.0方法包保持已发布版本，通用检查步骤的简化尚未实施。后续用真实工作中的负担与可接续程度检验设计。

## 父仓更名 teambuddy

用户要求父项目改名teambuddy，并自行处理Gitee远端库名。本地目录现为 `C:/Users/metareco/EX-LUJINGPING083/teambuddy`，origin及work.json的authority.remote改为 `https://gitee.com/jewel-lu/teambuddy.git`。稳定project_id继续使用team-governance；原工作操作、PROJECTS关系、.team-governance方法安装机制与0.1.0不可变包保持身份，ETL原址映射继续有效。历史验证记录中的旧路径表示当时位置。

26号名称与引用从研究源同步；本轮仅核验本地文件链、工作账历史重放及方法包摘要，未推送、未访问新远端、未代作用户验收。后续Thoth改造目前处于源码/实页讨论，尚未落入本仓正式任务。

## 推送尝试与恢复条件

用户明确要求尝试推送。主会话核对本地main、干净工作区、origin为 `https://gitee.com/jewel-lu/teambuddy.git` 后，先执行 `git ls-remote --symref origin HEAD refs/heads/*`，再实际执行 `git push -u origin main`；两者均返回HTTP 403 Access denied，push退出码128，未取得远端分支或成功写入回执。推送目标提交为 `911db91a08ee7d2fac9af5a4bfe2057c9521e4ce`。

现有Git Credential Manager已配置，但本轮未读取凭据、修改账号或权限，也未使用强推。恢复条件为本机Git可以访问这个私有仓；届时先读取远端状态，必要时整合已有历史，再推送并核验实际SHA。远端更名是否完成仍不能由此次403确定；新架构讨论也不等于已授权实施相关业务改造。
