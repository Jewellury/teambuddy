> 本文是26号阅读副本的来源摘存，维护与进一步引用回到[研究源](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/16ac87a5d55fa673af0bcf802c6dac437edeab48/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/18_Thoth%E5%89%8D%E7%AB%AF%E5%8D%8F%E4%BD%9C%E8%8D%89%E5%9B%BE.md)；不在此副本独立修订。

# Thoth 前端协作草图

[打开真实进展草图](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/16ac87a5d55fa673af0bcf802c6dac437edeab48/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/18_Thoth%E5%89%8D%E7%AB%AF%E5%8D%8F%E4%BD%9C%E8%8D%89%E5%9B%BE.html) · [17号全局作战图](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/16ac87a5d55fa673af0bcf802c6dac437edeab48/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/17_teambuddy%E5%85%B1%E5%88%9B%E4%B8%8E%E5%BB%BA%E8%AE%BE%E5%8F%B0%E8%B4%A6.html#frontend) · [19号方案与分派](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/16ac87a5d55fa673af0bcf802c6dac437edeab48/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md)

## 当前所见

首版聚焦“teambuddy 平台建设”项目集和单列试点 FOFRelay，益明／liuyiming 主导现场验收。新加坡正式网页已通过电脑和第二台设备查看，TD-081 的共享入口通过，五项上线验收已过 **1/5**。[工程现场 EV-097](https://gitee.com/jewel-lu/thoth-dev/blob/18d22fe729927ba4e90f1b6271d757e6e504b8ea/source/thoth/.agent-os/acceptance-report.md#nth-ev-097--td-081-singapore-host-provisioning) · [19 号主机与现场](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/16ac87a5d55fa673af0bcf802c6dac437edeab48/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md#td081-host-selection) · [最初的 24 小时窗口](https://gitee.com/jewel-lu/thoth-dev/blob/2393d83c808a221a212d4323bb3b6c26fcd330b4/source/thoth/.agent-os/change-decisions.md#L163)

TD-082 已有首次真人准入。一位参与者登录时看到空目录；当时项目尚未绑定。仅按人数核验，站内有 1 名已由 Gitee 确认的成员、1 名持有效真人凭据的成员。[工程现场 EV-101](https://gitee.com/jewel-lu/thoth-dev/blob/bd9391e1b22ce455d9d2eadab628c20aa33369ce/source/thoth/.agent-os/acceptance-report.md#nth-ev-101--first-real-member-admission-on-the-pilot-site)

TD-083 已在正式站发布四个项目。服务从 7 份 Git 文件读到 84 条记录，缺件为 0。每个项目各取一项重开，均能回到同一来源提交。匿名访问目录被拒。[工程现场 EV-102](https://gitee.com/jewel-lu/thoth-dev/blob/fa97b3e9f8b8692e7c5b7844e64c852badb836e0/source/thoth/.agent-os/acceptance-report.md#nth-ev-102--td-083-four-read-only-projects-published)

正式主机随后实测工程源更新。重开 NTH-TD-083 的“下一步”，旧选点仍引用 `bd9391e`，可对照 `fa97b3e` 的新值；快照报告 `changed`，该字段报告 `value_changed`，新版本内重新选取则为 `unchanged`。[工程现场刷新回执](https://gitee.com/jewel-lu/thoth-dev/blob/25b23291f8f4c2b6b952f20edbff0f36f8d1015b/source/thoth/.agent-os/acceptance-report.md#deployed-engineering-source-refresh)

一名成员已在网页确认四个获准项目。益明确认目前只有这一位成员可参与，可沿用其现有登录打开具体事项。第二位成员可参与时，再核对其可见范围并由双方在各自浏览器刷新同一条记录。

TD-084 已把同一份演练数据从新加坡恢复到 Mac。新加坡主机在隔离环境中备份四个试验 Git 仓和六个 SQLite 数据库，原团队服务持续可用。移除临时源数据后，Mac 从当前坚果云项目读取加密归档，两次在干净环境中读回原选点和更新后的值，也都确认已撤销的工具凭据仍被拒。坚果云客户端回报上传完成，另一台坚果云客户端能否取回尚未实测。正式数据的可恢复截止点和替代主机上的成员权限仍待现场验证，MS-026 已过 **1/5**。[工程跨机演练 EV-105](https://gitee.com/jewel-lu/thoth-dev/blob/20fbcd10989f990999063cd8353f5131fc4b982c/source/thoth/.agent-os/acceptance-report.md#nth-ev-105--td-084-cross-host-backup-drill) · [工程原事项](https://gitee.com/jewel-lu/thoth-dev/blob/20fbcd10989f990999063cd8353f5131fc4b982c/source/thoth/.agent-os/todo.md#L1184)

<a id="registered-pilot"></a>

### 首批项目打开后有什么

益明将 teambuddy 父项目本身、TASE-006 和 thoth-dev 作为“teambuddy 平台建设”项目集，FOFRelay 独立展示。项目集用于浏览，各项目保有自己的稳定 ID、Git 原记录和访问权限。父项目的 ID 是 `team-governance`，无需在自己的子项目登记表增加一行。本研究页使用两份事项快照和两组固定来源链接。[父项目及子仓登记](https://gitee.com/zhixian-laboratory/teambuddy/blob/de9a1e2d74f2ceb16df7ab6b8cb97567cc18ac68/PROJECTS.json)

| 首批项目 | 正式站读取原 Git 的结果（EV-102） | 本研究草图的固定材料 |
|---|---|---|
| teambuddy 父项目 · 平台建设 | 在 `e0b2010` 读到 1 条工作记录，抽查 GOV-START-01。 | [父仓原工作账](https://gitee.com/zhixian-laboratory/teambuddy/blob/e0b2010c8dddd202716a3a7d481298fc3c995398/ai-workplace/work.json) · [父项目状态](https://gitee.com/zhixian-laboratory/teambuddy/blob/e0b2010c8dddd202716a3a7d481298fc3c995398/ai-workplace/CURRENT.md) |
| TASE-006 · 平台建设 | 在 `0bd9c10` 读到 42 张决定卡，抽查 DEC-040；CURRENT 的状态、重点、下一步另作项目字段。 | [研究 CURRENT](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/0bd9c109e02ca6dd6f6258d23fb033ec7fa31459/docs/00_state/CURRENT.md) · [研究决定](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/0bd9c109e02ca6dd6f6258d23fb033ec7fa31459/docs/00_state/DECISIONS.md) |
| thoth-dev · 平台建设 | 首发在 `bd9391e` 读到 7 个里程碑和 30 条工作事项，随后实测刷新到 `fa97b3e`。 | 草图固定在工程账 `20fbcd10989f990999063cd8353f5131fc4b982c`。展开 NTH-MS-026 的五项验收，选择 TD-084 可读到新加坡至 Mac 的演练结果及正式站待验事项。 |
| FOFRelay · 独立项目 | 在 `7b6367d` 读到 4 条工作记录，抽查 W-1。 | 草图保留此前分析 W-3 时归档的 `b0f7348`，含 W-1、W-2、W-3。正式站 4 条的版本与回执见 [EV-102](https://gitee.com/jewel-lu/thoth-dev/blob/fa97b3e9f8b8692e7c5b7844e64c852badb836e0/source/thoth/.agent-os/acceptance-report.md#nth-ev-102--td-083-four-read-only-projects-published)。 |

四仓此阶段沿原 Git 工作账登记变化，开发者按 Gitee 的仓库角色提交和整合；试点页面用于查询。26 号的接入目标是由 Thoth 保存正式任务、有效决定和验收，Git 保存代码和证据。切换时逐项对账、确认写入权威并停用旧的正式入口，现有原生写能力和本次四仓接入分别验收。[26 号工程视角](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/16ac87a5d55fa673af0bcf802c6dac437edeab48/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#workspace) · [26 号过渡与切换](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/16ac87a5d55fa673af0bcf802c6dac437edeab48/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#rollout)

正式站点先核验登录者对每个项目的权限，再按返回的项目集和显示名排列。项目内的读取失败要在本人能看到的项目下说明。目录不列未获准项目的名称或数量。研究页是给有权阅读该仓的团队使用的固定材料，所附原仓链接仍按 Gitee 自身权限打开。本机正式 Web 已用合成 Gitee 身份验过四个真实固定来源及撤权后的可见范围，详见[20号原始试验范围](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/16ac87a5d55fa673af0bcf802c6dac437edeab48/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/20_Thoth%E5%BC%80%E5%8F%91%E6%96%B9%E6%A1%88%E5%AE%A1%E8%AE%A1.md#registered-pilot-rehearsal)。首批接入和换机验收沿[19号部署记录](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/16ac87a5d55fa673af0bcf802c6dac437edeab48/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md#hosting-risk)。

<a id="source-fact-check"></a>

### 看到旧说明时怎样核对

| 原记录怎么写 | 可以另查到什么 | 人和 AI 应如何判断 |
|---|---|---|
| FOFRelay W-3 的“下一步”仍写着请 zgq456 启动审计。 | 同版工作账已记阶段反馈，并向 jiwaiji 提出阅读接续。提议仍是 `offered`，要求版本都是 R1，责任仍归 zgq456。 | 点 W-3 的下一步可并排看原动作、后续提议及出处。阶段反馈已经发生；接收方是否承接、审计是否验收须各自核实。两条同仓记录是两处出处，不能冒充独立实测。 |
| 父仓 GOV-START-01 在 `ddc9355` 的状态为 `submitted`。 | 实际比较 `de9a1e2` 同一事项的状态仍为 `submitted`。 | 两次提交不同，该字段值相同。核对此字段后可保留原结论，不能单凭提交时间判定项目数据失实。 |
| Thoth 旧账 `93c2220` 中 TD-076 为 `doing`。 | 已在正式 Web 本机核对 `2393d83` 的原行，该字段为 `verified`。原、现两版都能回查。 | 这一项确有工程验收状态变化。界面保留旧值，另列新值及来源。缺少可读字段时显示无法核对，业务接受和真实上线仍按各自证据判断。 |
| 启用登录后，第一位参与者报告只看到空目录。 | 当时主机确有 0 个绑定。EV-102 记录随后发布四仓，正式服务已读 84 条；发布后一名成员刷新目录可见四项。 | 比对页面所用账号、项目权限、绑定生效顺序和来源提交。打开 GOV-START-01 与双人更新后重开原选点，要各自保留现场回执。[19 号现场记录](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/16ac87a5d55fa673af0bcf802c6dac437edeab48/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md#td083-site-sources) |

zgq 在 19 号补充了可检验遗漏的办法。对已经接入的一条业务输入保留内容版本和出处，再对照原事项处理回执、远端共享回执及派生页读取版本。缺哪一环就呈现“已接收待处理”“原项待共享”“共享后待刷新”或“检查不可用”。建议从故意漏写一次开始验证，错误关联与语义判断仍须分别查证。当前是研究方案，持续监控、真实采用和五项开站验收分别取证。[19号程序监控提议](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/16ac87a5d55fa673af0bcf802c6dac437edeab48/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md#td079-programmatic-monitor)

TD-076 已通过工程验证。TD-079 的四份回报保存了主动写回、先写再投递，以及远端拒收后保留候选、重推和读回的观察。真实团队长期采用仍待验证。TD-080 继续用下方的首屏与来源场景观察真人判断。

首页从有出处的 `project.focusItemId` 定位项目主导者登记的里程碑或事项。焦点卡展示原责任、下一步／目标、达成条件和证据。点击剩余数可核对该重点直接登记的 `depends_on` 关系、各项状态与验证记录。本次 MS-026 的五项依次为共享 HTTPS 入口、Gitee 实测、获准 Git 来源刷新、备份恢复／回退、双人双设备放行。每行展开可看负责人、下一步和达成条件。`done` 仍待验；现场验收项原账为 `verified`／`accepted` 且有验证记录才计入已过。未登记清单、依赖未读全或状态不明时，页面会说明具体缺口。FOFRelay 的这个版本未登记项目重点。

旧 Thoth 字段中的“主会话（zgq）”来自 MS-026 验证记录对历史角色的指认。点历史字段可分别查看原来的 `Main integration session`、指认出处与所见快照。项目现任主导仍是益明。FOFRelay W-3 的 `zgq456` 是该项目自己的审计责任记录。账号声明与当前查看者认证各自保留。


<a id="portfolio-rounds"></a>

## 跨项目找事项与回报（NTH-TD-080）

例如，先在“跨项目工作”选“已有回报”，点开 TD-076，进入任一份提交或审阅的来源详情；关闭后原事项仍展开。切换目录到 FOFRelay，展开 W-2，可以分别查到原责任人、拟接手者和登记声明。两个项目里的同名 ID 通过项目、快照与事项三者定位；人的查看和 AI 提问预览都带上该项目的固定快照。

跨项目目录默认展示“正在做”的事项，带责任人与下一步。项目卡按已读工作事项计数。准备开工、正在做、需要处理、等验收、已有验收记录反映不同的下一步。“需要处理”要求原账记有阻碍、暂停或返工，状态缺失或无法解释的记录归入“状态待核实”。“已有验收记录”保留工程已验证与原账已接受的原意，业务上线需要读该目标自己的验收依据。接续提议与退回可跨状态出现。数为零仅指本次读取范围，读取不完整时显示下限或未知。项目健康度需要单独判断。历史图默认折叠，目录可按编号、标题或负责人检索，每页八项。报告按原账顺序每组五条，点击标题查看提交依据、贡献者及其归属、分支验证、整合和接受的独立声明。原数据未显式标记“第几轮执行”时，列表序号只表示报告顺序。Git 接续按原操作单列，研究或审阅报告也不创建新的可执行 Task。目录总数是选定快照及当前筛选下的匹配条数，翻页可逐项核对；项目卡的“来源”保留该快照的提交、读到的文件、缺件和未知。离线快照只能展示上次导出的版本。

这个首页沿[26号管理视角](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/16ac87a5d55fa673af0bcf802c6dac437edeab48/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#map)回答平级项目的当前进展、卡点、需要谁判断以及依据。按[17号蓝图](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/16ac87a5d55fa673af0bcf802c6dac437edeab48/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/17_teambuddy%E5%85%B1%E5%88%9B%E4%B8%8E%E5%BB%BA%E8%AE%BE%E5%8F%B0%E8%B4%A6.md)的 ARC-01，项目、事项和执行环境分别有自己的身份；按 ARC-07，地图从有权读取的原记录派生。UI-01／02对应首页与项目入口，突出进行中、阻碍和待接续；UI-03／04对应事项详情里的责任、下一步、要求与决定依据；UI-05／06对应提交、审阅、整合与接受的回报和证据。个人 AI 可以在原工具里工作、按项目回传固定依据，内部执行则走正式 Task／Workspace 的授权链，两条路径汇到同一协作事项。离线页尚无认证查看者，只能按原账呈现接续安排。仅工作账有来源时，页面说明推送结果尚未核验；有可见、可归属的第二份证据后才可并列说明差异。

| 视图 | 正式 Thoth 可复用的部分 | 接入还需要做的事 |
| --- | --- | --- |
| 事项、字段、关系、回报详情 | 协议 `CollaborationSnapshot`、Core 投影和 Daemon 读适配已提供字段出处、独立回报及覆盖；App 的 `collaboration-map-view.tsx`、`collaboration-progress-reports.tsx`、`collaboration-map-evidence.tsx` 消费这些事实。 | 将分页的事项与回报目录接到现有显示组件；继续保留来源值、未知与上下文版本。 |
| 跨项目概览和检索 | 离线页组合各自验证过身份摘要的单项目导出；内层选择与证据可复用同一份单项目快照。 | 正式 `collaboration-map-panel.tsx` 在当前 Workspace 调用 Client 的 `listCollaborationProjects`。团队跨项目收集需要逐项目权限检查、并发／页大小限制、部分失败覆盖、每个来源独立刷新，以及撤权后清除缓存和选择。当前离线页上限是16份项目快照，单份8 MiB、合计32 MiB；UI筛选和分页没有扩大这些读取上限。 |
| 执行、登记与接受 | 原生 `native-collaboration-view.tsx` 等展示原生服务返回的关联任务、履约与处理状态；已保留快照的服务端上下文可核对所选对象。 | 本草图所读两份 Git 来源没有提供一套通用原生 Task／子任务层级、强制审阅关系或已认证个人工作箱。真实团队采纳和在线组合仍需各自验证。 |

前一轮上线焦点交付通过生成一致性及当时的 42 项自动检查。已在 Chrome 的 1440×1000 与 390×844 两个视口打开真实首屏，逐一核对五项门槛、TD-082 下一步、TD-056 原 owner 与其角色声明、W-2 方案与提议、W-3 审计责任。剩余数详情与 AI 请求的输入、来源列表逐项一致。页面走查验证了固定版本内的显示与选点；真人是否改变行动和共享现场试用继续单独取证。

真实验收在 Chrome 1440 和 390 像素宽分别打开 TD-076 的同一份提交回报与 W-2 的待接续，核对来源、原责任人及 AI 上下文，并检查关闭详情后的选择和空结果。分离的“合成测试项目”使用65个事项、单事项16条回报（现有回报合同上限），翻页至第16条仍可按相同快照取得依据；这些测试数据不进入共享草图。本轮在宽窄屏复验了 TD-079。默认目录展示最新观察和待验工作，已验收筛选排除该项。该轮的三份回报可分别打开。当前固定版本另含第四份 TD-079 回报与第二份 TD-080 回报，中文摘要和原文固定在同一快照。该轮固定快照显示五项现场验收为 0/5。[该轮桌面截图](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/16ac87a5d55fa673af0bcf802c6dac437edeab48/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/assets/18_%E8%B7%A8%E9%A1%B9%E7%9B%AE%E5%B7%A5%E4%BD%9C%E5%8F%B0_%E6%A1%8C%E9%9D%A2.png) · [该轮手机宽度截图](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/16ac87a5d55fa673af0bcf802c6dac437edeab48/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/assets/18_%E8%B7%A8%E9%A1%B9%E7%9B%AE%E5%B7%A5%E4%BD%9C%E5%8F%B0_%E7%AA%84%E5%B1%8F.png)。结构和选择回归由 `scripts/tests/test_build_thoth_work_map.py` 承载。

<a id="coach-reading"></a>

### 新 AI 怎样从页面接手

用户进一步指出“热手变冷手”，已认可由前一AI主动带一小段真实工作的方向。下面的选点复述是起点；还要让新AI先提出下一步及理由，在差异处得到有出处的解释，再独立处理未讲过的情境。前任暂任教练，理解稳定后退出日常介入，不保留审批权；效果看重复解释、误判与独立结果。完整原则见[26号](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/16ac87a5d55fa673af0bcf802c6dac437edeab48/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#guided-handoff)，给益明的机制共创入口见[17号](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/16ac87a5d55fa673af0bcf802c6dac437edeab48/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/17_teambuddy%E5%85%B1%E5%88%9B%E4%B8%8E%E5%BB%BA%E8%AE%BE%E5%8F%B0%E8%B4%A6.md#guided-handoff-design)。现有冷读观察保留，新机制尚未实施验证。

带教从一个真实选点开始。让新 AI 在不读原聊天的情况下说出原事项、有效要求、眼下要做什么、谁能决定或接受、证据读到哪一版，然后打开对应该判断的字段出处。遇到歧义，先并列“实际记录的障碍”和“建议下一动作”。教练只补会改变判断的那一条历史说明，再让接手方重述并继续同类但不同的事项。只有下一次任务确实独立用上，才有理由把一次提醒归入可复用经验。原问题与答复入口集中在[CURRENT](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/16ac87a5d55fa673af0bcf802c6dac437edeab48/docs/00_state/CURRENT.md#coach-questions)，下节保留案例、证据缺口与验证建议。

HelixHarness 在固定版本中默认查 active，完成项另查；逐项目读取进展，任务总数未知时如实表示；状态脚本给出的下一命令是建议，问题与阻碍各有工件依据。它的归档流程单独筛选跨需求稳定或已有代码、测试等证实的知识。这提供了两个可借鉴的做法：新 AI 先看当前选点，需要时再打开更深的索引；经验升级前写明下一次在哪一类判断上可检验。我们此次只阅读上游工件，未运行 Helix 或验证其团队成效。[状态命令](https://github.com/didi/helixharness/blob/5bde4b3865cc30f678d0ca939c0b6ccd1e069557/helixharness/commands/status.md#L19-L43) · [状态脚本](https://github.com/didi/helixharness/blob/5bde4b3865cc30f678d0ca939c0b6ccd1e069557/helixharness/scripts/project_status.py#L66-L102) · [归档流程](https://github.com/didi/helixharness/blob/5bde4b3865cc30f678d0ca939c0b6ccd1e069557/helixharness/workflows/single/archive.md#L134-L150)

<a id="coach-response"></a>

### 前一会话的案例答复：信息有没有改变行动

**第一问：有真实的AI整合案例，尚无足够证据证明真人因首页排序改变了下一步。** 前一会话准备提交FOFRelay展示增量时，原计划直接推送；发现远端已有益明的新工作台和较新的Thoth快照后，改为先合并、保留他的进展和带教问题，再加入FOFRelay接续。最终[4de5bd5合并](https://gitee.com/jewel-lu/tase-006-agent-architecture/commit/4de5bd5c7559b9851206f465581666891e6f9a65)保留[益明主线ee2ffbb](https://gitee.com/jewel-lu/tase-006-agent-architecture/commit/ee2ffbb1b08e3630b379722cdebec5ea52dfdb43)和[FOFRelay增量2bb5044](https://gitee.com/jewel-lu/tase-006-agent-architecture/commit/2bb5044212590bc3b7d690121f6ba1bbec79b22b)。这支持“影响当前工作的外部更新值得突出”的候选，但触发来自Git更新发现，不是首页点击实验。FOFRelay由zgq接审也来自用户明确安排，不能倒推成页面促成。

**第二问：有分工与责任衔接的断点，尚无最小提示独立奏效的完整对照。** 用户转述同事AI要求提供主整合会话链接，且先准备接口方案和验收材料；用户随后指出应让同事自主闭环，不能凡事等前一会话审批。原分派也可能本就限制了它的闭环范围，因此这不足以单独证明接收AI误判权限。修正是明确主导权、写域、验收与共享回报入口，最终将后续改造和整合交给益明。固定依据见[共享交接542a12a](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/542a12aa3ee701cae1185e2e4a3450528951b913/docs/00_state/CURRENT.md)及本台账TB-17。它不是未经授权修改的证据，也不能声称仅一句提醒就使对方独立纠正；接手后的实际判断还需观察。益明已记录的两次冷启动观察分别验证了状态溯源及工程完成与外部条件的区分，不扩大成真实成员体验。

<a id="handoff-data-ownership"></a>

### 正式转交：谁写、写哪里

人先通过会议、工作群或直接讨论形成实际安排。有项目写权限的成员可受指示代登记；其AI还需相应操作授权。程序记录实际登记者及其所属人，另留安排者的来源声明和执行责任人，不能互相替代。会议已安排不强加本人签收；仅提议则保留待定。实际接手者继续记录开工与成果，已安排不等于已开工或已验收。

| 项目模式 | 当前责任与接续的正式写入点 | 其他材料的分工 |
| --- | --- | --- |
| Git过渡，例如本次FOFRelay | AI沿原工具更新子仓`ai-workplace/work.json`，提交共享并核验可取得版本。 | CURRENT是接续导航；纪要、方案、报告提供依据与成果；地图从固定共享记录派生。 |
| 项目明确切换为Thoth | 人或获授权AI调用统一接口，由服务端保存到绑定Workspace的协作记录和回执，派生当前责任及待办。 | 仓库继续保存依据与成果，引用固定版本；CURRENT链接原事项。停止旧状态写入口，不并行维护两套责任账。 |

Thoth不会仅因CURRENT写了“交给某人”就自行改变责任。方案仍归jiwaiji、审计改由zgq456，这两层责任须分别表达；一次转交也不应复制整个事项。当前Git工具的W-3绕行是临时补缺，不是每次转交都新建事项的通用做法。

能力核对基线为Thoth `1803ea5586db150c0445b56bf30f9871104c5cd6` 的[原生协作设计及AC-037边界](https://gitee.com/jewel-lu/thoth-dev/blob/1803ea5586db150c0445b56bf30f9871104c5cd6/source/thoth/.agent-os/designs/teambuddy-native-collaboration.md)：已有`handoff.withdraw`和`handling.record_arrangement`，沿统一Client／RPC／MCP、真实身份及处理修订校验写入；原有安排记录`task.arrangement.record`的`recorded_only`不能冒充责任已生效。Git 0.3.0仍无完整改派动作，真实项目未切换；自然转交与主动认领完整体验沿TD-078推进。本轮未重新运行工程验收或宣称真实OAuth接通。

**建议交给益明的验收场景，关联TD-078／TD-080，尚未执行：** 使用固定FOFRelay 41b5378的实际安排作案例，准备有权使用的测试身份。在不了解原聊天的条件下，让人和AI都能指出“审计归zgq、方案仍归小杰、不再等jewel-lu”，且能找到来源。旧提议保留在历史，当前待办不能继续把旧提议当有效安排；无人需先冒充jewel-lu接受再转交。若撤回成功但新安排写入失败，明确显示接续尚未登记，按原操作回执恢复，不能谎称两步整体成功。没有实际新安排、只出现他人愿意帮忙时，保留原责任；未开工不显示进行中。这里验证安排理解和状态一致性；首页排序是否改变真人行动仍需独立观察。

当可定位的接续动作沿用早先的要求版本时，证据栏和 AI 预览同时保留两项版本与原接续状态，提示是否仍适用需要核对。当前版本缺少获准出处时显示无法核对。W-3 的真实资料中两项均为 R1；版本分歧用单独的合成反例覆盖。[阶段复盘怎样改变了实施](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/16ac87a5d55fa673af0bcf802c6dac437edeab48/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md#checkpoint-applied)

<a id="notification-loop"></a>

### 少让人传话：原事项回复，接收方按增量读取

这次益明把问题放进CURRENT，本会话答复后还需用户提醒益明，暴露的是“内容已共享，但接收方没有自动发现”的断点。建议先复用原事项、人员和版本，不另造一套聊天任务账：记录向谁提问、关联事项、答复位置和可取得版本。通知只携带“哪个事项有什么新内容、需要谁关注、去哪里读”，不是新的权威正文；写回、送达、已读、承接、开工和完成分别留据。

| 阶段 | 简单接法 | 能力边界 |
| --- | --- | --- |
| 现在优先试用 | 接收方AI在开工、恢复或阶段收尾时，读取其关注事项的新回复。Git场景先fetch，再看共享ref的相关差异；不要为了看消息合并到正在写的工作分支。保存已处理版本作为本机可重建缓存。 | 属于工作方式候选；本轮未发布Skill、安装触发器或证明自动执行。缓存只证明程序读取过，不代表人已同意。 |
| 需要离线期间发现时 | 在接收方有权限的环境设置定时检查，先比较关注路径／事项的版本，有变化才让AI读增量；无变化保持安静。频率和停止条件按实际响应需要设定。 | 用户本轮在讨论可行方式，未要求创建具体定时任务。本机任务需要机器、客户端、网络与凭据可用；失败与未检查不能当没有新消息。 |
| Thoth上线后 | 将查询来源换为有权限过滤的“待我关注／关注事项新增回报”，按事件位置或已读版本读取；可以先定时查询，随后再接事件通知、企微提醒。接收方AI读取原事项后在其既有权限内继续。 | 增量订阅、可靠通知和客户端触发仍是设计候选。Thoth不因一条新回报获得控制现有桌面会话的能力，也不因通知自动授予执行权。 |

多个相关更新可合并提醒，以事项和版本去重；读取失败保留重试位置，撤权后不再向该接收方返回内容；同一条已读回复不反复唤醒。定时巡查只读共享状态及写自己的派生游标，不与开发AI争写业务文件；需要继续实施时交回实际负责人及独立工作副本。最小验收是回复共享后被目标读取端发现、打开固定依据，无新内容不重复提示；它不替代承接与成果验收。

本轮按OpenAI Docs核对的[定时任务官方说明](https://learn.chatgpt.com/docs/automations)支持桌面项目定时任务，并要求涉及本地文件时电脑开机、应用运行。该能力不意味着Gitee已有原生事件连接，也不保证不同厂商AI能互相唤醒；本轮只记录可选接法，未启用自动化、外部通知或新的团队规则。

<a id="multiple-projects"></a>

## 第二个真实项目：FOFRelay

用户要求把有权读取的FOFRelay及待办也放进作战图。这轮扩展沿用同一正式读取链：Thoth原`.agent-os`用Markdown适配，FOFRelay用团队`team-work/v1`适配，各自从固定提交导出；草图只组合独立快照，不在研究仓另建业务解析器或影子任务账。顶部同时给出项目与接续概览，再选项目查看字段、依据和AI上下文；项目内相同的事项号不能串到其他项目。

FOFRelay 离线取证样本的来源为`b0f7348c2547f3cc87cb8850cb96301c11b2e18c`的`ai-workplace/work.json`修订16，快照`12e52011975248d6cd83dfd5db9b98fc267f8ef35216f7a4c181a2d1041bc196`。本轮五条新操作已逐条远端核验：W-3开工、先澄清流程的实际安排、阶段成果、给W-2的反馈及向jiwaiji提出阅读接续。W-3为`submitted`，负责人声明仍为`zgq456`；新的`offered`没有被代为承接，不是`accepted`。W-1、W-2及全部旧记录保留，W-2方案责任仍为jiwaiji。

[本轮共创文档](https://gitee.com/jiwaiji/fofrelay/blob/b0f7348c2547f3cc87cb8850cb96301c11b2e18c/ai-workplace/%E5%AE%A1%E8%AE%A1/W-3_%E6%A0%B8%E5%BF%83%E7%9B%AE%E6%A0%87%E4%B8%8E%E5%8D%8F%E4%BD%9C%E6%B5%81%E7%A8%8B%E5%85%B1%E5%88%9B%E5%BB%BA%E8%AE%AE.md)讨论核心目标、人和AI的自然协作、复用已定期外发的净值、最少内外网衔接及原文优点与改进点。建议不自动变为已批准需求；用户自行通知小杰阅读，真实接口、资料质量和运行审计未完成。Thoth不另登记同一任务：工作AI维护原账，程序读取固定版本；当前离线草图需要重新导出生成，并非实时订阅。
本轮以正式读取器重新导出FOFRelay固定提交；整合时保留同事新增的Thoth工程37项快照与TD-079第三份回报。FOFRelay更新先通过47项检查；整合同事最新TD-079展示后，48项检查及生成一致性通过；Chrome 1440／390宽度确认W-3出现在已提交分组，新jiwaiji接续与旧jewel-lu提议均保留，未出现页面脚本错误或横向溢出。新接续动作的提问上下文只引用FOFRelay同版原账。旧检查假定W-3从未开工，本次将“无执行记录”的验证保留在W-1，并核对W-3有历史但尚未投影为实时执行的ambiguous边界。主仓旧构建缺少team-work导出，本轮使用已有可运行的正式读取器构建缓存；未改动或重新构建他人的工程工作区。

0.3.0工具尚不支持第三人改派offered，正式读取器也未投影decision／feedback；因此W-2的旧offered仍可在原始字段中看到。页面保留有固定来源链接的接续说明，并增加W-3阶段成果及阅读入口，指出旧提议不再等待jewel-lu签收。这段说明来自[源仓审计接续记录](https://gitee.com/jiwaiji/fofrelay/blob/41b53789027d46ab09828a0d17a92f00c2c98983/ai-workplace/%E5%AE%A1%E8%AE%A1/W-2_%E5%AE%A1%E8%AE%A1%E6%8E%A5%E7%BB%AD.md)，是明示的阅读补充，不冒充读取器已实现自动改派或自动纠正冲突。后续由Thoth改造负责人处理这个真实缺口；本轮未改方法包或产品代码。

此前在 4de5bd5 整合 FOFRelay 时，通过当时的37项草图检查、生成一致性及实际Chrome宽屏／390像素检查：FOFRelay显示3项，W-3负责人zgq456可回到原账出处，旧W-2交接保留并有显著接续说明；无页面脚本异常或整页横向溢出。当时取得新主导发布的工作台与 Thoth 来源，整合后保留其31项及快照`6908ed04ce724cc349b677811233696beb8e181f5d0ff91baeda7eba2c7eb7b7`（595f5c2），不退回旧页面或旧进度。当时FOFRelay快照为`5bbd52b491ecffcb83ebc55602f76a37e806eaf909fde945bd9231be6b7fee91`。这验证展示，不是方案审计或实际接手者核身。

W-3顶层下一步仍是创建时的开工文字，新的阅读与修订动作见其`repositoryHandoffs`；当前读取器未把result/feedback投影为完整成果历史，本次以有来源的成果入口补充，不伪造实时执行。W-1的下一步仍含已过时的推送准备文字；`CURRENT`另报告共享核验完成。程序忠实呈现原工作账，不根据摘要悄悄改掉状态。原项目在该提交的 CURRENT 已说明，这是创建操作的历史 payload；本快照只读了 work.json。若实际又有了下一步，由有权者按原工作操作登记，之后重新导出。`local_candidate`也是原回执状态，不代表程序刚核验远端失败；本次取得的固定Git提交与业务接受是不同证据。

**有权看项目，不等于每项工作都由当前查看者接手。** 本机Git保存的登录信息不能直接充当已验证的Gitee用户身份；本次账号接口未成功验证，离线页继续显示未认证观察视角，此次zgq456的审计责任来自用户明确安排和W-3原账，不是将`jewel-lu`自动映射给`zgq456`。当前组合是明确选取的两个项目，不宣称已自动发现所有授权仓库；也不是带撤权能力的在线个人工作台。

实际实现、核验版本与未覆盖部分见[20号本轮审计](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/16ac87a5d55fa673af0bcf802c6dac437edeab48/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/20_Thoth%E5%BC%80%E5%8F%91%E6%96%B9%E6%A1%88%E5%AE%A1%E8%AE%A1.md#fofrelay-map)。此前仅展示阶段没有修改FOFRelay；本轮依据用户明确安排追加审计记录，旧历史与方法包保留。

用户认可复盘后已恢复实施；状态来自原NTH账，工程完成与真实接入验收分开。当前页面已使用本次thoth-dev改造的真实记录：已验证的读链阶段NTH-MS-020及四项工作NTH-TD-056—059继续保留；身份与工具接入阶段NTH-MS-021及四项工作NTH-TD-060—063继续承接，063的窄屏已验证，真实账号联调仍待配置；追加安排登记阶段NTH-MS-022及NTH-TD-064—066，以及多分支回报阶段MS-023和TD-067—069。它是固定提交的离线展示快照，不是实时服务；正式RPC、App接入及本机整链已由NTH-TD-057—059完成工程验证，依据NTH-EV-081；离线文件与正式服务是两种消费方式。当前离线查看者身份未建立，因此显示“本次工作视角”，不伪造个人待办或接手人。

早期身份阶段按当时证据解释：TD-060—062的`done`指实现完成，工程检查已有EV-082／083／085证据；TD-063的`blocked`指真实OAuth应用与桌面连接配置尚缺，MS-021因此仍为`doing`。它们与MS-022已通过的安排登记增量不是同一验收范围。阶段的“当前证据”和“下一步”直接展示，验收条件可展开，字段仍可点出处。本轮正式App也采用相同语义，保留已有完成项和原状态。

<a id="progress-before-merge"></a>


原生协作事项阶段MS-024与TD-070—072已按AC-036完成工程验证，证据见原NTH-EV-087；该工程检查点为`a81c31a6e5b738d8bbb8db999ae3487b1241ed66`，原22条记录的完成状态和两份历史回报继续保留。后端实际公开API、正式App、宽窄屏与两份受托授权撤销通过；API是两位合成成员，浏览器是一位合成成员的两个AI连接，不代表真实团队已采用。该快照仍由Git原账导出，不表示真实项目已迁入原生Thoth。


自然承接阶段MS-025及TD-073—075已按AC-037完成工程验收，证据回原NTH-EV-088。该阶段来源为`a7c96c1541857069bf043f31f8997e95eaf6fdb4`，当时快照`51615354905df8050e9eb2e3493341ef3b06b41d3939b6f234f6d728e4a9d808`；共26条记录，仅推进本片四条，前22条业务字段与历史回报逐项核对不变。正式页面已验证有来源的会议安排、待定／撤回、更正、本人承接、要求差异和依据更新；公开接口与页面使用合成Gitee边界，两位测试身份不等于真实团队采用。AI登记进展不要求Thoth另起执行；会议已安排负责人时，项目有写权限的成员可受人指示统一登记，分别保留依据、实际登记者和负责人；不要求负责人再认领，也不补造本人同意。登记不自动改变已确认要求、启动测试或认定验收。

此前`10167ee98c790a0faf1ea6662f4762a5226ebb72`快照有27条，TD-076当时为待领取。上次交接前从`93c2220d458a77e9b94bddad2ec4efcee55ec255`导出（`743fcdc04be8e33cdf46feedbefaaf3c4605b236f6e80c4c2b96e07295a44411`），共31条：保留原27条，追加已验证的TD-077、多种主动参与／转交待设计TD-078，以及指派liuyiming的记录及时性调研TD-079和多项目／多轮呈现TD-080。除TD-076推进到方案阶段doing外，原有事项状态与历史回报保留。真实OAuth配置仍回TD-063。

在该旧快照，TD-076保留早期用户转述，追加益明／liuyiming的固定方案提交和本次独立审阅两份回报，点开可看分别是谁回报、哪个版本和什么结论；不等待功能分支合并。原方案需按用户新选择改为父仓姓名／Gitee账号／昵称名册，尚无功能交付或业务接受。TD-079是zgq按用户指示发起、指派liuyiming的ready工作，没有虚构对方已开始。当前通用回报能留痕，专用送审流程、手工子任务层级和完整转交入口仍是明确缺口；见[19号范围](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/16ac87a5d55fa673af0bcf802c6dac437edeab48/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md#work-breakdown-review)。

## 进展先汇合，代码可以后合并

这是用户确认的验收预期，具体正反场景见[19号验收表](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/16ac87a5d55fa673af0bcf802c6dac437edeab48/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md#progress-before-merge-acceptance)。执行AI先在各自分支保存报告和证据；本次整合负责人的AI读取已共享的固定提交，把协作所需的回报独立写进共享原事项。程序再把同一原账送到正式页面和18号，不要求先合并功能代码。

本片已按NTH-EV-086完成Git读链工程验收；上一工程验收检查点为`4e918358f5eba9e2471826bd5b4f20c5e374e224`。本次以原NTH-TD-069承接前后端贡献，新增阶段MS-023及工作TD-067—069；原14项继续保留。选中事项可并列查看各份回报：谁的贡献、做了什么、问题、下一动作，以及报告、被测代码、要求各自的固定版本。分支验证、代码整合、集成验证和整体接受分别展示；没有记录就显示未知，不能用测试通过代替人的接受。历史回报保留报告当时的状态，当前整合结论看原事项的验证说明与证据。

实际读取的出处是共享原账中的回报区块。区块里引用的分支报告或代码目标不会被前端自动打开、拉取或宣称已核验，人的名称也只是原记录归因。正式服务的选点提问从已保留的同版本快照取值，客户端不能自行塞入一段回报当作服务端依据。草图继续消费相同导出格式，不再另写一套文档解析器。

未记载、明确空集合、歧义和不可读分别保留；重复标记、坏格式、示例文本和超限记录不能悄悄成为进展事实。本片提供Git方式的有据汇合与读取，自动分支发现和真实多人采用仍待验证；原生事项、回报与修正并发另由AC-036／EV-087验证，不能反推本Git快照已切换权威。

<a id="record-maintenance"></a>

## 从实践中确认的分工

**把少量关键记录维护好，是AI必须承担的工作；程序负责让这些记录稳定地流动到各处。**

人继续自然地讨论、安排、判断，AI承接记录和更新，系统把来源、变化与缺口呈现出来。这是用户确认的设计原则：人的真实安排及执行证据→AI维护原项目记录→程序读取带版本和出处的信息→人的作战图与AI上下文共用→反馈回到原记录。

“少量关键记录”按事项保留有效目标、责任与下一动作、变化决定、结果与验收依据，复用已有入口；需要的证据不能因追求简短而省略。会议、群聊、口头或电话安排可以先发生，AI在已有授权下整理和写回；未记录不等于现实没沟通，提议也不自动成为承诺。

本轮自动化从已提交的选定记录开始，来源选择是明确配置，页面不会自动理解全仓或证明团队整体进展。会议提炼、正式写回和真人身份仍待验证；正式服务已保留可核验的所见快照，空值兼容扩展为未分派／未记载／歧义／不可读。旧快照没有细分原因时保持未知。显示“验证通过”需要可继续查看其验收证据，读取状态本身不完成验收。

这轮经验已归入[19号后续开发要求](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/16ac87a5d55fa673af0bcf802c6dac437edeab48/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md#record-maintenance-lessons)；[20号](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/16ac87a5d55fa673af0bcf802c6dac437edeab48/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/20_Thoth%E5%BC%80%E5%8F%91%E6%96%B9%E6%A1%88%E5%AE%A1%E8%AE%A1.md#record-maintenance-followup)区分已修复、仍待实现及本次文档核验，实际状态继续回子仓原NTH记录。

## 一页看什么

| 层次 | 当前内容 | 为什么这样显示 |
|---|---|---|
| 阶段成果 | 有据可看、可接续、可提问，以及阶段验收条件 | 子项完成数量不能代替阶段验收 |
| 协作事项 | 已完成的来源与草图→正式接口→正式页面→整链验收；新增人的身份→前端登录／工具连接→整链验证 | 同屏查看责任角色、当前执行、下一步和条件；依赖来自原记录，不强加岗位流水线 |
| 执行细节 | 字段原文、来源版本、统计组成和上下文预览 | 按需展开，不把调试文件铺满总览；小问题影响协作时仍可成为重点 |

页面保留高密度关系图、字段就地查证、数字可解释和选点提问。它承载协作所需的细事项，不只展示里程碑，也不默认摊开每条执行日志。阶段、协作事项和执行细节是展示层次，不增加多层父项目。

<a id="repository-evidence"></a>

## 每条业务信息从哪里来

原事实在thoth-dev的`source/thoth/.agent-os/architecture-milestones.md`和`todo.md`。同目录`designs/teambuddy-map-sources.json`只选择项目和事项，不保存第二份状态。父仓登记指向项目，CURRENT／project-index定位现场，具体字段仍回原事项正文。D编号保留设计映射，不冒充执行任务。

[导出快照](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/16ac87a5d55fa673af0bcf802c6dac437edeab48/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/18_Thoth%E5%8D%8F%E4%BD%9C%E5%BF%AB%E7%85%A7.json)记录项目、原ID、字段值、来源文件、固定commit、行段、原文与内容指纹。每个字段分别引用来源；关系引用原依赖记录；统计从同一快照计算并列出条件和全部状态输入，未知不算零。来源不可读、未记载和明确未分派不能解释成现实中没有沟通。页面中的中文译述保留原英文，只有原字段完全匹配时使用，来源改变后显示新原文，避免旧译文掩盖变化。

本轮读取器只读取明确选择的已提交材料；未提交内容不会悄悄进入快照。Git模式不创建Thoth Task或权威数据库。读取采用一次解析的提交，拒绝越界路径和Git链接对象，清理会重定向仓库的Git环境变量。Markdown代码示例、注释和子标题中的历史字段不作为当前元数据；原文始终是数据，不产生执行授权。

来源、设计、教练不是三个并列业务系统。来源贴近每个信息点；设计在17／19；教练是围绕所选事实的复看动作，仍由现有AI与Skill承担。

## 人和AI读同一份依据

<a id="point-evidence"></a>

点 W-2 的“负责人”，人看到 `jiwaiji`，AI 预览也只取得这个值与同版 `/works/W-2/owner` 定位。想查原文，可另点来源；想看还有哪些文件未读，可点项目覆盖。点 W-2 的旧接续对象时，解释该安排还需要原提议的交出方、接收方、状态、W-2 方案责任及 W-3 新审计安排，页面与预览都保留这些有出处的字段。W-3 的执行者未记载则显示资料缺口，建议回原记录核对。只有状态明确为 `blocked` 才显示“原账记有阻碍”。操作建议、未知资料和实际阻碍可以分别判断。

同一事项也可能留有两种动作说明。在 FOFRelay 固定提交 `b0f7348c2547f3cc87cb8850cb96301c11b2e18c`，点 W-3 的「下一步」仍读到原字段「启动 W-3」，下方同时列出由 zgq456 负责的事项里，向 jiwaiji 提议「阅读 W-3 阶段共创反馈」的接续。人和 AI 可以分别核对 `/works/W-3/next_action` 与同一文件的 `/works/W-3/handoffs/0/next_action`、接续对象、状态和要求版本。页面按原账区分待承接、已承接和已退回，保留各笔声明，不按行号或措辞判定发布时间、优先级或验收。只有同一事项、同一已读文件版本的接续能进入这项并列展示；其余字段继续按选点取证。在此提交中 W-3 的执行历史已经有记录，导出器把「当前执行者」保留为待辨别。本机 Chrome 在 1440×1000 与 390×844 两个视口均从项目入口核对了 W-3 的两份动作说明、接续状态和原文跳转。提问预览与页面读取同一组 8 处定位，全程使用固定快照。[W-3 原账](https://gitee.com/jiwaiji/fofrelay/blob/b0f7348c2547f3cc87cb8850cb96301c11b2e18c/ai-workplace/work.json)

TD-079 整体仍为 `doing`。前两份回报保留来源核对和 Git 回放，第三份 `td079-producer-observation` 记录了两位独立工作 AI 的直接观察。在隔离的合成项目里，一位把已决定的审阅责任调整写回原项，保留原方案责任与未定提议，另一位把样例表头的普通验证结果写回原项。两者都在没有额外登记提醒时写回并发布到各自的本地共享仓，第三位 AI 只读共享仓即可复述结果。原项与邀请稿出现在同一 50 毫秒采样窗，严格先后仍未判定。这项时间限制只适用于首轮。随后第四份回报 `td079-workflow-order-and-recovery` 据 EV-093 记录了收件台在投递时同步读取的原项，以及一次远端拒绝、旧 ref 读回、原候选重推与最终读回。四份回报均未登记整体接受。真实团队日常工作与跨会话持续中断另验。[19号的独立观察](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/16ac87a5d55fa673af0bcf802c6dac437edeab48/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md#td079-workflow-trials)。[19号观察与原始证据包](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/16ac87a5d55fa673af0bcf802c6dac437edeab48/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md#td079-producer-trial)。

完整回报可以逐份打开。其他报告即使与所选报告同处一个 Markdown 代码块，普通提问也只携带选中的一份及原块定位；主动展开原文才读取整个片段。统计类选择保留计算规则与全部必要输入，覆盖类选择保留项目允许范围、读取结果与未知说明。

固定 FOFRelay 快照 `5bbd52b491ecffcb83ebc55602f76a37e806eaf909fde945bd9231be6b7fee91` 对同一个 W-2.owner 取数。按 Node `Buffer.byteLength(JSON.stringify(contextFor(resolve(selection))), 'utf8')` 计算，不缩进、不加提问文本。上一研究提交 `7c97605636b63397f5e9860afef078fdc2d3c26f` 的预览为 18,442 字节，本次为 1,390 字节。直接字段之外的出处从 24 条减为 0，全项目未知说明从 7 条减为 0；两版均无其他事项的关联项。这个数字只描述本例的离线 JSON，真实模型用量和答复质量另验。正式 App 的 NTH-EV-092 已在本机 Chrome／daemon／Client 链核对同一服务端选点生成的证据视图与提问预览：普通状态不夹带其他事项的缺口，显式读取项目覆盖时与服务结果一致。被测实现为 `a234012b95ea746e1307e5f49cd8d24c8233f22d`，167 项 App 测试、类型检查和 Web 构建通过。该链未调用模型，底层快照与上下文 RPC 维持兼容。该次本机测试时，共享站点五项现场验收为 0/5。[工程验收原文](https://gitee.com/jewel-lu/thoth-dev/blob/067a584860362cf43eb8f6ee3be15f96920b11ae/source/thoth/.agent-os/acceptance-report.md#L4773)

点击字段、连线或数字后，可以选择“围绕此处与 AI 继续”或“请教练复看”，预览基于所见版本的请求。离线预览无需连接模型，执行和登记仍走原工作入口。

当前身份仅是未解析的观察视角；“主会话”和“来源Agent”等来自真实开发分派，是责任角色，不等于已建立真人账号、认证或AI委托。后续个人待办必须来自人的真实安排，而非模型猜测。

正式前端继续沿用这些信息语义与验收条件，布局可以根据真实使用调整，不承诺像素不变。正式服务已保存可核验的所见快照、每次重核读取范围、提示新旧差异；有效旧快照保留旧值，损坏、过期或失权则拒绝并要求刷新。服务端持久保存与撤权由真实RPC和App验收另行证明，离线文件本身不承担这些能力，也不使用旧getTaskContext(revision)冒充历史读取。

## 建设过程中怎样更新

```text
人作出安排／执行取得证据
    → AI更新Thoth原.agent-os记录并提交
    → 同一Thoth读取模块导出指定版本的JSON
    → 研究仓生成18号HTML
    → 人查看进展、查依据、反馈
    → 原事项更新；必要设计认识回到26／17
```

阶段按原记录中已登记的归属关系分组；已完成阶段紧凑保留，可展开查看证据。跨阶段依赖单独标出，未确定归属的事项不擅自归类。各项目和阶段的数量由所选快照计算，新增项目或事项不清空已完成成果。

一次阶段收口刷新一次快照，不要求人再填一份表。浏览器普通刷新只重读已经生成的HTML，不会自动扫描仓库。机器检查通过也不等于业务接受；实现完成、验证通过和用户反馈分别保存。

在thoth-dev的`source/thoth`使用锁定Node/npm工具链：

```text
npm run export:collaboration-map -- --repo <thoth-dev仓根> --ref <完整提交> --config source/thoth/.agent-os/designs/teambuddy-map-sources.json --output <新的临时JSON路径>
```

FOFRelay使用同一导出入口，显式选择现有工作记录格式；无需往子仓补一份Thoth配置或迁移原账：

```text
npm run export:collaboration-map -- --repo <fofrelay仓根> --ref <完整提交> --format team-work/v1 --config ai-workplace/work.json --output <新的临时JSON路径>
```

经核验的结果保存为[FOFRelay导出快照](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/16ac87a5d55fa673af0bcf802c6dac437edeab48/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/18_FOFRelay%E5%8D%8F%E4%BD%9C%E5%BF%AB%E7%85%A7.json)。两份快照都保留各自的内容摘要、来源提交、字段行号；JSON来源另带JSON Pointer。界面中的交接细节和提问上下文来自所选项目的同一份快照，不从另一个项目猜人名或动作。

先验证新导出，再将其更新为研究仓的`18_Thoth协作快照.json`。CLI拒绝覆盖既有输出，避免误写来源；研究仓生成命令：

```text
python scripts/build_thoth_work_map.py
python scripts/build_thoth_work_map.py --check
```

Thoth的protocol定义快照，core做纯投影，daemon读取Git，导出入口复用这些模块。研究仓构建器只验证摘要和引用、转义并打包JSON，不重复解析业务Markdown。模板是`scripts/templates/thoth-work-map.html.in`，链接相对生成后的18号页面；不能把模板当独立页面。正式RPC已复用同一读取模块，App通过现有Workspace的Tasks／Schedules旁新增“协作图”入口，三类客户端查询负责发现项目、读取快照和请求选点上下文。

## 本轮验证与边界

NTH-EV-080记录早期固定读取与离线草图；NTH-EV-081记录正式Client/WebSocket、服务端保留快照与真实App验收。主会话实际构建daemon和Web，在隔离运行环境中读取真实源码提交的独立副本，对照字段原值、出处、任务统计组成和提问所见版本，检查Tasks／Schedules导航，实际撤销绑定后旧图及旧上下文消失；未调用模型或发起业务写入。1440／700宽度截图已目视核对，窄屏地图保留横向滚动。

真实来源副本保留原提交和文件，不是合成项目；它隔离共享checkout的Git元数据刷新干扰，原仓HEAD／状态与副本HEAD／状态／index字节均核对未变。来源异常、V1→V2、重启、撤权、过期和损坏反例见[20号正式读链审计](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/16ac87a5d55fa673af0bcf802c6dac437edeab48/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/20_Thoth%E5%BC%80%E5%8F%91%E6%96%B9%E6%A1%88%E5%AE%A1%E8%AE%A1.md#formal-read-chain)。详细工程证据在Thoth原NTH-EV-081；18只展示所选提交的原记录，不再建立完成状态账。

原NTH-EV-081的读链验收不覆盖多人身份、Gitee登录、AI委托、完整验收报告正文读取、真实模型回答、正式写链、云部署和真实团队使用；身份工程另由NTH-EV-082记录。当前“验证记载”取原事项Verification行及其出处，完整报告未选入读取范围时明确提示，不能把状态文字当验收全文。用户对正式产品的反馈与工程验证分开，Gitee身份与仓库权限沿用已按DEC-035获准实施；后续NTH-MS-021新增显示，原读链验证保留，实际联通仍待证据。

前几轮合成草图用于澄清信息密度、个人动作和逐字段出处，已由真实来源视图替换。原讨论保留在[共创记录](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/16ac87a5d55fa673af0bcf802c6dac437edeab48/docs/01_logs/26%E5%8F%B7%E8%AE%BE%E8%AE%A1%E7%90%86%E5%BF%B5%E5%85%B1%E5%88%9B%E8%AE%B0%E5%BD%95.md#frontend-draft-01)及Git历史；[26号总纲](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/16ac87a5d55fa673af0bcf802c6dac437edeab48/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#blueprint)继续约束目标、自然接续和认知流动。

历史身份／安排检查点依据NTH-EV-082：TD-060—062实现完成，TD-063的窄屏缺口已由NTH-EV-083关闭，真实接入仍待配置；MS-021不宣称全部验收。当时固定检查点为6f8256ff827cfc801a0465a802ad7278b8748af9：NTH-EV-085已完成独立交叉审计和修复复验，D-07的TD-064—066及MS-022在recorded-only增量内验证通过。此前完成项与阶段历史继续保留；普通原生地图与自然接续此后分别按AC-036／037取得工程证据，真实账号接入仍待验证。实际状态沿原台账追加。详情见[19号当前推进](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/16ac87a5d55fa673af0bcf802c6dac437edeab48/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md#identity-checkpoint)，继续保留原MS-020及四项完成工作。
