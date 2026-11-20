> 本文是26号阅读副本的来源摘存，维护与进一步引用回到[研究源](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/17_teambuddy%E5%85%B1%E5%88%9B%E4%B8%8E%E5%BB%BA%E8%AE%BE%E5%8F%B0%E8%B4%A6.md)；不在此副本独立修订。

# teambuddy 共创与建设台账

围绕真实问题，让不同人的判断、AI 的执行和实践反馈不断汇合，形成组织可以继续使用的共同认识。

这是 teambuddy 探索 AI 时代团队组织协作的小作战地图：从大问题到当前认识，从具体建设到实践反馈。Thoth 是重要载体，与父项目方法、个人 AI、知识库和日常沟通一起接受检验。讨论状态不等于开发进度，探索也可以通过沟通约定、规范或实践试验推进。

用户以知识经济时代管理思想的探索为参照，强调“苔花如米小，也学牡丹开”：从真实团队起步，敢于提出大问题，也敢于在实践中检验、修正自己的答案。我们在探索自己的管理方法，尚不宣称已形成成熟或普适的理论。

## 怎么看与维护

- [打开可筛选总览](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/17_teambuddy%E5%85%B1%E5%88%9B%E4%B8%8E%E5%BB%BA%E8%AE%BE%E5%8F%B0%E8%B4%A6.html)。本 Markdown 是全局议题与架构的唯一维护源，开发候选维护于19号；HTML 由 `python scripts/build_teambuddy_ledger.py` 从项目根目录生成；不分别编辑两份清单。
- 当前进展直接看正式Thoth前端（CD-125，用户再次确认）；18号草图保留固定设计／回归参考，不再例行刷新。26／17继续维护理念、架构和建设关联，实际任务状态回工程原账。
- 26号保存理念，04号维护主架构，12号细化技术切片；本台账把整体架构、技术调整、页面推演与原始议题连起来。页面新增三个架构页签，原全局／组织探索／Thoth相关筛选保留在“议题台账”。正式工作入口保存范围、责任、排期与验收，本项目实时接续仍看CURRENT。
- “方向明确”表示诉求明确，方案和实现可能仍有缺口；“已有建议”尚需讨论或核验；“待展开”是已经提出、尚未充分讨论的问题，不代表方案已确认；各条保留用户提出或助手推导的来源，所链26视角是推导依据；“当前不做”保存明确边界。空白清单不是穷尽证明。
- 一次讨论优先修订原条目。TB编号保持稳定，不因排序改变；拆分、合并或否定时保留旧编号与去向。重要取舍进入 DECISIONS，详细来由引用原记录，不复制全部对话。
- 探索命题可以从问题、直觉、设想和分歧开始，逐步形成解释，再寻找反例与实践检验。“验证”列保存待选择的检验思路，不构成本轮执行要求。建设议题逐步明确使用者、触发情境、期望行为、范围和完成依据。落地可以是研究案例、沟通约定、方法版本或开发需求；填写“落地关联”后，只在正式入口维护执行状态。允许一题多项成果、多题共用一次试验，不要求所有思想问题都转成软件功能。
- 全局可先讨论 TB-29—33 的五个开放命题，它们是助手对用户探索方向的展开，尚待共创，不是预设答案。Thoth改造可继续从 TB-02 的共享对象、TB-08/09 的两路执行、TB-14/15 的页面入口切入；两种讨论相互提供证据，没有先完成全部理论才能建设的门槛。

## 共同蓝图与项目集推演

[26号总纲](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#blueprint)保存为什么做与已确认边界，本17号显示关系、缺口、重点与落地去向；19号保存开发候选，子仓记录实际执行。后续启动、遇到冲突和交付时，沿原TB／D编号对照相关版本并带回反馈，见[DEC-030](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/00_state/DECISIONS.md#dec-030)。不要求每步新写报告，不把共创建议整份冻结为批准基准。

[项目集规模推演](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#scale)暴露了平级登记之外的关系：**项目身份、共同目标分组、跨项目承诺**应分开表达。同一项目可服务多个目标，不因此复制项目和事项。各仓全绿不代表共同成果已经成立；变化影响、人的注意力冲突与协调决定需要可见。详见TB-34及[讨论来由](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/01_logs/26%E5%8F%B7%E8%AE%BE%E8%AE%A1%E7%90%86%E5%BF%B5%E5%85%B1%E5%88%9B%E8%AE%B0%E5%BD%95.md#portfolio-stress-and-blueprint)。

这是合成反例的概念压力测试，未做巨型系统负载测试，以下均为助手建议：汇总保留覆盖范围、版本、未知与分歧；权限不足不能泄露受限项目存在性或数量，由有权人员发布允许共享的影响说明；跨项目承诺保留交付方、依赖方、条件、版本、证据与协调责任。可先用少量真实记录验证，不预建多层父仓、自动资源排程或全图平台。五项焦点不变，19号首轮不自动扩围。

规范持续有效还需要主动发现偏离。用户指出不规范环境可能误导较弱模型；建议将已有进入／保存／巡检检查接到实际工具入口，机械检查、明确可重建修复、语义判断分开，向执行AI给出有效版本和关键缺口。本轮父级0.3.0方法包已在父仓与本研究仓本地采用，进入／收口工具及Git提交触发见22号；桌面会话自动触发和Thoth接入仍须分别验证，见TB-16／33及[主动纠偏讨论](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/01_logs/26%E5%8F%B7%E8%AE%BE%E8%AE%A1%E7%90%86%E5%BF%B5%E5%85%B1%E5%88%9B%E8%AE%B0%E5%BD%95.md#active-governance)。

## 本轮：主动纠偏与前后端方案校准

[22号实施记录](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/22_%E4%B8%BB%E5%8A%A8%E7%BA%A0%E5%81%8F%E9%97%AD%E7%8E%AF_%E5%AE%9E%E6%96%BD%E4%B8%8EThoth%E6%96%B9%E6%A1%88%E6%A0%A1%E5%87%86.md)记录父级工具、Skill接入、反例测试及真实项目试用；Thoth继续沿原三条链推进。[19号](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md)重点修订D-01／03／04／05／13／14：信息可用性与进度分开，检查结果绑定范围和版本，来源查询不触发修复，教练处理反复偏差。五项重点及14项候选编号保持不变，不把父工具完成计作Thoth集成完成。

## 开发方案与审计

用户已认可前端基本方向，并在方案审计后授权实施，先把草图换成本次真实改造进展。[19号开发方案](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md)把前后端改造整理为14项候选，建议首轮聚焦D-01—05的真实只读链；[20号独立审计](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/20_Thoth%E5%BC%80%E5%8F%91%E6%96%B9%E6%A1%88%E5%AE%A1%E8%AE%A1.md)记录发现、修订和放行边界。HTML的“开发方案”视图直接读取19号表格，不新增一份开发进度；正式状态仍在thoth-dev既有入口。首轮D-01—05已映射源码仓NTH-TD-056—059：来源与草图→正式接口→正式页面→整链验收。任务状态只读子仓原记录，实施与验证边界见19／20号。

用户从真实草图实践确认“AI维护少量关键记录，程序稳定传递信息”的分工。经验已按已修复／待实现映射回[19号原D与NTH事项](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md#record-maintenance-lessons)，未扩大五项焦点或另建状态账。

首轮正式只读链已有实际App和Client/RPC验收，证据归原仓NTH-EV-081，边界见[20号](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/20_Thoth%E5%BC%80%E5%8F%91%E6%96%B9%E6%A1%88%E5%AE%A1%E8%AE%A1.md#formal-read-chain)。本作战图继续管理全局设计议题；原事项状态经18号显示，不把这一次完成扩成全部teambuddy建设完成。 身份工程与外部实测分开；D-07首条安排登记／回执及页面授权已完成工程验证，独立实现审计及修复复验已由NTH-EV-085完成；对应原NTH-MS-022及TD-064—066，范围见[19号](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md#arrangement-write-slice)。现有Git项目不自动迁移，记录不等于接手或合同生效。

<a id="organic-collaboration-trial"></a>

## 真实入场：让人的协作与AI的执行自然接上

用户已为团队成员开通父仓Gitee开发者写权限，并准备让同事拉取父仓、新建子项目、用各自AI开始真实协作。先前“父仓只读成员默认交维护者代推登记”的假设不再适用于本次团队；成员AI可在任务授权内直接提交登记并核验共享结果，遇到分支保护或并发冲突按实际情况整合，不强推。父仓权限不等于子仓访问、业务验收权或共同方法发布权，首次入场仍须实际核验。

组织行为视角带来的重点是成员怎样体验协作：自主与责任相配，地图帮助求助，分歧可保留、更正可传播，整合人的注意力有限。AI侧提供有效版本、可追溯来源、明确授权和可恢复工具，不能假设它会持续记住所有约定或自觉完成记录。原则见[26号](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#human-ai-organic)，讨论依据见[共创记录](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/01_logs/26%E5%8F%B7%E8%AE%BE%E8%AE%A1%E7%90%86%E5%BF%B5%E5%85%B1%E5%88%9B%E8%AE%B0%E5%BD%95.md#organic-collaboration-and-cold-start)。

- 当前事实：0.3.0方法包已验证完整性；Git过渡已写明。首次clone不自动安装hook，客户端发现与真实写回需入场验证；本地创建不等于远端已建、已推送或其他人能访问。
- 试用方式：同事在父仓打开自己的AI，用启动说明表达身份和真实目标；AI按已有team-onboard／project-init完成环境、方法、登记和共享核验。各人独立clone／分支，同一checkout不并发写；进展整合与功能代码合并分开。
- 试用观察：沿原记录看重复解释、提醒登记、等待整合、纠正AI误解；也看求助是否自然、AI是否抹平不同意见、更正是否到达使用旧依据的人。遇到真实交接或变化再观察，不造签收仪式或额外测量表。
- 已知缺口：普通任务接受仍统一要求三类工程检查，非代码工作也要说明“不适用”；先保留现有门禁，结合真实负担再简化。多分支自动汇集与所有新项目自动进入Thoth尚未具备，0.3.0不包含本次Thoth专用多回报适配。
- 实施接续：Git真实试用与Thoth开发并行；工程先明确普通事项、已确认执行Task及正式回报的关系，保留现有Git权威与执行合同门禁。父仓已收到FOFRelay真实成员的入场、共享与外置迁移回报；本会话未独立复跑其环境，也没有真人跨项目接续或Thoth多人使用的验收证据，不提前标记试用通过。

<a id="coordination-feedback"></a>

## 真实协作带回的设计校准

原则回[26号](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#coordination-continuation)，执行状态回原NTH账与[18号草图](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/18_Thoth%E5%89%8D%E7%AB%AF%E5%8D%8F%E4%BD%9C%E8%8D%89%E5%9B%BE.html)。以下补到原议题，不另造一套任务状态。

- 会议昵称与身份：父仓已有MEMBERS.json，由负责人维护姓名、Gitee账号、昵称；名册声明、认证绑定、子仓权限分别处理，完整条目尚未建立。关联TB-03／04／06，TD-076按新来源继续。
- 提交与审阅：已取得益明的固定方案，另记本主会话及独立AI审阅；能看贡献者、版本和结论，完整专用送审／审阅人／结果流程仍待D-08／09。关联TB-11／12／14。
- 事项与多项工作：原生Item已有多个同Workspace确认Task及多人回报的工程能力；通用人工子任务树与汇总尚未完整实现，Git平面工作账不冒充该能力。关联TB-02／09／15。
- 主动参与和转交：拟交jewel-lu后，若沟通确定zgq接续，保留旧提议和新安排依据；报名不直接替换责任。Git0.3.0缺完整改交动作，原生撤回／登记原语不等于自然入口完成。关联TB-10／12／30，TD-078。
- 记录及时性：用户再次强调TD-079首先解决“工作发生变化，正在工作的AI及时更新原记录，不靠人提醒”；接续是效果检验。TD-076旧审批门和FOFRelay旧下一步是实际案例；要说明事件触发、写回时点与责任、漏记／未共享／派生滞后的兜底。已有调研和恢复演示保留，但不能代替主动及时写回的证据。关联TB-07／16／17／27／33，详见[19号目标澄清](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md#td079-timely-update)。
- 自主闭环的送达：有效决定先发布进入原工作包，回报先汇合、代码后合并；每人独立clone，避免同步盘覆盖本机钩子与状态。关联TB-12／17／19。
- 多项目与多轮呈现：总览突出关注点，按项目／事项展开执行和审阅历史，不把每轮全部摊开，也不删除旧成果。草图共用正式读取投影，固定导出与在线授权接口的差异须标明。关联TB-14／15，新增TD-080。

原分派：按用户指示，zgq发起TD-079并指派liuyiming调研开源记录维护机制；另指派TD-080优化多项目／多事项／多轮执行的草图，并说明正式前端的数据与展示衔接。首次登记的ready属于历史；当前执行状态回原NTH账，不从这段原分派推断尚未开工。TD-079已有研究成果，本轮补充及时写回的目标澄清；由益明沿原项继续校准。见[调研工作包](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md#record-freshness-research)与[呈现工作包](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md#multi-project-presentation)。

<a id="guided-handoff-design"></a>

## 给益明及其AI：怎样让交棒自然带出理解

用户已认可[26号主动带教方向](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#guided-handoff)，希望益明的AI继续共创自然的落地机制。本节关联TB-17／21／25，保存设计输入，不代登记工程开工、不增加MS-026上线条件，也不修改已发布0.3.0方法。有效决定见[DEC-042](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/00_state/DECISIONS.md#dec-042)。

要解决的体验是“热手变冷手”：新AI虽然能读到资料并复述目标，仍可能不知道当前重点、选择背后的理由和哪些旧路径不宜重走，导致用户重复解释。及时记录继续是基础；接续还需让前一AI在交棒时主动带一小段工作，帮助新AI获得独立判断的能力。前任可提供带教，但交接后的执行主导权不因此退回前任。

- 已认可的思路：前任交代目标、当前重点、关键取舍与易错处并指向原证据；新AI先提出自己的下一步和理由、权限边界与未知；前任针对差异解释；新AI独立完成一小段真实工作，并在不同情境中验证迁移；理解稳定后放手，少量关键缺口补回原记录。它们是设计思路，不是每项工作固定执行的五轮审批。
- 怎样自然触发：首次接手复杂项目、责任交棒和关键误解出现时，分别需要多大程度的带教？简单事项能否直接继续，仅在实际理解缺口出现时求助？既有work-handoff／work-resume／coach-review各承载什么，哪些根本不需要新工具？
- 怎样交流与保存：尽量让双方围绕原事项直接交换下一步、理由和疑问，不依赖用户来回转述或私人聊天链接。Git过渡、不同客户端、前任已离线／上下文丢失时怎样接续？由当前AI在哪个原入口保存能改变后续判断的解释，怎样避免复制整段聊天和长期等待旧会话？具体通道及支持能力需另核。
- 怎样判断可以放手：看第一段独立工作是否抓住重点、使用有效版本、守住权限且能承认未知；再以一个未讲过的相关情境检验。前任和接手者的一致同意不等于正确，原证据与结果优先；对前任错误、新情况不适用及模型能力不足应有识别和处理办法。不能用复述质量、阅读字数或资料数量代替效果。
- 怎样检验值不值得：选一个获授权的真实接续，保留开始时可见材料、新AI先提出的动作、必要纠正和独立结果；沿实际记录观察用户重复解释、可避免误判、等待及带教耗时。用户补充新需求与纠正旧误解分开计算，不新增每轮人工填写表，也不把一次成功称为已普遍可靠。

已有[18号带教与冷读证据](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/18_Thoth%E5%89%8D%E7%AB%AF%E5%8D%8F%E4%BD%9C%E8%8D%89%E5%9B%BE.md#coach-reading)保留。TD-079是现成的取舍案例：新AI只复述“及时、一致、可接续”仍可能优先做接续摘要；应理解先让变化及时写回、再检验读取。它是解释重点偏移的例子，不能冒充完整带教已经验证。与[程序监控方案](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md#td079-programmatic-monitor)相接时，程序可核版本、出处和回执，不能签发“理解已经一致”的证明。

益明可先用一段真实工作推演最小机制，说明如何进入、交流、退出和在前任不可用时继续，再决定需要怎样调整现有Skill或Thoth；由用户通知其阅读，本轮不发送消息、不启动试验、不要求等待本会话批准日常工作。

<a id="method-contribution-governance"></a>

## 共同方法怎样开放贡献并可靠生效

用户要求先把管理细节作为待讨论事项，见本台账TB-35。全员父仓写权限已明确，贡献、审阅、试用、发布、通知采用及分歧处理尚未定成新流程；也需避免AI把主分支上的候选维护稿提前当作已采用规范。现有0.3.0方法包保持。

## 当前前端草图

[18号可点击草图](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/18_Thoth%E5%89%8D%E7%AB%AF%E5%8D%8F%E4%BD%9C%E8%8D%89%E5%9B%BE.html)将目标、事项、人与AI、下一步、结果和卡点连在同一张图上，顶部突出当前成员需要做什么；点字段或连线先查看具体出处，再预览带上下文的提问；[草图说明](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/18_Thoth%E5%89%8D%E7%AB%AF%E5%8D%8F%E4%BD%9C%E8%8D%89%E5%9B%BE.md)保存信息密度反馈、人和AI共用事实的设计及当前源码映射。以下UI-01—06仍是信息视角，不代表需要六套独立页面。18号已切换为固定提交的真实只读快照；阶段、事项及其状态均以18号固定来源快照为准，已完成项保留，离线文件自身不代表服务端接通；正式App、身份与首条登记工程证据见19／20号，首条登记增量已通过独立审计，真实多人接入仍待验证。用户明确页面每个业务信息都要有出处，子仓记录是依据入口；字段、个人动作、关系、统计及筛选均能追溯文件、版本、片段或计算过程，见[18号来源链](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/18_Thoth%E5%89%8D%E7%AB%AF%E5%8D%8F%E4%BD%9C%E8%8D%89%E5%9B%BE.md#repository-evidence)。

<a id="helix-system-design"></a>

## 从 HelixHarness 到 Thoth 的工程设计

**一件真实的事贯穿这套设计。** 在 FOFRelay 固定提交 `41b5378`，W-2 的方案仍归 jiwaiji，旧提议曾指向 jewel-lu，用户安排 zgq456 承接的审计另见 W-3。接手者问「我该找谁」时，需要先分清问的是方案还是审计。另一种问法是「为什么还不能试用 Thoth」，那就需要读取项目主导者登记的上线里程碑及其五个依赖。两种问题需要的证据范围完全不同。下列接口设计沿用原事项、现有 Git／原生权威和受托访问机制。完整方案中的后续工作均可按原议题分别验收。[26号设计理念](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#helix-adoption) · [18号真实转交案例](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/18_Thoth%E5%89%8D%E7%AB%AF%E5%8D%8F%E4%BD%9C%E8%8D%89%E5%9B%BE.md#handoff-data-ownership)

### 人和 AI 怎样拿到同一份选点依据

1. **选点先固定所见版本。** App 已有 `collaboration.context.get`。请求给出 `workspaceId / projectId / snapshotId / selection`；例如选择 `{kind:"item", itemId:"W-2", field:"owner"}`。daemon 按访问关系、工作区绑定和读取范围找到那份快照，再返回字段值、来源和版本变化。最初选了 A 项，切到 B 项后到达的旧响应应被丢弃。快照过期就提示刷新；同一项目有了新版本，旧回答仍说明当时依据，新版另取。复读与展开均走权限检查。[Thoth 固定版本读服务](https://gitee.com/jewel-lu/thoth-dev/blob/c1517c774902a74d09e07489eb4dd3a8361e9b29/source/thoth/packages/daemon/src/server/collaboration-map/collaboration-read-service.ts#L337)
2. **请求目的决定展开范围。** 选单个字段默认取值、记录情况、固定引用及该字段的缺口；引用可定位到项目、Git 版本、文件和行段。特别长、混有邻项的原文按需打开。选交接取该次交接及其责任依据；选统计须给参与计算的事项、状态、范围与规则；点「项目覆盖」才列该授权项目的完整读取范围。对显式超出预算的扩展保留遗漏说明与续读入口，这是后续服务端传输设计。普通预览先在选点显示层收敛，仍能回查原快照。上游的索引按阶段和材料用途加载；在 Thoth 中，检索词、相邻事项和工作分派都不能扩大读取授权。[上游加载协议](https://github.com/didi/helixharness/blob/5bde4b3865cc30f678d0ca939c0b6ccd1e069557/helixharness/reference/loading-protocol.md#L5-L48) · [Thoth 正式展示投影](https://gitee.com/jewel-lu/thoth-dev/blob/a234012b95ea746e1307e5f49cd8d24c8233f22d/source/thoth/packages/app/src/panels/collaboration-point-context.ts)
3. **三种输出有不同的发生条件。** 原账确实把所选状态标为 `blocked`，有可读的字段证据，才能标「原账记载受阻」。字段没写、来源没读到、原文存在但尚未展开、读取后源版本已改变，分别说明。建议动作由这些条件推导，例如「打开当时依据」「比较新版本」「核对缺失资料」。建议显示推导原因。打开建议、查看或提问都不改变负责人和原状态。人用的证据栏和 AI 预览使用同一个投影；真正发送和执行另循授权。[状态命令的口径](https://github.com/didi/helixharness/blob/5bde4b3865cc30f678d0ca939c0b6ccd1e069557/helixharness/commands/status.md#L19-L43) · [逐仓检查实现](https://github.com/didi/helixharness/blob/5bde4b3865cc30f678d0ca939c0b6ccd1e069557/helixharness/scripts/project_status.py#L66-L102)

### 选点之外的六个工程接点

| 对应工作 | 上游的实际办法 | Thoth 接到哪里、由谁负责 | 可执行的反例与代价 |
|---|---|---|---|
| 要求变化后接续，TB-07／10 | 修订时持锁核对预期 Spec、Tasks 内容摘要，把旧评审移入对应修订历史。[修订实现](https://github.com/didi/helixharness/blob/5bde4b3865cc30f678d0ca939c0b6ccd1e069557/helixharness/scripts/workflow.py#L874-L935) | 现有普通事项保留 itemRevision、要求版本和来源，回报注明观察到的版本。Git 项目由听到新决定且有权写入的一方，在下一项依赖动作前更新原事项及出处；普通验证或阻碍解除在此次收尾时更新。先检验有无额外提醒，再检验接收方开工能否发现这次更新。语义冲突交给有决定权的人。 | 用 TD-076 旧资料、新决定配旧待办、同版本新决定及待办各读一次。能辨认后两者的区别，再观察一次真实回复是否还需人工传话。登记与发现是两项独立验证。 |
| 证据效力，TB-11 | 比对封存的受审内容；测试区分内容漂移和原样打成新提交。[实现](https://github.com/didi/helixharness/blob/5bde4b3865cc30f678d0ca939c0b6ccd1e069557/helixharness/scripts/workflow.py#L1524-L1577) · [反例](https://github.com/didi/helixharness/blob/5bde4b3865cc30f678d0ca939c0b6ccd1e069557/helixharness/scripts/tests/test_workflow.py#L1407-L1463) | 当前 Thoth 的阶段回报分别引用要求、测试代码、整合验证、整体接受。拟对需要复审的高风险变更增加「受审范围、内容指纹、要求版本」；显示哪段还可沿用、哪段待有权者复审。维护范围的成本只在需要复审的任务承担。 | 仅换提交包装时保持原结论；同路径内容或要求变化时显示差异；不认识的外部依赖列未知。TD-079 的回放通过能与空的整体接受字段同时成立。 |
| 跨仓分工，TB-02／34 | 每个子作业有所有权、可读直接依赖、预期产物；父层核对回执属于本轮共同合同。[分派实现](https://github.com/didi/helixharness/blob/5bde4b3865cc30f678d0ca939c0b6ccd1e069557/helixharness/scripts/workspace.py#L676-L720) · [旧合同反例](https://github.com/didi/helixharness/blob/5bde4b3865cc30f678d0ca939c0b6ccd1e069557/helixharness/scripts/tests/test_workspace.py#L960-L972) | 项目主导者登记所需成果和依赖版本。各项目按既有权限在原账写带版本的回报，整合者汇总。个人桌面和 Thoth 内执行均以同一事项 ID 接续。 | 子仓 A 通过、B 缺回执时保留 A。共同接口变更时只重验受影响后继。对不可读项目只报告覆盖不完整，避免泄露名称和个数。 |
| 动作与显示分开恢复，TB-12／19 | 上游对「目录已归档、统计未收口」设专门恢复路径，跨会话可续原统计项。[条件](https://github.com/didi/helixharness/blob/5bde4b3865cc30f678d0ca939c0b6ccd1e069557/helixharness/workflows/single/archive.md#L5-L13) · [测试](https://github.com/didi/helixharness/blob/5bde4b3865cc30f678d0ca939c0b6ccd1e069557/helixharness/scripts/tests/test_metrics.py#L1332-L1358) | Git 先查共享 ref 与回报版本，再刷新草图；原生写入查原操作回执与期望修订。收到确认后再推进已处理版本。撤权会中止回读；无回执且结果不明时先对账。 | 注入「已登记交接、导出失败」，重试仅刷新；两步转交若只完成第一步，显示第二步待办。已发送、已读、已安排、已开工分别取证。 |
| 案例成为知识，TB-17／25／31 | 归档筛选跨需求仍适用的知识，展示具体修改建议。放弃知识写入仍可完成业务归档。[归档流程](https://github.com/didi/helixharness/blob/5bde4b3865cc30f678d0ca939c0b6ccd1e069557/helixharness/workflows/single/archive.md#L134-L150) | 教练先在原项目记录纠正、来源、反例和下次可检验的问题。第二个独立任务验证迁移后，进入父仓既有方法提案、发布与各项目采用流程。 | 记录「先找有效事项而非聊天链接」何时适用，用另一个项目检查接手者能否找到责任；反例随候选保留。安装版本、实际采用及真实收效分别记录。 |
| 用可比案例改方法，TB-21／32／35 | 可选平台把候选固定为独立提交，经选择后才评估。对比同组案例，官方演示有合成数据。[候选固定](https://github.com/didi/helixharness/blob/5bde4b3865cc30f678d0ca939c0b6ccd1e069557/helixharness-platform/evolution/candidate.py#L264-L276) · [实验入口](https://github.com/didi/helixharness/blob/5bde4b3865cc30f678d0ca939c0b6ccd1e069557/helixharness-platform/evolution/service.py#L269-L305) | 先复用原项目的固定案例和验收，保存旧版、候选版、同一输入和期望判断。记录模型/客户端、权限、上下文预算和人工提示次数；对照失败样本，再决定是否发布。 | W-2 用于改方法，再留另一个公开或脱敏案例检验迁移。读取字节减少只能证明包变小。真人是否少追问、误判是否减少、是否值得额外维护，需要后续观察。 |

**建设次序。** 第一段沿 TD-080 交付字段读取、证据展开与同源预览，在旧快照、缺字段、有来源的受阻、升版和跨项目切换上验收。第二段用 TD-079 的版本回放和 TD-078 的真实转交，把部分成功后的恢复、失效范围与跨仓回执逐项实测。第三段才用相同输入对比旧方法与候选方法，观察真人是否减少追问。后两段沿原议题安排，不增加 MS-026 的五项现场条件。真实 OAuth、共享部署、权限过滤通知和外部桌面接入分别保留其验收边界。研究采用固定源码和上游测试断言；本团队的运行结果单列于工程记录。[原生协作版本语义](https://gitee.com/jewel-lu/thoth-dev/blob/c1517c774902a74d09e07489eb4dd3a8361e9b29/source/thoth/.agent-os/designs/teambuddy-native-collaboration.md) · [原事项的更新发现建议](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/18_Thoth%E5%89%8D%E7%AB%AF%E5%8D%8F%E4%BD%9C%E8%8D%89%E5%9B%BE.md#notification-loop)

<a id="helix-field-check"></a>

## 七项设计在 Thoth 到了哪一步

- 围绕选点读资料。正式 Web 的证据栏和 AI 提问预览共用所见快照的投影。EV-092 实跑浏览器、daemon 和 Client；离线 W-2.owner 预览也从 18,442 降到 1,390 字节。[正式选点投影](https://gitee.com/jewel-lu/thoth-dev/blob/469c6a8fc7e55fb4f9c817c600871e3680850fc6/source/thoth/packages/app/src/panels/collaboration-point-context.ts) 仍待现场验证的是，实际接手者能否从页面选对人、选对下一步；服务端能否只取预算内的下一层。过去的预览未调用模型。
- 新要求与旧回报。原生事项的回报关联当时的事项与要求版本，能展示要求漂移。Git 模式保留原提议与后续决定。 还要观察接收者能否不经传话发现新决定，以及系统能否指出受影响的后继依据。
- 一次通过有多大效力。TD-076 提案、审阅、分支实现、整合和验收有各自的固定引用。[原实现审阅](https://gitee.com/jewel-lu/thoth-dev/blob/469c6a8fc7e55fb4f9c817c600871e3680850fc6/source/thoth/.agent-os/designs/teambuddy-member-lookup-review.md) 普通事项缺一条关联「本轮送审范围、审阅人、结论」的记录。只换提交包装时原结论能否沿用、改了被审内容后谁须复核，仍缺通用实现。
- 跨仓是否能继续。Git 快照能读取两个真实项目，服务端逐项目查权限；查不全时有覆盖说明。 还要验证共同接口变了以后，父层能否保留独立完成项，仅提醒依赖该接口的子项提供新回执。
- 动作成功但响应或显示失败。原生写入按经办人、命令号和完整内容识别重放；丢响应后可用原号查回执。[原生读回](https://gitee.com/jewel-lu/thoth-dev/blob/469c6a8fc7e55fb4f9c817c600871e3680850fc6/source/thoth/packages/daemon/src/server/team-identity/native-collaboration-service.ts) Git 远端可见、派生页刷新、目标端发现、对方已读各要自己的证据。
- 教练的经验能否教给下一位。父仓已有纠正、反例、候选方法、发布与回退，18 号有两次新 AI 冷读和 zgq 的真实合并案例。 要验证带教效果，还须观察一个没听过答案的新 AI 在第二个任务中判断对了什么、还要问什么。正式页面的教练按钮目前给提问预览。
- 方法改版是否有效。可以复用上面的固定案例。Thoth 的 Clarify／Loop 已有自身的固定验收。 对两种协作方法还缺相同输入、权限和资源下的对照，也缺真实成员花费的时间。

## 从上游反例走到我们的验收

## 页面和 AI 共用哪些事实，事实变了怎么办（TD-080）？

Helix 的评测平台把可计入的事实交给首页和 AI，两边能算出相同摘要。测试放入一份重复事件、一份有效记录，双方只计后一份；再增加一份有效记录，页面撤下旧解读，磁盘可回查原解读。原始记录残缺、没有被允许读取、据此计算出的结论过期，需要给读者不同解释。Thoth 可沿 `projectId + snapshotId + selection` 取证，把依赖的字段及有出处的交接一起给人和 AI；以后若缓存解读，还应绑定所用事实及读取权限，收窄权限时重新授权。首个真实例子是 FOFRelay W-3，一边写「开工」，另一边已经提交阶段反馈、请 jiwaiji 阅读。阅读提议能佐证有新动作，当事人是否接受仍须回到接续记录。若只读到一边或两条记录没有可比版本，只给已查到的事实及缺口。[上游事实摘要](https://github.com/didi/helixharness/blob/5bde4b3865cc30f678d0ca939c0b6ccd1e069557/helixharness-platform/eval/usage_ai.py#L292-L328) · [页面与 AI 的反例](https://github.com/didi/helixharness/blob/5bde4b3865cc30f678d0ca939c0b6ccd1e069557/helixharness-platform/eval/tests/test_dashboard_scope.py#L24-L74) · [18号真实来源](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/18_Thoth%E5%89%8D%E7%AB%AF%E5%8D%8F%E4%BD%9C%E8%8D%89%E5%9B%BE.md#multiple-projects)

## 什么阶段才该要求什么证据（TB-08／11）？

插件按事项的实际阶段检查材料。单仓写了 implemented 而核验报告缺失或为空时发出提示；规划阶段缺报告正常，父层也不会替各子仓索要同一份文件。这是返回成功的提示器，有一个非空报告就可能通过。对 Thoth 的首发目标，登记了期限即可显示为焦点；声称真实 OAuth 通过则需要目标站点的回调和授权结果。未来应在对应阶段核对证据类型与范围，由有权的验收者判断内容。涉及返工时，在同一轮固定受审内容，分别回答符合目标、是否有实现问题；上一轮意见供诊断，本轮审阅可以在最终验收报告形成前开始。[上游阶段检查](https://github.com/didi/helixharness/blob/5bde4b3865cc30f678d0ca939c0b6ccd1e069557/helixharness/templates/harness/spec-sync-check.py.tpl#L10-L32) · [上游审阅输入](https://github.com/didi/helixharness/blob/5bde4b3865cc30f678d0ca939c0b6ccd1e069557/helixharness/skills/code-review/SKILL.md#L66-L142)

## 执行换端后，谁还可以推进当前事项（TB-09／12）？

插件让两个宿主把相同动作接到同一份合同，入口核对当前会话绑定的代码根。测试将五个实际 CLI 入口指到错误副本，项目目录保持空；同目录的路径别名可以通过。这里校验路径，运行版本还须单独核对。可选平台的另一个试验让旧 worker 超时、新 worker 领走同一作业，再让旧 worker 回报失败；SQLite 中新作业仍在运行。两种研究对象要分开。Thoth 可让桌面与受管执行引用同一原事项，为每次执行保存尝试编号和预期版本。迟到的提交可作为原作者的成果；更新当前执行必须匹配当前尝试。人的安排和签收沿各自有权入口。先在双执行端都可用的受控项目试「旧执行迟到／新执行继续／人的责任不变」，再决定是否推广。[上游宿主入口与测试](https://github.com/didi/helixharness/blob/5bde4b3865cc30f678d0ca939c0b6ccd1e069557/helixharness/scripts/tests/test_source_binding.py#L37-L69) · [过期执行者测试](https://github.com/didi/helixharness/blob/5bde4b3865cc30f678d0ca939c0b6ccd1e069557/helixharness-platform/bench/tests/test_scenario_runtime.py#L838-L870)

## 怎样知道教练真的教会了（TB-17／21）？

可选平台先用同一套独立检查分别跑已知有缺陷的版本和参考修正版。要修的行为在旧版应失败、新版应通过；要保留的行为两边都要通过。每条检查在独立副本运行。若参考版靠改测试材料才通过，案例无法证明修正有效。我们可以先拿 W-2「提议给 jewel-lu」与「方案仍归 jiwaiji」校准题目，再用未讲解的 W-3 考「谁审计、谁只获邀阅读、是否已经验收」。保留输入、可见信息、回答和定位到的原句。真实团队还应分清正常讨论、求助和补登记提醒，写明观察覆盖；上游合成汇总实测为四段中三段有采集、合计七轮，一段没有数据。七轮本身说明不了谁需要提醒。[校准反例](https://github.com/didi/helixharness/blob/5bde4b3865cc30f678d0ca939c0b6ccd1e069557/helixharness-platform/bench/tests/test_scenario_calibration.py#L301-L357) · [采集覆盖的反例](https://github.com/didi/helixharness/blob/5bde4b3865cc30f678d0ca939c0b6ccd1e069557/helixharness-platform/eval/tests/test_user_interactions.py#L62-L105)

## 审阅意见引用错材料，要重做哪一步（TB-11／19）？

平台的过程评审只准引用本阶段产物，结果评审要求覆盖每项要求并提供实现材料。假裁判提供越界引用时，测试只让裁判据原材料修复引用，保留执行产物。这给 W-3 一个清楚的验收界线：阶段报告能证明已有建议；声称真实接口和业务数据审计通过，还需要相应试验的获准依据。缺的是引用就补引用，缺的是验证就补验证。合法的引用仍要由审阅者读过并判断是否支持该结论。[上游引用范围](https://github.com/didi/helixharness/blob/5bde4b3865cc30f678d0ca939c0b6ccd1e069557/helixharness-platform/bench/scenario_judging.py#L292-L328) · [定向反例与复跑入口](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/01_logs/26%E5%8F%B7%E8%AE%BE%E8%AE%A1%E7%90%86%E5%BF%B5%E5%85%B1%E5%88%9B%E8%AE%B0%E5%BD%95.md#question-by-question)

这些结论来自 S67 原固定提交。插件负责本地工作流，可选平台另行负责评测；本轮在隔离环境复跑两者的定向用例。除已列的工程实证与草图外，跨仓依赖失效传播、双端迟到回报处理、教练迁移试验及实时解读缓存仍为候选。上线窗口继续按原五项现场条件计算。


<a id="first-release-and-upstream"></a>

## 首版聚焦、上游吸收与平台内AI

用户已登录正式前端，明确把益明反馈的前端改进交由本会话处理；益明继续站点来源及其他试用工作，工程CD-128生效。首版优先让团队稳定登录、看到当前进展和接续人、能核对出处与源版本；没有因为本轮脑洞增加首版门槛。具体任务仍用TD-080，不重建开发账。

- 真实衔接：前端承接安排先在工程2f4619d发布；益明AI在推送前检查发现更新，调用新程序读取原账，已在[frontend-takeover-1](https://gitee.com/jewel-lu/thoth-dev/blob/d7f79edde2b4c11be436c951eecd34c53c1e3931/source/thoth/.agent-os/run-log.md#td080-frontend-takeover-1)回复准确分工。本会话取得d7f79ed读回。双方没有由人搬运安排正文，但益明曾要求其AI检查更新，尚未证明无人提醒的桌面自动投递。原站点链接也已回复；用户更早已登录，因此不能把此次登录归功于自动问答链。
- 首屏改造依据：益明原现场测量及当前源码显示，身份说明、项目选择和查找同事占据进展之前的位置。用户刚才勾选了工具连接权限却找不到确认，实际是连接名称为空、所选Git项目不支持原生登记，按钮被禁用。进展应先出现，工具配置按需展开，不可用权限在控件旁说清理由，不能靠放开Git写入消除灰按钮。本会话取得身份页可访问树，但截图／操作桥超时；未声称重测完整作战图或已修改上线页面。
- 上游现状：官方开发分支agent/dev/mvp为a9ba727，记录的导入基线为6afe44c，固定比较只有1个提交、5份文档、没有产品代码。main是旧插件归档。值得吸收的是“源提交、构建身份、产物哈希、实际发布物真实旅程相互核对”的发布方法；上游任务完成记录不能覆盖我们的工程账。[官方固定比较](https://api.github.com/repos/SeeleAI/Thoth/compare/6afe44cbfc68895ff7f5be03a60524ae7e664d26...a9ba72794861942bc7836d7a44c586678a3f5a47)
- 吸收机制建议：分别记录上次看过和实际采用的版本，按发布阶段或相关修复检查；每次只取一个有价值、可验证的变更，在隔离分支比较。我们以快照导入并加source/thoth前缀，不能假设有可直接merge的共同历史。先保留基线与路径映射，利用基线blob作三方比较，记录冲突的语义；团队适配保留在既有身份、来源和协作模块，尽量缩小公共入口改动。独立核查Thoth直接上游与Paseo底层，原CURRENT／TODO不随上游覆盖。当前未合入上游、未建立定时器或重写历史。
- 平台AI建议：利用现有Provider／HarnessAdapter，帮助做会议准备、跨项目依赖排查、发布缺口解释、及时更新提醒、案例复盘和上游影响分析。确定性程序挑出相关变化与来源，模型提出有据判断，授权内的写入仍回原事项；模型不可用时保留待处理，不靠全仓反复喂模型。接入管理员CLI本身不产生所有项目权限；管理员个人助理与面向成员的共享助理需分开上下文，回答范围受提问人当前权限约束，不能把全权限会话复用于所有成员。
- 首版取舍建议：先完成进展、下一步、出处和来源时效；之后以只读跨项目助理做小范围试验。自动改派、自动改共同规范和跨项目管理写入不列为本轮首版要求。相关模块沿ARC-04／06／07与TB-08／09／14／15展开，尚未确定新接口或权限设计。

工程详细评估沿[原设计目录](https://gitee.com/jewel-lu/thoth-dev/blob/main/source/thoth/.agent-os/designs/teambuddy-upstream-and-portfolio-ai.md)维护；这里区分用户已决定的分工与待共创建议。

<a id="td079-programmatic-monitor"></a>
<a id="deterministic-coordination"></a>

## 及时写回与及时获知：确定性程序接住两端

用户已认可程序化收发闭环，并要求更新理念、复用原任务、分派实施，见[26号原则](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#deterministic-coordination)及[DEC-043](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/00_state/DECISIONS.md#dec-043)。益明已有无额外提醒写回、先写后投递和首次共享失败恢复的有限试验证据；这些成果保留，新闭环不能直接算通过。完整研究来源及先前建议见[19号方案](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md#td079-programmatic-monitor)。用户后续明确由本会话直接实施，见[DEC-044](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/00_state/DECISIONS.md#dec-044)；本机程序与子进程适配已验证，真实客户端递交和站点刷新仍分别待验。

- 分工：TD-079负责已捕获输入的待处理检查、AI原项写回与发布回执，以及接收方发现相关更新并取得处理线索；TD-083负责正式站取得已批准的源版本和刷新；TD-080负责首屏进展、来源版本及缺口呈现。TD-079本次程序化增量由zgq456的当前主会话直接实现，不分派子Agent；既有研究归属保留。益明／liuyiming继续统筹其他改造及TD-083；后续CD-128已将TD-080前端改进交本会话，不新增同义任务，也不把本会话变成其他任务的审批点。
- 工作路径：已捕获输入 → AI处理并更新原项 → 程序核对远端 → 接收端取得固定版本 → 在自然节点递交差异 → AI处理或回复 → 原记录和页面继续更新。原事项是业务事实源，检查结果及投递痕迹是派生／运行状态，不另造人工维护的消息工作账。
- 源版本与代码分开：自动取得已登记、已授权ref，直接读固定版本；不自动把远端代码合入工作分支。共同要求、个人分支进展和已接受成果分别解释；相关信息在代码合并前可流动，不赋予未审代码或AI建议正式权威。
- 触发：先用一种真实输入与一种客户端验证启动、恢复及阶段关键节点；压缩后按客户端能力补上下文。轮询作有限补充，无变化不调用模型或重复打扰；AI停止后保留待处理，下次开工恢复。客户端不支持或检查不可用时显示缺口，不声称已经递交。
- 防漏写：不能只依靠AI自行宣布“还有待补记录”。对已捕获输入保留独立凭据，再核对更新、明确无需更改或待澄清的处理结果；这些结果须指向原证据，程序不替AI判断语义正确。完全没有进入系统的线下安排属于输入覆盖缺口。
- 关键动作前：检查当前AI所用依据是否被相关的新要求、责任或证据取代。确实影响交付时先处理差异；无关变化不阻塞工作。发现、递交、处理、承接和完成不相互冒充，重复通知不重复执行，旧回执不覆盖新决定。
- 页面可见条件：TD-079已在正式读取器的来源清单内，原任务标准字段更新后可被提取。读取器读服务端本地绑定ref，Git push本身不会推进该ref。TD-083已有受控来源更新工具：准备固定提交的受限包→站点校验→比较预期旧值后推进服务ref→正常刷新页面，应复用而非重建。分别核验共享提交、服务端取得版本、刷新投影和页面选点；当前不能宣称新安排已经在正式站显示。
- 本次真实场景：原问题NTH-TD-082/site-entry-1先在工程86ed13a共享，后续已取得d7f79ed中的回复；用户在回复到达前已登录，不能计作该问答链完成登录。AI从“仍需人搬链接”发现缺口，用户确认方向并授权实施，本会话原先登记分派后，用户明确要求由本会话直接实现。原任务先更正执行安排，再实际开发，并用新程序核对这次改派的发布回执；没有把用户纠正包装为AI主动发现，也没有重新委派其他AI。
- 验收：沿原问题观察共享→接收方自动发现并得到差异→原处回复→请求方取得回复并打开站点；每段保留来源和实际观察，不补造已读。另验已捕获输入故意漏写、重复投递、断网恢复、工作分支落后、并发更新、撤权及客户端停机。受影响旧值可回看，失败不丢待办，未知不冒充最新；成员登录或新权限仍按实际需要处理。

工程唯一执行入口是[TD-079原任务](https://gitee.com/jewel-lu/thoth-dev/blob/main/source/thoth/.agent-os/todo.md)与[实施工作包](https://gitee.com/jewel-lu/thoth-dev/blob/main/source/thoth/.agent-os/designs/teambuddy-record-freshness-research.md)。本会话直接完成该增量的调查、实现、测试和共享核验；其他改造继续由益明按既定范围自主闭环，重大未定目标、权限或生产变更另按已有授权处理。先前“五项现场验收”不因此自动改数，共同方法0.3.0也不因设计更新自动发布新版。

当前可用程序与剩余缺口：

- 已实现：按登记ref发现记录变化，固定版本读取不合并代码；已捕获输入独立留凭据；明确已记录、无需更改、待澄清和待共享；复用原发布回执；提供启动／恢复、输入、工具阶段与收尾的客户端适配。运行痕迹留在忽略区，业务信息仍回原任务。
- 已验证：首轮11项真实Git仓及子进程检查通过，后续增加真实目录别名反例并修复，最终12项通过，涵盖旧分支、脏工作区、重复、漏写、推送被拒、并发改写、断网和状态损坏；Windows实际生成命令经过失败修正再验。本次用户指示已作为真实输入核对到共享提交，原账blob一致。
- 尚待现场：钩子配置需在客户端审阅信任后才会运行；生成配置与子进程通过不代表模型收到。site-entry-1与前端承接已有原处回复，接收触发范围见上；正式站须经TD-083工具取得新源后再核验页面。没有启动常驻进程、调度另一AI或更新18号草图。
- [工程实现及操作边界](https://gitee.com/jewel-lu/thoth-dev/blob/0e5fa348afd130216afff6f3be2c1d8b041669d7/source/thoth/docs/work-coordination.md) · [EV-106证据与未覆盖部分](https://gitee.com/jewel-lu/thoth-dev/blob/60cf59a4a4ee405a6ef9a1708aa35133f81cbebc/source/thoth/.agent-os/acceptance-report.md#nth-ev-106--td-079-local-deterministic-coordination)。本地程序通过不把TD-079整体改为完成，也不改变MS-026现场通过数。

下面保留Helix调研带来的输入一端约束，与接收端共同验收：

- Helix已有材料检查可借鉴：按阶段查应有证据、绑定受审内容、从失败步骤恢复。它不能发现完全未进入系统的新安排；“有一份报告”也不保证报告正确。
- 建议从受控输入开始：程序保留会议材料修订或工作事件及出处，AI判断含义并更新原事项，程序核对具体回执。不能仍依赖AI主动登记“待补记录”来发现它自己的遗漏。
- 页面分别展示：已接收待处理、原项待共享、共享后待刷新、检查不可用。时间用于提醒积压，状态依据内容版本和回执；没有观察到不等于没有问题。人与AI使用同一检查结果和出处。
- 原事项继续保存业务事实；输入凭据保存处理线索，检查结果是派生状态。重复和中断从原操作恢复，语义冲突交给有权者，监控不自动改负责人、要求或验收。
- 先接一种输入和现有自然检查点，验漏写、错误关联、共享／生成失败、迟到结果及监控停机。OpenHands的事件持久化、Flux的事件触发加周期对账可补充Helix；Beads的上下文刷新说明“提醒成功”与“业务写回成功”必须分开。详细固定来源列于19号。新方案不增加当前五项上线条件。

<a id="blueprint-reflection"></a>

## 回到蓝图：工程基础成立，真实协作还要接通

本轮由用户指出身份阶段仍显示进行中／实现完成／阻碍而触发复盘。对照原NTH账、AC-033及EV-082／083／085，身份实现与工程检查已有证据，真实Gitee和桌面客户端仍待配置联调；不能因安排登记增量通过审计，就把身份阶段整体标为通过。原账遗留的“窄屏待验”“继续已完成工作”已纠正，18重新读取原记录，完成项全部保留。

| 回看26号的原则 | 开发中实际看到什么 | 对后续的影响 |
|---|---|---|
| AI维护少量记录，程序稳定传递 | 程序能忠实传递过时的下一步；有来源不保证当前仍有效 | 更新事实时核对受影响的下一动作和证据说明；地图直接解释已做什么、还缺什么，长期蓝图引用实时入口 |
| 顺着真实工作，减少人的管理负担 | 本机权限、回执与读取边界已有工程证据；真实成员的操作负担尚未验证 | 测试通过不能替代人在实际工作中少提醒、少重复解释、容易接续 |
| 同一事项连接不同人的判断和AI执行 | 真实thoth-dev走Git读链；新写链只对已有原生Task，尚未接成同一件真实工作 | 继续保持唯一权威；不能用影子Task或自动迁移制造“已贯通” |
| 登记与执行分开，不搬固定岗位流程 | 原生Task创建依赖已确认执行合同；一般调查、讨论和安排未必需要启动执行 | TB-02／15需先讲清普通协作事项与可执行Task的关系；现有门禁不直接删除，也不把全部讨论硬套成合同 |

**真实试用安排：**用户已准备让同事用各自AI新建子项目；可沿CASE-02选一件正在发生的真实工作，让人的意图→AI更新原Git事项→地图展示有效目标、关键判断及出处、下一动作→全新AI只凭项目记录继续→成果与修正回原事项。观察人是否重复解释、是否提醒登记、后来者是否理解正确；有真实跨人协作再检验跨人接续，不制造签收。这个试验可以先验证现有Git过渡方式，不等待云端，也不能代替native写链或真实多人采用的验收。根据暴露的断点选择下一工程切片，暂不把“做完整native地图”当作已确定答案。

这次没有发现已验增量违反已确认边界；发现的是维护漂移与尚未接通的产品关系。五项焦点不变，不新增任务状态账或方法包；原技术案例见19／20，完整讨论来由见[共创记录](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/01_logs/26%E5%8F%B7%E8%AE%BE%E8%AE%A1%E7%90%86%E5%BF%B5%E5%85%B1%E5%88%9B%E8%AE%B0%E5%BD%95.md#identity-status-and-blueprint-reflection)。

**多人分支场景补核：**用户追问同一项目多人各拉分支时怎样记录和呈现。已有原则是项目／事项身份稳定，各自checkout或worktree隔离执行；当前18只读配置选定提交的原账，未自动汇总未合并分支。Git过渡期由各执行AI提供对应事项的进展与证据，整合AI先将记录纳入约定共享分支、再刷新视图；进展整合与代码合并分开。后续页面建议：不同事项分别显示，同一事项下并列各人的贡献／执行回报，关联分支与commit、结果和待协调点，整体验收单独判断。分支名不是工作身份，提交次数不等于进度，不能用最后一条回报覆盖所有参与者。Thoth直接接收多人进展、跨执行工作区映射仍需开发，当前recorded-only安排接口不冒充该能力；这个场景进入TB-02／15的下一步推演。

<a id="roles-and-method-updates"></a>

## 灵活的整合责任与共同方法送达

用户确认：整合由协作中按事项、阶段和情况指定的具体人负责，不固化为某个人或岗位；他的AI按已有授权调用现有work-deliver及接续技能。“整合AI”是当前承担的职责，无须另建常驻Agent。记录负责范围、当前承担者及实际安排依据；换人保留未完成整合与下一动作，常规回报不增加逐条人工确认。职责指定与仓库权限、业务验收权分别有依据；同一共享写入位置仍保持明确整合端。

父仓更新送达的诉求也已明确：让人和AI知道共同方法改了什么、为什么改，以及对当前工作的影响。具体项目的设计讨论、实践证据继续落在相应子项目；26／17研究源在TASE-006，父仓保存阅读副本，副本同步不等于发布新规范。可共用经验经核验与确认后进入父仓规范／Skill，Thoth引用更新说明与固定来源；不另维护一份规范正文。

建议复用已有method-release、work-resume及版本／采用记录补齐通路：维护AI随有意义的发布整理变更、理由、影响、采用动作和出处；Thoth给人显示相关更新，给AI在开工／接续时返回适用内容与项目所用版本。获知、发布、安装和实际采用分开，不凭“看到最新版本”推断已经生效，不打断所有在途工作强制升级。当前版本包可校验、项目采用可记载；自动送达、接口与实际客户端采用仍待开发验证。本轮只更新设计，不发布方法0.3.0的新版本。

范围及下一步建议集中在[19号完成范围核对](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md#completion-review)，并直接进入本页“开发方案”视图。具体执行状态仍从原NTH账查看，不新增一份任务状态清单。

<a id="branch-progress-flow"></a>

## 多人分支：工作记录怎样汇成共同进展（预期已确认，Git读链已验）

用户继续追问“每个人的工作记录不是在分支里？”答案是：**现场记录首先在各人的分支；团队共享原账是对这些事实的当前共同结论，地图读取该结论及其出处。**不能笼统说“都写同一条记录”，也不能让每个人另填一遍进度表。用户已确认进展可以先于代码合并，并要求作为后续验收条件；具体接口和自动化仍按实际交付核验。

| 位置与时机 | 保存什么 | 谁能看到、怎样进入地图 |
|---|---|---|
| 各人的本机工作区 | 正在修改的代码、过程记录、执行证据 | 未共享前不保证其他成员或Thoth可读；不凭沉默推断没有进展 |
| 各自功能分支的固定提交 | 该事项的阶段回报、所依据要求版本、成果和问题；详尽过程仍留原位置 | AI在需要协作的变化发生时共享获准范围内的分支提交；推送不等于自动登记进展 |
| 约定共享分支的原事项 | 整合后的有效目标、各贡献的回报与出处、待协调点、下一动作及整体验收状态 | 当前由整合AI读取固定来源、核对后更新；不必等待功能代码合并，不全量合并旧台账 |
| Thoth／18作战图 | 共享原账的投影、贡献出处和已知缺口 | 当前18由固定提交导出；本片已支持原事项多份有据回报及同版本上下文，自动采集分支与原生写链另验 |

一次最小交付可以是：执行AI在自己的分支保存“哪一事项／我依据哪个要求版本／做了什么／验证了什么／还差什么”，附记录路径和固定commit；整合AI读取这些证据，将协作相关事实更新到原事项，然后生成视图。若原仓已有对应记录字段就复用，不为这个推演另建文件体系。记录与代码在同一次提交也不必整体合并：整合AI只转入已核对的记录变更，并引用源commit。没有共享权限、没有可读提交或来源不足，就保留待同步及具体缺口，不把登记说成已完成。

Git过渡核对的是事项ID、有效要求的来源版本／commit，没有假定已经存在native Task数字revision。报告提交与被测代码提交可能不同，分别引用；只在未提交代码上跑过的检查不能自动算作已交付版本的证据。功能分支包含共享原账的某个旧版本和本分支新增记录，整合时只取新增回报并识别重复，不把后来同步下来的共享记录再次上报。

**推演示例：**同一“登录改造”中，小王在接口分支报告接口验证通过，小李在页面分支报告等待错误码约定。共享事项可同时展示这两份回报及各自出处，下一动作是对齐错误码；整体仍待联调，不能因小王完成就标为整项完成。这是页面与协作方式的例子，不是已发生的团队验收。

同一事项多人并行时，回报属于各人的贡献／执行，不争抢一个“最后更新者”字段。新回报基于旧要求时保留事实并标出差异，不自动推进当前验收；回报互相冲突时并列冲突与待判断点。修正应明确替代哪次原回报，不覆盖另一人的结果。共享分支后来合入功能分支，只是取得新的共同上下文；功能分支里旧版本的共享原账不能反过来覆盖更新的共同结论。责任转移与验收仍需要各自已有依据。

正式代码合并时仍要核对其附带的原账改动，避免旧状态随代码复活；共享原账在核对后发生变化时，整合AI重新核对受影响事项。证据定位使用仓库、固定commit和文件位置，不能只记会被删除或改写的分支名；清理分支前确保必要证据已进入共同版本或仍可取得。接取回报、合并代码、验证集成和业务验收各有实际依据，日常记录在已有授权内由AI完成，不增设逐条人工批准。

当前可执行的是由本次指定整合负责人及其AI有据汇总的Git过渡方式；Git多回报正式页面已有工程证据。尚缺自动触发、采集、原生并发进展接口、跨Workspace关联，以及相应原生写链页面。未来Thoth可让各AI直接登记同一事项的各次进展，代码仍在分支，服务端维护唯一正式状态；项目权威切换须另行对账，不能同时把Git和Thoth当两份正式进度。现有安排接口只验证“登记安排及回执”，不能代替上述进展机制。

**已确认验收：**功能分支尚未合并时，只合入进展记录的独立提交就能让地图展示双方贡献、差异和下一动作；逐项回到固定来源，不把分支通过当整体验收。具体正反例集中在[19号验收场景](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md#progress-before-merge-acceptance)。

## 当前聚焦与推进次序

用户已明确同意当前聚焦TB-02、03、08、09、15。这五项是当前确认的讨论重点；首轮只读切片另获实施授权，其他技术方案和后续推进次序仍为建议。根据新发现调整时，保留原编号与确认来由。

- 当前聚焦五条：TB-02共享事项与工作区、TB-03人和AI身份、TB-08桌面接入、TB-09内部执行、TB-15事项详情。先澄清共同对象、谁代表谁、两路如何围绕同一事项，再用同屏作战图与点信息提问检验是否自然；已有安排、要求变化与验收作为关联情境一起推演，不另开一堆并行事项。
- 随后衔接：在上述边界较清楚后展开正式动作、证据、入口、地图与可靠性等关联建设。身份、变更和恢复的必要约束现在就要带入，不表示可以到后期才补安全或一致性。
- 待触发：保留生态接入及其他问题，在真实场景或依赖就绪时展开；出现阻塞核心路径的新证据可提前。
- 持续探索：TB-29—33是贯穿建设的组织问题，可随真实经历讨论，不排在软件开发之后；当前不做的边界单独保留。

## 初始架构观察与边界（历史基线）

以下保存建账时的源码与页面观察，绑定 thoth-dev `100593a7563c78c05d1d96c2f15eeba589effa84`，不代表当前实现停留在此版本；当前进展回18及原NTH账，证据回19／20。初始前端曾在隔离本机环境查看首页、项目与新工作区入口，未运行真实Provider；当时共享云端、完整桌面接入及两路切换没有联通验收。下方架构图表达目标关系与初始改造判断，不用其框内标签代替当前开发状态。

已有受限 A1 历史证据：该提交报告六项测试通过；`packages/daemon/src/server/workspace-authority/a1-evidence.test.ts` 直接使用 WorkspaceAuthorityStore，以 client-A/B 字段验证决定存储、归因字段保存及重开 SQLite 后读取。它不等于正式双 RPC 客户端、daemon 进程重启或真实成员认证验收。本轮只读复核测试范围，没有重跑 Thoth 测试。

旧交接文档另有 DeepSeek loop、outbox 和 pilot 工作台的历史报告；保留其历史意义，版本和具体覆盖范围尚需对齐当前代码，不整体继承为当前验收结论。出处见[历史交接](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/00_specs/thoth%E4%BA%8C%E6%AC%A1%E5%BC%80%E5%8F%91_%E4%BA%A4%E6%8E%A5%E6%96%87%E6%A1%A3_%E4%BE%9B%E5%85%B1%E5%88%9B%E8%AE%A8%E8%AE%BA.md)。

本轮新建台账、两名子 Agent 只读复核覆盖与技术边界；用户随后将定位明确为teambuddy全局探索，原改造点保留，并新增五个开放命题及多视角查看。没有修改Thoth、团队规范或已发布Skill。旧阶段A草案作为技术起点保留，不自动成为当前开发承诺。

后续架构补充：沿用同一源码提交，三名子Agent只读核对文档、后端与前端。新增图中组件和八组调整是当前讨论稿；六个页面区域是信息布局推演，后四个可属于同一事项详情。主架构详见[04号](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/04_%E5%A4%9AAI%E5%8D%8F%E4%BD%9C%E5%B9%B3%E5%8F%B0%E6%9E%B6%E6%9E%84%E6%8B%86%E8%A7%A3.md#teambuddy-current-architecture)，当前源码与边界见[12号](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/12_Thoth%E8%BF%91%E6%9C%9F%E6%9E%B6%E6%9E%84%E4%B8%8E%E9%98%B6%E6%AE%B5A%E4%BA%A7%E5%93%81%E8%A6%81%E6%B1%82.md#teambuddy-adaptation)。此段记录当时的架构观察；后续实际实现与证据回到19／20号。

关系图补充：用户指出卡片不能清晰表达关系和依赖。本轮将整体关系、Thoth内部调用及关键改造依赖画成带方向与含义的连线图；图中目标关系仍为适配讨论稿，点击节点可回原组件／议题详情。图形数据与说明一同维护于本文件。

<!-- technical-audit:start -->
## 画图后的架构判断

本次核对原设计与已交付主仓`a7c96c1541857069bf043f31f8997e95eaf6fdb4`；普通协作AC-036证据保留，责任接续AC-037由EV-088补齐。三张细图已对照正式实现与独立审查修订，最终范围和未覆盖部分回19／20及原NTH账。图不新增一份执行状态账。

- 权威边界能成立：共同事项管理目标、要求与贡献，Task独占执行合同、运行和Review；它们同属一个Workspace权威分片。原生和Git按项目绑定选择，地图与快照只是派生读取，未发现这里必须再建一个管理服务或任务数据库的理由。
- 自然工作得以保留：普通讨论和桌面回报不必先造Task或选Provider；有真实平台执行时才关联已确认Task。当前回报仍是有归因的声明，不自动转移责任、宣布通过验收或抹去不同意见。
- 一致性有明确代价：核心纯函数负责数据和选点，状态前置条件集中在Workspace repository事务；这种集中便于原子性，后续新增动作仍须复用该入口，避免各传输端再各写一套规则。远端权限查询与本机提交的时间窗口应如实保留，不能画成跨系统原子事务。
- 恢复与容量需要同时看：幂等回执和固定快照让断线、修正与旧上下文可解释；每项历史、关联和快照都有容量。容量到限应明确提示，后续需讨论长期事项归档；全项目超限已有按itemIds收窄API，当前App尚无枚举／选择入口；Task投影超限保留pin并标projection_limit，投影缺失标task_missing，不能伪装成已经读过。
- 工程仍未替代真实采用：真实OAuth与桌面连接、第二位成员、跨Workspace、项目级迁移、完整交接／验收动作与云端恢复分别待验。父仓开发者权限与共同方法管理的讨论TB-35保持原义，本图不代替其决定。

<!-- technical-audit:end -->

<!-- diagrams:start -->
```json
[
{
  "id": "team-relations",
  "title": "teambuddy：共同状态与两路执行",
  "size": [1140, 760],
  "nodes": [
    {"id": "knowledge", "ref": "SYS-01", "box": [30, 200, 260, 90], "title": "真实沟通与共同知识", "lines": ["会议 · Wiki · 纪要", "来源不会自动成为正式决定"], "kind": "external"},
    {"id": "methods", "ref": "SYS-02", "box": [830, 35, 260, 86], "title": "父项目 teambuddy", "lines": ["项目登记 · 规范 · Skill", "本地已建，平台登记待接"], "kind": "existing"},
    {"id": "web", "ref": "SYS-04", "box": [430, 35, 280, 86], "title": "人的工作台与作战地图", "lines": ["看进展、卡点与下一步", "从同一正式状态派生"], "kind": "adapt"},
    {"id": "authority", "ref": "SYS-03", "box": [425, 305, 290, 110], "title": "Thoth 共享协作服务", "lines": ["正式事项 · 有效要求 · 决定", "责任 · 证据 · 验收", "已有内核，共享适配待做"], "kind": "adapt"},
    {"id": "desktop", "ref": "SYS-05", "box": [30, 485, 260, 90], "title": "个人＋桌面 AI", "lines": ["原会话自主执行", "主动读取、登记、回报"], "kind": "external"},
    {"id": "managed", "ref": "SYS-06", "box": [830, 305, 260, 110], "title": "Thoth 内部执行", "lines": ["CLI／Provider · 明确授权", "已有内部路径", "共享接续尚待验证"], "kind": "existing"},
    {"id": "repos", "ref": "SYS-07", "box": [425, 650, 290, 85], "title": "独立子仓与工程工具", "lines": ["代码 · 文档 · 提交 · 检查", "各自保有原始成果事实"], "kind": "external"}
  ],
  "edges": [
    {"source": "knowledge", "target": "authority", "label": ["来源与授权登记"], "points": [[290, 245], [350, 245], [350, 335], [425, 335]], "label_at": [350, 294], "kind": "work", "both": false},
    {"source": "methods", "target": "authority", "label": ["项目登记映射", "待接"], "points": [[830, 80], [770, 80], [770, 280], [670, 280], [670, 305]], "label_at": [770, 225], "kind": "work", "both": false},
    {"source": "web", "target": "authority", "label": ["正式命令"], "points": [[520, 121], [520, 305]], "label_at": [480, 215], "kind": "work", "both": false},
    {"source": "authority", "target": "web", "label": ["状态／回执"], "points": [[630, 305], [630, 121]], "label_at": [675, 215], "kind": "work", "both": false},
    {"source": "desktop", "target": "authority", "label": ["主动查询／回报"], "points": [[290, 515], [350, 515], [350, 385], [425, 385]], "label_at": [350, 450], "kind": "work", "both": false},
    {"source": "authority", "target": "desktop", "label": ["上下文／回执"], "points": [[470, 415], [470, 540], [290, 540]], "label_at": [388, 540], "kind": "work", "both": false},
    {"source": "authority", "target": "managed", "label": ["授权调度"], "points": [[715, 345], [830, 345]], "label_at": [773, 329], "kind": "work", "both": false},
    {"source": "managed", "target": "authority", "label": ["运行回报"], "points": [[830, 390], [715, 390]], "label_at": [773, 409], "kind": "work", "both": false},
    {"source": "desktop", "target": "repos", "label": ["代码／成果"], "points": [[160, 575], [160, 690], [425, 690]], "label_at": [285, 690], "kind": "work", "both": true},
    {"source": "managed", "target": "repos", "label": ["代码／成果"], "points": [[960, 415], [960, 690], [715, 690]], "label_at": [850, 690], "kind": "work", "both": true},
    {"source": "repos", "target": "authority", "label": ["版本与证据引用"], "points": [[570, 650], [570, 415]], "label_at": [570, 595], "kind": "work", "both": false},
    {"source": "methods", "target": "desktop", "label": ["方法版本 → 个人AI"], "points": [[960, 35], [960, 10], [15, 10], [15, 530], [30, 530]], "label_at": [190, 25], "kind": "method", "both": false},
    {"source": "methods", "target": "managed", "label": ["方法版本"], "points": [[960, 121], [960, 305]], "label_at": [960, 220], "kind": "method", "both": false},
    {"source": "repos", "target": "methods", "label": ["反馈／教练候选"], "points": [[715, 715], [1110, 715], [1110, 80], [1090, 80]], "label_at": [1010, 715], "kind": "method", "both": false}
  ],
  "note": "实线是工作信息与调用，虚线是方法与学习反馈；箭头不是固定流程。个人桌面AI主动接入，图中没有平台远控桌面会话的调度线。"
},
{
  "id": "thoth-relations",
  "title": "Thoth：沿同一正式内核适配共享协作",
  "size": [1140, 770],
  "boundary": [15, 145, 1110, 420],
  "nodes": [
    {"id": "entry", "ref": "ARC-06", "box": [370, 20, 400, 80], "title": "Web／桌面工具／来源连接", "lines": ["通过现有client＋protocol扩展正式接入"], "kind": "external"},
    {"id": "auth", "ref": "ARC-02", "box": [30, 190, 280, 90], "title": "成员、AI委托与项目访问", "lines": ["扩展现有auth／session", "不再以clientId替代成员"], "kind": "adapt"},
    {"id": "api", "ref": "ARC-03", "box": [410, 190, 310, 90], "title": "统一正式命令与查询", "lines": ["daemon领域动作", "登记安排 · 修订要求 · 回报"], "kind": "adapt"},
    {"id": "query", "ref": "ARC-07", "box": [830, 190, 280, 90], "title": "跨项目查询与订阅", "lines": ["地图、详情、待我关注", "派生状态，不独立生效"], "kind": "adapt"},
    {"id": "execution", "ref": "ARC-04", "box": [30, 390, 280, 90], "title": "两路执行契约与校验", "lines": ["共同事项与真实Task关联", "生命周期分开表达"], "kind": "adapt"},
    {"id": "core", "ref": "ARC-01", "box": [410, 390, 310, 115], "title": "同一 Workspace 权威", "lines": ["共同事项 · 回报 · 关联", "Task · 合同 · 执行 · Review", "同一分片，职责分开"], "kind": "existing"},
    {"id": "store", "ref": "ARC-08", "box": [830, 390, 280, 115], "title": "现有持久化基础", "lines": ["SQLite权威 · catalog · blobs", "保留唯一状态位置", "归属映射与迁移仍待验证"], "kind": "existing"},
    {"id": "desktop", "ref": "TB-08", "box": [30, 650, 280, 85], "title": "个人桌面 AI", "lines": ["自主管理会话与执行", "外部正式接口待接"], "kind": "external"},
    {"id": "provider", "ref": "SYS-06", "box": [410, 650, 310, 85], "title": "内部 Orchestrator／Harness", "lines": ["调用具体CLI／Provider", "保留已有运行与恢复路径"], "kind": "existing"},
    {"id": "recovery", "ref": "ARC-08", "box": [830, 650, 280, 85], "title": "可靠性贯穿全部动作", "lines": ["版本 · 幂等 · 回执 · 恢复", "不是其他改完后再补"], "kind": "constraint"}
  ],
  "edges": [
    {"source": "entry", "target": "auth", "label": ["请求与来源"], "points": [[370, 60], [170, 60], [170, 190]], "label_at": [235, 120], "kind": "work", "both": false},
    {"source": "auth", "target": "api", "label": ["身份／范围"], "points": [[310, 235], [410, 235]], "label_at": [360, 215], "kind": "work", "both": false},
    {"source": "api", "target": "core", "label": ["领域动作"], "points": [[540, 280], [540, 390]], "label_at": [515, 335], "kind": "work", "both": false},
    {"source": "core", "target": "api", "label": ["结果／回执"], "points": [[620, 390], [620, 280]], "label_at": [660, 335], "kind": "work", "both": false},
    {"source": "api", "target": "query", "label": ["查询／订阅"], "points": [[720, 235], [830, 235]], "label_at": [775, 215], "kind": "work", "both": false},
    {"source": "core", "target": "query", "label": ["事实投影"], "points": [[720, 425], [780, 425], [780, 330], [900, 330], [900, 280]], "label_at": [900, 330], "kind": "work", "both": false},
    {"source": "core", "target": "store", "label": ["事务与引用"], "points": [[720, 470], [830, 470]], "label_at": [775, 451], "kind": "work", "both": true},
    {"source": "core", "target": "execution", "label": ["执行契约"], "points": [[410, 425], [310, 425]], "label_at": [360, 406], "kind": "work", "both": false},
    {"source": "execution", "target": "core", "label": ["结果校验"], "points": [[310, 460], [410, 460]], "label_at": [360, 483], "kind": "work", "both": false},
    {"source": "desktop", "target": "execution", "label": ["经鉴权正式接口", "主动回报"], "points": [[125, 650], [125, 480]], "label_at": [125, 585], "kind": "work", "both": false},
    {"source": "execution", "target": "desktop", "label": ["上下文／回执"], "points": [[230, 480], [230, 650]], "label_at": [235, 530], "kind": "work", "both": false},
    {"source": "execution", "target": "provider", "label": ["内部调度 ↔ 运行回报"], "points": [[290, 480], [290, 610], [560, 610], [560, 650]], "label_at": [465, 610], "kind": "work", "both": true}
  ],
  "note": "这是目标总体关系，保留原设计依赖；当前实现细节见写入／读取／对象三图。共同事项与执行Task职责分开，蓝色指既有基础而非新增功能均已验收。虚线框不要求拆微服务；查询、订阅和证据访问均需独立核权，共享部署与完整两路执行仍待验。"
},
{
  "id": "thoth-dependencies",
  "title": "改造依赖：哪些能力需要先讲清",
  "size": [1140, 590],
  "nodes": [
    {"id": "objects", "ref": "ARC-01", "box": [40, 35, 280, 75], "title": "ARC-01 共享归属", "lines": ["项目／共同事项／执行环境"], "kind": "adapt"},
    {"id": "identity", "ref": "ARC-02", "box": [430, 35, 280, 75], "title": "ARC-02 身份与委托", "lines": ["谁调用、替谁、作用范围"], "kind": "adapt"},
    {"id": "evidence", "ref": "ARC-05", "box": [820, 35, 280, 75], "title": "ARC-05 依据与验收", "lines": ["输入版本／成果／接受"], "kind": "adapt"},
    {"id": "commands", "ref": "ARC-03", "box": [430, 210, 280, 75], "title": "ARC-03 正式动作", "lines": ["登记／变更／接续"], "kind": "adapt"},
    {"id": "connectors", "ref": "ARC-06", "box": [40, 395, 280, 75], "title": "ARC-06 多入口接入", "lines": ["Web／桌面／Wiki／Skill"], "kind": "adapt"},
    {"id": "projection", "ref": "ARC-07", "box": [430, 395, 280, 75], "title": "ARC-07 地图投影", "lines": ["跨项目汇总与详情"], "kind": "adapt"},
    {"id": "execution", "ref": "ARC-04", "box": [820, 395, 280, 75], "title": "ARC-04 两路执行", "lines": ["内部与外部回报契约"], "kind": "adapt"},
    {"id": "recovery", "ref": "ARC-08", "box": [40, 520, 1060, 55], "title": "ARC-08 可靠性与切换贯穿全部改造", "lines": ["版本／幂等／恢复／权限边界；TB-20上游兼容同样持续核验"], "kind": "constraint"}
  ],
  "edges": [
    {"source": "objects", "target": "commands", "label": ["稳定归属"], "points": [[180, 110], [180, 160], [480, 160], [480, 210]], "label_at": [300, 160], "kind": "depends", "both": false},
    {"source": "identity", "target": "commands", "label": ["授权语义"], "points": [[570, 110], [570, 210]], "label_at": [620, 160], "kind": "depends", "both": false},
    {"source": "commands", "target": "connectors", "label": ["复用正式动作"], "points": [[430, 250], [180, 250], [180, 395]], "label_at": [180, 330], "kind": "depends", "both": false},
    {"source": "commands", "target": "projection", "label": ["统一业务含义"], "points": [[570, 285], [570, 395]], "label_at": [640, 340], "kind": "depends", "both": false},
    {"source": "commands", "target": "execution", "label": ["统一执行入口"], "points": [[710, 250], [850, 250], [850, 395]], "label_at": [810, 285], "kind": "depends", "both": false},
    {"source": "evidence", "target": "execution", "label": ["依据与结果契约"], "points": [[960, 110], [960, 395]], "label_at": [990, 330], "kind": "depends", "both": false}
  ],
  "note": "箭头为“前置语义 → 使用它的能力”，只保留关键设计依赖，不是开发排期。ARC-04与05需要一起推演；对象、授权和恢复约束也共同作用于地图与所有入口。"
},
{
  "id": "thoth-write",
  "title": "正式写入：一次操作怎样成为可恢复的共同记录",
  "size": [1250, 795],
  "nodes": [
    {"id": "actor", "ref": "MOD-01", "box": [30, 35, 320, 100], "title": "① 人或受托 AI", "lines": ["已有安排／真实工作回报", "人的责任始终可追溯"], "kind": "external"},
    {"id": "transport", "ref": "MOD-02", "box": [465, 35, 320, 100], "title": "② Client ／ RPC ／ MCP", "lines": ["同一命令契约与应用路径", "入口不直写数据库"], "kind": "existing"},
    {"id": "identity", "ref": "MOD-03", "box": [900, 35, 320, 100], "title": "③ 身份与项目授权", "lines": ["当前仓库写权限＋原生绑定", "AI按动作授权 record／handoff"], "kind": "existing"},
    {"id": "application", "ref": "MOD-04", "box": [900, 235, 320, 100], "title": "④ 应用用例", "lines": ["实际登记者／来源安排者／负责人", "三者分开；提交前后核权"], "kind": "candidate"},
    {"id": "pure", "ref": "MOD-05", "box": [465, 235, 320, 100], "title": "⑤ 纯数据契约与函数", "lines": ["严格schema／命令与结果一致", "纯事实推导，无网络或存储"], "kind": "candidate"},
    {"id": "fence", "ref": "MOD-04", "box": [30, 235, 320, 100], "title": "⑥ 提交前本机围栏", "lines": ["绑定、Workspace、令牌仍有效", "远端核权有实际时点边界"], "kind": "candidate"},
    {"id": "transaction", "ref": "MOD-06", "box": [30, 435, 320, 120], "title": "⑦ 同 Workspace 事务", "lines": ["责任修订独立CAS；回报可并列", "共同记录＋回执一起提交"], "kind": "candidate"},
    {"id": "receipt", "ref": "MOD-10", "box": [465, 435, 320, 120], "title": "⑧ 原操作的可查回执", "lines": ["操作号＋登记者所属成员＋完整负载", "同号同内容复用，变内容冲突"], "kind": "candidate"},
    {"id": "return", "ref": "MOD-03", "box": [900, 435, 320, 120], "title": "⑨ 返回前再次核权", "lines": ["已提交后失权：结果未知", "不能宣称未写，不能换号重试"], "kind": "candidate"},
    {"id": "recover", "ref": "MOD-10", "box": [465, 655, 320, 100], "title": "断线与重试回到同一操作", "lines": ["权限恢复后先查原 commandId", "无写入副作用的回执查询"], "kind": "candidate"}
  ],
  "edges": [
    {"source": "actor", "target": "transport", "label": ["已有授权的记录"], "points": [[350, 85], [465, 85]], "label_at": [407, 85], "kind": "work", "both": false},
    {"source": "transport", "target": "identity", "label": ["统一入口"], "points": [[785, 85], [900, 85]], "label_at": [842, 85], "kind": "work", "both": false},
    {"source": "identity", "target": "application", "label": ["通过才进入"], "points": [[1060, 135], [1060, 235]], "label_at": [1120, 185], "kind": "work", "both": false},
    {"source": "application", "target": "pure", "label": ["校验同一负载"], "points": [[900, 285], [785, 285]], "label_at": [842, 285], "kind": "work", "both": false},
    {"source": "pure", "target": "fence", "label": ["准备提交"], "points": [[465, 285], [350, 285]], "label_at": [407, 285], "kind": "work", "both": false},
    {"source": "fence", "target": "transaction", "label": ["事务内再核对"], "points": [[190, 335], [190, 435]], "label_at": [260, 385], "kind": "work", "both": false},
    {"source": "transaction", "target": "receipt", "label": ["原子保存"], "points": [[350, 495], [465, 495]], "label_at": [407, 495], "kind": "work", "both": false},
    {"source": "receipt", "target": "return", "label": ["返回结果"], "points": [[785, 495], [900, 495]], "label_at": [842, 495], "kind": "work", "both": false},
    {"source": "return", "target": "recover", "label": ["回执丢失／失权"], "points": [[1060, 555], [1060, 705], [785, 705]], "label_at": [985, 705], "kind": "work", "both": false},
    {"source": "recover", "target": "receipt", "label": ["查询原结果"], "points": [[625, 655], [625, 555]], "label_at": [690, 605], "kind": "work", "both": false}
  ],
  "note": "普通记录基线为a81c31a与EV-087；责任安排增量已进入同一写链，a7c96c1／EV-088保存AC-037工程验收。五类普通记录与六类责任接续共用服务、事务和回执，AI动作授权分别检查。图中围栏不是跨Gitee与SQLite的分布式事务：本机失权在提交与返回处复核，远端权限按实际请求时点查询。登记不会创建Task、批准合同、启动Provider或完成业务验收。"
},
{
  "id": "thoth-read",
  "title": "同源读取：屏幕看到的版本，也是 AI 取得的上下文",
  "size": [1250, 800],
  "nodes": [
    {"id": "human", "ref": "MOD-11", "box": [30, 35, 320, 100], "title": "人：正式 App 与字段选点", "lines": ["记录、修正链、漂移和出处", "换账号／项目清除旧结果"], "kind": "external"},
    {"id": "request", "ref": "MOD-02", "box": [465, 35, 320, 100], "title": "统一读取入口", "lines": ["项目＋Workspace＋选点", "选点携带所见 snapshotId"], "kind": "existing"},
    {"id": "ai", "ref": "MOD-01", "box": [900, 35, 320, 100], "title": "AI：Client 或 MCP 查询", "lines": ["同一范围、同一来源语义", "提问预览不等于调用模型"], "kind": "external"},
    {"id": "native", "ref": "MOD-06", "box": [30, 245, 320, 100], "title": "原生权威记录", "lines": ["事项／责任安排／回报／Task关联", "回执是真实来源，不伪造commit"], "kind": "candidate"},
    {"id": "route", "ref": "MOD-03", "box": [465, 245, 320, 100], "title": "授权与来源绑定", "lines": ["原生 thoth ／ 既有 Git", "按项目取一条正式来源"], "kind": "existing"},
    {"id": "git", "ref": "MOD-09", "box": [900, 245, 320, 100], "title": "既有 Git 原账", "lines": ["登记路径＋固定ref＋文件范围", "解析真实文件／片段／多回报"], "kind": "existing"},
    {"id": "nativeSnapshot", "ref": "MOD-07", "box": [30, 455, 320, 100], "title": "原生固定快照", "lines": ["安排状态／来源／个人关注同源", "保留历史回报与所见Task版本"], "kind": "candidate"},
    {"id": "context", "ref": "MOD-07", "box": [465, 455, 320, 100], "title": "选择所见快照中的信息", "lines": ["不偷换成后来最新数据", "未展开的历史按固定原ID取证"], "kind": "candidate"},
    {"id": "gitSnapshot", "ref": "MOD-09", "box": [900, 455, 320, 100], "title": "Git 固定快照", "lines": ["commit／片段与解析结果", "原有v1意义与字节兼容"], "kind": "existing"},
    {"id": "response", "ref": "MOD-03", "box": [465, 665, 320, 100], "title": "返回前权限与绑定复核", "lines": ["过期／淘汰／失权明确不可用", "引用未读取：如实保留未核验"], "kind": "existing"}
  ],
  "edges": [
    {"source": "human", "target": "request", "label": ["选点／刷新"], "points": [[350, 85], [465, 85]], "label_at": [407, 85], "kind": "work", "both": false},
    {"source": "ai", "target": "request", "label": ["结构化查询"], "points": [[900, 85], [785, 85]], "label_at": [842, 85], "kind": "work", "both": false},
    {"source": "request", "target": "route", "label": ["实际核权"], "points": [[625, 135], [625, 245]], "label_at": [685, 190], "kind": "work", "both": false},
    {"source": "route", "target": "native", "label": ["原生项目"], "points": [[465, 295], [350, 295]], "label_at": [407, 295], "kind": "work", "both": false},
    {"source": "route", "target": "git", "label": ["Git项目"], "points": [[785, 295], [900, 295]], "label_at": [842, 295], "kind": "work", "both": false},
    {"source": "native", "target": "nativeSnapshot", "label": ["只读派生"], "points": [[190, 345], [190, 455]], "label_at": [250, 400], "kind": "work", "both": false},
    {"source": "git", "target": "gitSnapshot", "label": ["固定来源读取"], "points": [[1060, 345], [1060, 455]], "label_at": [1135, 400], "kind": "work", "both": false},
    {"source": "nativeSnapshot", "target": "context", "label": ["保留原版本"], "points": [[350, 505], [465, 505]], "label_at": [407, 505], "kind": "work", "both": false},
    {"source": "gitSnapshot", "target": "context", "label": ["保留原版本"], "points": [[900, 505], [785, 505]], "label_at": [842, 505], "kind": "work", "both": false},
    {"source": "context", "target": "response", "label": ["回到原入口"], "points": [[625, 555], [625, 665]], "label_at": [690, 610], "kind": "work", "both": false}
  ],
  "note": "原生来源是Workspace中真实命令与回执，Git来源是仓库固定版本；共同的是来源、权限和固定上下文原则，数据不会被混成第二套可写看板。原生快照过期必须明确刷新，不能以最新内容冒充旧选点。完整项目超限时API支持按itemIds收窄；当前App尚无相应枚举／选择入口。"
},
{
  "id": "thoth-objects",
  "title": "对象与权威：共同事项承接协作，真实 Task 承接执行",
  "size": [1250, 805],
  "nodes": [
    {"id": "registry", "ref": "MOD-09", "box": [30, 35, 320, 100], "title": "父仓项目登记", "lines": ["稳定项目身份、仓库与入口", "本身不复制子项目工作状态"], "kind": "existing"},
    {"id": "binding", "ref": "MOD-03", "box": [465, 35, 320, 100], "title": "项目—Workspace 绑定", "lines": ["项目当前权威模式与范围", "位置或父仓权限不等于授权"], "kind": "existing"},
    {"id": "workspace", "ref": "MOD-06", "box": [900, 35, 320, 100], "title": "一个 Workspace 权威分片", "lines": ["共同记录与既有Task同库事务", "避免两套独立生效的Task状态"], "kind": "existing"},
    {"id": "item", "ref": "MOD-06", "box": [30, 245, 320, 100], "title": "共同事项 Item", "lines": ["目标要求＋当前责任／下一动作", "无Provider、无Task也能登记"], "kind": "candidate"},
    {"id": "report", "ref": "MOD-06", "box": [465, 245, 320, 100], "title": "多人的回报 Report", "lines": ["各自依据、贡献与四类结论", "记录回报不推进事项或Task状态"], "kind": "candidate"},
    {"id": "link", "ref": "MOD-08", "box": [900, 245, 320, 100], "title": "显式 Task 关联 Link", "lines": ["固定Task与合同版本", "本片仅同Workspace、一主事项"], "kind": "candidate"},
    {"id": "requirements", "ref": "MOD-06", "box": [30, 455, 320, 100], "title": "事项要求与责任分别修订", "lines": ["item／requirementsRevision", "handlingRevision 独立变化"], "kind": "candidate"},
    {"id": "correction", "ref": "MOD-06", "box": [465, 455, 320, 100], "title": "回报修正链", "lines": ["原登记成员纠正自己的回报", "保留前身；并发后继只能有一个"], "kind": "candidate"},
    {"id": "task", "ref": "MOD-08", "box": [900, 455, 320, 100], "title": "既有执行 Task", "lines": ["确认合同 → 执行 → Review", "Task仍独占执行与验收权威"], "kind": "existing"},
    {"id": "snapshot", "ref": "MOD-07", "box": [465, 665, 320, 100], "title": "派生固定快照与选点上下文", "lines": ["责任／来源／个人关注＋所见Task", "容量受限、可淘汰，不成为权威"], "kind": "candidate"}
  ],
  "edges": [
    {"source": "registry", "target": "binding", "label": ["登记配置"], "points": [[350, 85], [465, 85]], "label_at": [407, 85], "kind": "work", "both": false},
    {"source": "binding", "target": "workspace", "label": ["校验实际绑定"], "points": [[785, 85], [900, 85]], "label_at": [842, 85], "kind": "work", "both": false},
    {"source": "item", "target": "report", "label": ["0..多份贡献"], "points": [[350, 295], [465, 295]], "label_at": [407, 295], "kind": "work", "both": false},
    {"source": "item", "target": "link", "label": ["0..多个真实Task关联"], "points": [[190, 245], [190, 175], [1060, 175], [1060, 245]], "label_at": [625, 175], "kind": "depends", "both": false},
    {"source": "item", "target": "requirements", "label": ["保留修订"], "points": [[190, 345], [190, 455]], "label_at": [250, 400], "kind": "work", "both": false},
    {"source": "report", "target": "correction", "label": ["引用原回报"], "points": [[625, 345], [625, 455]], "label_at": [690, 400], "kind": "work", "both": false},
    {"source": "link", "target": "task", "label": ["只关联与观察"], "points": [[1060, 345], [1060, 455]], "label_at": [1130, 400], "kind": "depends", "both": false},
    {"source": "requirements", "target": "snapshot", "label": ["引用固定要求"], "points": [[190, 555], [190, 715], [465, 715]], "label_at": [315, 715], "kind": "work", "both": false},
    {"source": "correction", "target": "snapshot", "label": ["历史可见"], "points": [[625, 555], [625, 665]], "label_at": [685, 610], "kind": "work", "both": false},
    {"source": "task", "target": "snapshot", "label": ["版本差异可见"], "points": [[1060, 555], [1060, 715], [785, 715]], "label_at": [945, 715], "kind": "work", "both": false}
  ],
  "note": "这是职责关系，不是固定岗位流程。回报与关联不增加事项语义版本；快照摘要仍包含这些变化。Task关联不会自动修订合同或产生执行；Task自身继续变化时显示与固定关联的差异。本片增加有来源的立即责任安排、提议、退回／撤回及更正，验收状态回原NTH账；有条件的未来交接、完整需求批准、业务验收、跨Workspace与Git权威切换另行验证。 Task投影超限或不存在分别标projection_limit／task_missing，保留固定关联，不隐去整个事项。",
  "boundary": [10, 200, 1230, 590],
  "boundary_label": "同一 Workspace 权威分片：记录同库提交，执行状态仍由真实 Task 独占"
}
]
```
<!-- diagrams:end -->

<!-- architecture:start -->
## SYS-01 · 真实沟通与共同知识
- 定位：来源与共同理解
- 现状：沟通已存在，工具连接待核验
- 职责：会议、群聊、口头与电话产生真实安排；Wiki、文档与表格保存背景、分歧和需求输入。
- 连接：AI取得信息后引用原件与版本，按已有授权登记到正式事项；Thoth状态可作为知识视图的引用。
- 边界：原文不是自动生效的指令。已有人的安排不重复批准，缺少信息保留未知；Wiki产品与API尚未选定。
- 关联：TB-05、TB-06、TB-18、TB-23、TB-31
- 来源：[04·当前架构](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/04_%E5%A4%9AAI%E5%8D%8F%E4%BD%9C%E5%B9%B3%E5%8F%B0%E6%9E%B6%E6%9E%84%E6%8B%86%E8%A7%A3.md#teambuddy-current-architecture)

## SYS-02 · 父项目 teambuddy
- 定位：共同方法与项目登记
- 现状：本地父仓与0.3.0方法包已建；父仓／研究仓本机接入
- 职责：维护平级子项目登记、共同规范、Skill、教练经验及方法版本，让经验被下一项工作采用。
- 连接：初始化同次完成父级登记，未来请求Thoth关联项目；方法进入个人AI与内部执行，实践反馈再回父级。进入／收口工具维护有范围的检查证据；语义、未知区域和共享采用另验。
- 边界：父级不复制事项进度。建议父仓主写仓库登记、Thoth维护工作状态；双向改同一字段前先明确归属。新子仓独立Git，已有ETL不搬迁。
- 关联：TB-01、TB-16、TB-17、TB-19、TB-33
- 来源：[04·当前架构](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/04_%E5%A4%9AAI%E5%8D%8F%E4%BD%9C%E5%B9%B3%E5%8F%B0%E6%9E%B6%E6%9E%84%E6%8B%86%E8%A7%A3.md#teambuddy-current-architecture)、[16·本地建设](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/16_%E7%88%B6%E5%AD%90%E9%A1%B9%E7%9B%AE%E5%90%AF%E5%8A%A8%E5%8C%85_%E5%AE%9E%E6%96%BD%E4%B8%8E%E9%AA%8C%E8%AF%81.md)

## SYS-03 · Thoth 共享协作服务
- 定位：正式工作与共同状态
- 现状：既有Git读链与身份工程已有证据；普通原生事项已通过AC-036工程验收，共享上线另验。
- 职责：保存事项、有效要求、决定、人的安排、成果与验收关系；支持可查回执、版本冲突与恢复。
- 连接：Web与个人AI通过同一正式接口取得共同事项、回报与出处；需要平台执行时显式关联已确认的真实Task。自然讨论与桌面工作不必先造执行Task。初始化自动接通仍待做。
- 边界：每个项目保持唯一正式来源。共同事项承接目标与贡献，Task仍独占已确认合同、执行和Review；两者在同一Workspace权威分片关联，当前不跨Workspace、不自动迁移Git。
- 关联：TB-02、TB-03、TB-07、TB-12、TB-13、TB-20
- 来源：[04·关键边界](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/04_%E5%A4%9AAI%E5%8D%8F%E4%BD%9C%E5%B9%B3%E5%8F%B0%E6%9E%B6%E6%9E%84%E6%8B%86%E8%A7%A3.md#teambuddy-current-architecture)、[12·当前适配](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/12_Thoth%E8%BF%91%E6%9C%9F%E6%9E%B6%E6%9E%84%E4%B8%8E%E9%98%B6%E6%AE%B5A%E4%BA%A7%E5%93%81%E8%A6%81%E6%B1%82.md#teambuddy-adaptation)

## SYS-04 · 人的工作台与作战地图
- 定位：共同状态的可视入口
- 现状：已有前端，当前围绕Workspace
- 职责：让人看见卡点、变化、需要判断或帮助的事；从全局进入具体事项，也可直接登记和纠正。
- 连接：页面读取正式服务及其派生汇总，操作返回同一命令接口；事实、AI解释和过期状态清楚区分。
- 边界：地图不独立保存一套完成状态。显示已执行不等于业务已接受；页面不要求固定岗位流转，也不暴露不必要的运行细节。
- 关联：TB-10、TB-14、TB-15、TB-21、TB-32
- 来源：[04·页面推演](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/04_%E5%A4%9AAI%E5%8D%8F%E4%BD%9C%E5%B9%B3%E5%8F%B0%E6%9E%B6%E6%9E%84%E6%8B%86%E8%A7%A3.md#teambuddy-current-architecture)、[12·前端核对](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/12_Thoth%E8%BF%91%E6%9C%9F%E6%9E%B6%E6%9E%84%E4%B8%8E%E9%98%B6%E6%AE%B5A%E4%BA%A7%E5%93%81%E8%A6%81%E6%B1%82.md#teambuddy-adaptation)

## SYS-05 · 个人与桌面 AI
- 定位：自主执行路径
- 现状：个人产品可用，正式接入待做
- 职责：在各自电脑和原会话里理解问题、执行与维护过程；可以跨澄清、开发、检查等活动。
- 连接：调用正式工具接口读取工作和依据，登记进展与成果；通过已授权的接续保留同一事项身份。
- 边界：Thoth不控制或唤醒已有桌面会话；登记安排不代表AI已经启动。外部执行不能伪装内部Provider运行。
- 关联：TB-08、TB-10、TB-12、TB-26、TB-30
- 来源：[04·两路执行](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/04_%E5%A4%9AAI%E5%8D%8F%E4%BD%9C%E5%B9%B3%E5%8F%B0%E6%9E%B6%E6%9E%84%E6%8B%86%E8%A7%A3.md#teambuddy-current-architecture)

## SYS-06 · Thoth 内 CLI／Provider 执行
- 定位：平台管理的执行路径
- 现状：已有内部运行，双路接续待验
- 职责：在明确授权的环境中运行任务，记录实际运行、采用依据、事件和成果。
- 连接：保留现有Harness和运行恢复，扩展共享事项与结果契约；可独立全程完成，也可与桌面路径有依据地接续。
- 边界：能力按具体Provider验证；内部停止机制不自动适用于桌面会话。更强模型不自动解决授权、环境与成果验收。
- 关联：TB-09、TB-11、TB-12、TB-20、TB-28
- 来源：[12·两路适配](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/12_Thoth%E8%BF%91%E6%9C%9F%E6%9E%B6%E6%9E%84%E4%B8%8E%E9%98%B6%E6%AE%B5A%E4%BA%A7%E5%93%81%E8%A6%81%E6%B1%82.md#teambuddy-adaptation)

## SYS-07 · 独立子仓与工程事实
- 定位：代码、文档与成果依据
- 现状：独立仓已存在，平台连接待补
- 职责：保留代码、工程文档、ai-workplace必要过程材料、提交和检查证据；作为项目问题回答的事实依据入口。AI引用所属子仓文件、版本及片段，临时产物不淹没仓库。
- 连接：两路执行读写各自受控环境并提供可访问的版本引用；Thoth关联成果与有效要求，教练提炼经验回父级。
- 边界：共享项目不等于共享checkout；代码事实由Git及工程工具负责。个人绝对路径不能作为别人可复核的成果交付。
- 关联：TB-01、TB-11、TB-16、TB-17、TB-25
- 来源：[04·状态归属](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/04_%E5%A4%9AAI%E5%8D%8F%E4%BD%9C%E5%B9%B3%E5%8F%B0%E6%9E%B6%E6%9E%84%E6%8B%86%E8%A7%A3.md#teambuddy-current-architecture)

## ARC-01 · 共享项目、事项与执行环境分开关联
- 现状：12号早期观察为Project本机路径、Workspace带cwd、Task归workspaceId。本轮新增共同事项，和Task使用同一Workspace权威事务；来源见MOD-06／08。
- 调整：稳定项目绑定共同事项；桌面成员直接回报同一事项，平台执行按需要关联真实Task。事项可无Task；关联固定Task／合同版本，Task变化保留漂移。
- 取舍：本片限同一权威Workspace、每Task一个主事项，避免静默复制或改归属。多个执行环境和跨Workspace映射是后续能力，不把这个局部限制固化为组织规则。
- 验证：不选Provider也能登记事项；关联已确认Task后合同、状态与调度不变；错Workspace、旧前置版本与重复主关联拒绝。多成员真实接续另验。
- 关联：TB-01、TB-02、TB-13
- 来源：[12·ARC-01源码与验证](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/12_Thoth%E8%BF%91%E6%9C%9F%E6%9E%B6%E6%9E%84%E4%B8%8E%E9%98%B6%E6%AE%B5A%E4%BA%A7%E5%93%81%E8%A6%81%E6%B1%82.md#teambuddy-adaptation)

## ARC-02 · 可验证成员、AI委托与统一权限入口
- 现状：12号共享口令／clientId不足的观察保留作历史依据；现已有Gitee成员身份、项目核权和可撤销AI授权工程基础，本片增加collaboration.record，真实账号联调未验。
- 调整：Gitee登录关联稳定成员，基础权限沿仓库核验；把实际调用者、委托成员、原决定者和沟通来源分开。MCP／CLI与正式App共用服务端鉴权，限域委托可撤销；团队入口关闭未经鉴权的旧RPC／HTTP／二进制旁路。
- 取舍：基础成员授权只在Gitee维护，事项决定与验收责任另有依据；一期不做手机号注册和厂商账号绑定，不强制新增大型身份平台。未配置或失权不能降级为本机全权限。
- 验证：撤销某项目委托后，页面、API和订阅一致受限；AI代记会议决定仍显示真实调用者与原决定者。
- 关联：TB-03、TB-04、TB-23、TB-27
- 来源：[12·ARC-02源码与验证](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/12_Thoth%E8%BF%91%E6%9C%9F%E6%9E%B6%E6%9E%84%E4%B8%8E%E9%98%B6%E6%AE%B5A%E4%BA%A7%E5%93%81%E8%A6%81%E6%B1%82.md#teambuddy-adaptation)

## ARC-03 · 正式工作与已有安排共用领域动作
- 现状：既有Task仍需确认合同；安排记录保留recorded_only。本片item.create／revise、report.record／correct、task.link承接普通协作，不进入合同确认或执行调度。
- 调整：各入口共用原生协作应用用例、实际记录者和同Workspace事务；回报按所用历史要求登记，修正保留前身和责任人。自然承接切片正按用户澄清修订：协调者可整理会议纪要中的TODO及负责人，不能要求每个人先自行认领；安排依据、登记人和责任人分别保存。用户已确认项目写权限成员受人指示即可代登记，不另设协调者名单；AI需相应动作授权，登记不替代决定或验收。普通进展登记可由现有桌面AI发起，无须让Thoth新开AI执行，也不修改已确认要求或成果验收结论；完整需求变更仍沿独立合法动作推进。
- 取舍：不能简单删掉门禁或把AI改名user。既有安排、授权证据与合法合同转换须一起设计；不要求人再演一遍会议批准。
- 验证：会议已明确的条件性交接可登记；单方提议不冒充已承接。R2未生效时保留R1正式版本并显示变更待生效；已明确暂停、撤回授权或禁止的动作不能因应用失败而继续。R2生效而执行未采用时显示接续缺口。
- 关联：TB-06、TB-07、TB-10、TB-27
- 来源：[12·ARC-03源码与验证](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/12_Thoth%E8%BF%91%E6%9C%9F%E6%9E%B6%E6%9E%84%E4%B8%8E%E9%98%B6%E6%AE%B5A%E4%BA%A7%E5%93%81%E8%A6%81%E6%B1%82.md#teambuddy-adaptation)

## ARC-04 · 内部与桌面两路执行契约
- 现状：内部路径已有Harness、代次与运行凭据；生产结果转换仍要求对应内部执行。
- 调整：内部沿真实Task与Harness执行，桌面通过授权接口回报共同事项；按需要用显式关联连接Task。共享要求引用、成果与来源语义，各自生命周期和执行代次保留。
- 取舍：桌面报告不伪造RuntimeBundle或内部ExecutionAttempt，事项不要求先启动Provider。取消平台Task不等于桌面停止；跨执行方式接续仍需实际验证。
- 验证：两路各自完成一次事项，再做一次接续；旧运行晚到与结果未知不会覆盖新要求或导致盲目重复动作。
- 关联：TB-08、TB-09、TB-12、TB-28
- 来源：[12·ARC-04源码与验证](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/12_Thoth%E8%BF%91%E6%9C%9F%E6%9E%B6%E6%9E%84%E4%B8%8E%E9%98%B6%E6%AE%B5A%E4%BA%A7%E5%93%81%E8%A6%81%E6%B1%82.md#teambuddy-adaptation)

## ARC-05 · 输入依据、成果与接受保持连续
- 现状：既有Evidence与Review仍属于执行权威；早期getTaskContext(revision)观察不能当历史快照能力。本片新增原生固定快照，和已验Git固定快照分别保留schema。
- 调整：明确开工输入快照、要求版本、产物版本和人的接受来源；两路成果进入同一证据与验收关系。
- 取舍：执行成功、检查通过、业务接受分别表达。只做适用的检查，真实沟通中已接受可授权登记；不能用最新上下文冒充旧输入。
- 验证：R1测试结果晚到仍可追溯，但不能直接关闭R2；另一成员可打开成果并判断验收范围。
- 关联：TB-07、TB-11、TB-25
- 来源：[12·ARC-05源码与验证](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/12_Thoth%E8%BF%91%E6%9C%9F%E6%9E%B6%E6%9E%84%E4%B8%8E%E9%98%B6%E6%AE%B5A%E4%BA%A7%E5%93%81%E8%A6%81%E6%B1%82.md#teambuddy-adaptation)

## ARC-06 · 外部入口与共同方法接入
- 现状：已有Wiki来源元组与候选回执、部分正式client接口；初始化尚未接通Thoth，具体企微／Wiki产品待核验。
- 调整：Web、桌面工具、初始化Skill与来源适配器调用同一领域动作；区分候选摄入和依据已有授权的正式登记。
- 取舍：先选一条真实接入路径。连接器负责引用、翻译和恢复，不自作业务决定；父项目登记字段的主写方要明确。
- 验证：同一纪要重复投递只形成一次关联；普通保存不改要求，初始化失败保留待同步；方法版本能进入下一实际任务。
- 关联：TB-01、TB-05、TB-06、TB-08、TB-16、TB-17、TB-18
- 来源：[12·ARC-06源码与验证](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/12_Thoth%E8%BF%91%E6%9C%9F%E6%9E%B6%E6%9E%84%E4%B8%8E%E9%98%B6%E6%AE%B5A%E4%BA%A7%E5%93%81%E8%A6%81%E6%B1%82.md#teambuddy-adaptation)

## ARC-07 · 跨项目读模型与可解释地图
- 现状：Git单项目多回报与选点已有工程证据；本片原生页面读取独立snapshot/context，切换身份或项目清除旧结果。跨项目汇总与全量生命周期仍待接通。
- 调整：人和AI取得同一固定来源。原生出处用命令回执及所见Task版本，Git出处用commit／文件／片段；地图只派生，选点按snapshotId保留原版本。已声明但未读取的引用不冒充已核验。
- 取舍：可以建缓存或索引，不能另养一份会独立生效的看板。项目事实回到所属子仓记录查证，答案附文件、版本、片段；缺失记未知，Thoth登记与仓库不一致时呈现差异。AI摘要与事实区分；汇总、事件流与原文访问同样检查权限。
- 验证：回报、修正或Task变化使新快照变化，旧快照选点保持原值；范围变化、撤权、过期或损坏明确不可用。超限不静默截断，当前App缺少itemIds选择入口单列。
- 关联：TB-04、TB-10、TB-14、TB-15、TB-21
- 来源：[12·ARC-07源码与验证](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/12_Thoth%E8%BF%91%E6%9C%9F%E6%9E%B6%E6%9E%84%E4%B8%8E%E9%98%B6%E6%AE%B5A%E4%BA%A7%E5%93%81%E8%A6%81%E6%B1%82.md#teambuddy-adaptation)、[18·人和AI共用事实](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/18_Thoth%E5%89%8D%E7%AB%AF%E5%8D%8F%E4%BD%9C%E8%8D%89%E5%9B%BE.md)

## ARC-08 · 可靠操作、共享部署与切换恢复
- 现状：本片复用Workspace事务、authority_commands回执与新增表迁移；对写入、原生固定快照和完整传输数据设限。工程实现不等于真实共享运行验收。
- 调整：逐类动作统一操作号、版本与可查询回执，明确共享服务存储及备份恢复；按项目对账切换Git到Thoth。
- 取舍：共同记录与回执原子提交，派生快照限量保留。提交后丢回执或失权不宣称未写，恢复权限后查原commandId。远端核权与本机提交有明确时点边界，不承诺跨系统原子撤权。
- 验证：保存后丢回执、服务中断、旧入口晚到及备份恢复均可对账；catalog、blob和成果引用随状态一起恢复。
- 关联：TB-12、TB-13、TB-19、TB-24、TB-28
- 来源：[12·ARC-08源码与验证](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/12_Thoth%E8%BF%91%E6%9C%9F%E6%9E%B6%E6%9E%84%E4%B8%8E%E9%98%B6%E6%AE%B5A%E4%BA%A7%E5%93%81%E8%A6%81%E6%B1%82.md#teambuddy-adaptation)

## UI-01 · 跨项目地图与待我关注
- 问题：哪里卡住了，哪些事需要我判断或帮助？
- 展示：平级项目与当前目标｜卡点与待决定事项｜下一动作及承担者｜依据、更新时间与过期提示
- 动作：在同屏关系图中定位注意项，点任意业务信息或连线先查看出处，再提问或回应；个人动作按成员和已有安排派生，统计可展开组成；大量事项的聚合待推演。
- 改造：保留首页和侧栏基础；将当前项目／Provider配置重心转向共同工作。现有Tasks随工作区，无工作区时会转到会话列表。
- 依赖：ARC-01、ARC-02、ARC-03、ARC-07
- 关联：TB-02、TB-04、TB-10、TB-14
- 来源：[12·前端组件与边界](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/12_Thoth%E8%BF%91%E6%9C%9F%E6%9E%B6%E6%9E%84%E4%B8%8E%E9%98%B6%E6%AE%B5A%E4%BA%A7%E5%93%81%E8%A6%81%E6%B1%82.md#teambuddy-adaptation)

## UI-02 · 项目入口与自然登记
- 问题：这件事属于哪个项目，是先记下来还是现在开始做？
- 展示：项目身份与目标｜代码、知识与方法入口｜相关工作事项｜待澄清信息与已有安排
- 动作：关联既有项目、登记问题或事项，必要时再选择执行环境。
- 改造：区分项目登记、正式事项创建、执行工作区创建。现有/new有空工作区分支，非空聊天才需要Provider；它仍不是共享事项创建入口。
- 依赖：ARC-01、ARC-02、ARC-03、ARC-06
- 关联：TB-01、TB-02、TB-15、TB-16
- 来源：[12·前端组件与边界](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/12_Thoth%E8%BF%91%E6%9C%9F%E6%9E%B6%E6%9E%84%E4%B8%8E%E9%98%B6%E6%AE%B5A%E4%BA%A7%E5%93%81%E8%A6%81%E6%B1%82.md#teambuddy-adaptation)

## UI-03 · 事项详情与自然接续
- 问题：为什么做，现在理解到哪一步，接下来谁推进？
- 展示：背景、来源与关键分歧｜当前有效要求｜当前承担者与活动｜下一步、所需帮助与真实交接条件
- 动作：点图上对象、字段或关系就地查看具体出处，进一步提问或请教练复看；需要时补背景、纠正记录、求助、按已有沟通安排接续。提问本身不触发业务修改。
- 改造：保留现有任务列表与详情，把运行术语收进诊断区，补业务责任与下一步。求助不自动转责，同人继续不强造交接。
- 依赖：ARC-01、ARC-02、ARC-03、ARC-07
- 关联：TB-03、TB-06、TB-10、TB-15
- 来源：[12·前端组件与边界](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/12_Thoth%E8%BF%91%E6%9C%9F%E6%9E%B6%E6%9E%84%E4%B8%8E%E9%98%B6%E6%AE%B5A%E4%BA%A7%E5%93%81%E8%A6%81%E6%B1%82.md#teambuddy-adaptation)、[18·可点击草图](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/18_Thoth%E5%89%8D%E7%AB%AF%E5%8D%8F%E4%BD%9C%E8%8D%89%E5%9B%BE.html)、[讨论要点](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/18_Thoth%E5%89%8D%E7%AB%AF%E5%8D%8F%E4%BD%9C%E8%8D%89%E5%9B%BE.md)

## UI-04 · 理解变化与人的决定
- 问题：为什么变了，现在按哪版做，还有什么没有决定？
- 展示：提议、已有决定与待核实｜原沟通、决定者与登记者｜要求变化及影响｜正式生效与执行采用情况
- 动作：登记已有决定、提出变化、处理真正未定取舍，查看冲突及应用结果。
- 改造：复用合同、决定历史与冲突提示；把业务决定与立即启动执行分开。已有明确安排无需再次形式批准。
- 依赖：ARC-02、ARC-03、ARC-05、ARC-08
- 关联：TB-06、TB-07、TB-12、TB-27
- 来源：[12·前端组件与边界](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/12_Thoth%E8%BF%91%E6%9C%9F%E6%9E%B6%E6%9E%84%E4%B8%8E%E9%98%B6%E6%AE%B5A%E4%BA%A7%E5%93%81%E8%A6%81%E6%B1%82.md#teambuddy-adaptation)

## UI-05 · 两路执行与接续记录
- 问题：这次在哪里做，用了什么依据，换方式还能接上吗？
- 展示：执行方式与实际成员／AI｜开工依据与环境｜成果及最后可信状态｜待提交、未知、已停止与接续关系
- 动作：查看回报、核实未知结果、按能力发起或接续；内部运行控制仅对相应内部执行可用。
- 改造：保留内部执行和时间线，增加外部自主执行记录。平台不显示“已启动桌面AI”来代替安排登记，不给已有桌面会话套上远程停止按钮。
- 依赖：ARC-01、ARC-04、ARC-05、ARC-08
- 关联：TB-02、TB-08、TB-09、TB-12、TB-26、TB-28
- 来源：[12·前端组件与边界](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/12_Thoth%E8%BF%91%E6%9C%9F%E6%9E%B6%E6%9E%84%E4%B8%8E%E9%98%B6%E6%AE%B5A%E4%BA%A7%E5%93%81%E8%A6%81%E6%B1%82.md#teambuddy-adaptation)

## UI-06 · 成果、检查与接受
- 问题：交付了什么，符合当前要求吗，别人能复核吗？
- 展示：成果及可访问版本｜对应要求与检查范围｜已验、未验及缺口｜实际接受依据或返工安排
- 动作：查看产物、补充证据、送验、按授权接受或退回；记录现实中已发生的接受。
- 改造：复用Review、Evidence与历史，补可打开的具体成果及与要求的对应；按任务适用检查，不能用运行完成自动代替接受。
- 依赖：ARC-02、ARC-03、ARC-05、ARC-07
- 关联：TB-07、TB-10、TB-11、TB-23
- 来源：[12·前端组件与边界](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/12_Thoth%E8%BF%91%E6%9C%9F%E6%9E%B6%E6%9E%84%E4%B8%8E%E9%98%B6%E6%AE%B5A%E4%BA%A7%E5%93%81%E8%A6%81%E6%B1%82.md#teambuddy-adaptation)

## CASE-01 · 用同一件真实问题推演各个视角
- 说明：以下是合成情境，尚未运行；每一步都可直接回到相关页面或议题讨论。并非所有工作必须走完这些步骤。
- 沟通：会议已约定小王负责口径修正，小李让AI登记原安排和来源。事项详情显示责任与下一步，不重复要求小王批准已确认事实。
- 执行：小王和桌面AI按R1开工，成果引用子仓提交。执行区显示方式、依据与最后可信状态；这不代表业务已接受。
- 变化：新的口径形成R2，决定区显示原因和生效结果；若R2已生效但执行仍按R1，标出采用缺口，旧结果不能自动关闭R2。
- 接续：在授权和环境明确后，后续可由Thoth内部执行，也可继续桌面完成。先核实旧运行与副作用，再登记接续，保持同一共同事项；需要平台执行时关联真实Task，跨Workspace接续另验。
- 反馈：成果按当前要求接受，复看发现的方法问题进入父级候选；下一工作实际采用后回填效果。地图汇总变化，教练不另造任务权威。
- 关联：TB-06、TB-07、TB-08、TB-09、TB-10、TB-11、TB-17、TB-31、TB-33
- 来源：[04·贯穿情境与边界](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/04_%E5%A4%9AAI%E5%8D%8F%E4%BD%9C%E5%B9%B3%E5%8F%B0%E6%9E%B6%E6%9E%84%E6%8B%86%E8%A7%A3.md#teambuddy-current-architecture)
## CASE-02 · 用正在进行的Thoth二开检验协作设计
- 说明：用户进一步明确：正在进行的Thoth二开本身就是试点工作，不必另找一项人为设计的任务。从当前架构讨论、自然形成的改造、开发审阅及使用反馈中持续检验；已有二开正在推进，teambuddy协作方法和Thoth自管理能力尚未完成验收。提出此试点时的两个子项目是mid-data-etl（增量导出）和thoth-dev；现有登记以父仓PROJECTS为准。父登记此前遗漏后者，现已补登记；登记、采用规范、Thoth接入分别记录，不相互冒充。thoth-dev保留原址、原.agent-os过程入口和独立pilot/test-wiki仓，不新建平行工作账。
- 沟通：直接跟随正在进行的Thoth二开，把当前五项讨论、后续实际实现和使用反馈连成同一个实践案例；从自然形成的一项改造开始观察，不另立试点工程，也不要求为了试验制造任务。人在现有讨论或会议明确目标、责任与验收，AI关联原记录、TB编号、当前提交和下一步；实际开发者与接手人按真实安排登记，不预先指定岗位流水线。主会话负责范围和集成判断，开发会话在自己的工作副本实施，独立审阅验证结果；无人接手时如实留空。
- 执行：当前二开继续沿现有Git与.agent-os入口推进，在真实工作中核对父方法包差异并按需采用。Thoth逐步用已验证的能力管理自己的开发；新能力先在独立测试环境，以明确标注的测试记录验证项目／事项身份、人员与代理归因、桌面回报和详情显示；测试数据不成为正式状态。内部CLI路径已有基础，可在同一契约下验证，暂不要求两路一起上线。功能逐步可用，协作试点不等待Thoth完工；自动登记、共同状态和两路接续尚未验证的部分不冒称已能自管理。
- 变化：遇到真实范围调整，AI登记原意、沟通依据、影响与人的决定，执行端重新读取有效要求；未明确的安排不能补写成事实。试验必须覆盖一次重复回报、一次旧版本回报和一次中断恢复；若缺少真实异常，以隔离测试补充并标为测试，不能假冒实践反馈。原有试点Wiki和本机运行数据不随父登记自动纳管。
- 接续：进入正式使用前，先对本次实际启用的入口验证事项与版本读取、归因、授权、重试去重、冲突提示、重启恢复以及结果与验收区分；增加第二条执行路径时，再检验同一事项的跨入口读取与接续。满足后由项目明确切换authority：记录切换点与对账结果，旧入口只读保留；不同时维护两个可写正式任务源。断线时保留待发送动作，不静默退回Git另写正式决定。未达标则继续用既有入口开发，修正测试环境。
- 反馈：每个真实小交付后，人或AI按需调用教练视角，复看“哪里要人重复解释、哪里误记或漏记、另一位能否接续、哪些记录没人用”。保留具体案例与反例，项目内先纠正，共性经验再提交父项目方法候选；验证有效后才更新规范Skill。17只关联案例与认识，开发进度仍在子项目唯一入口。试点成功是少重复输入、关键变化能追溯、接手人理解正确，而不是文档变多。
- 关联：TB-02、TB-03、TB-08、TB-09、TB-15、TB-16、TB-17、TB-19、TB-21、TB-32、TB-33
- 来源：[当前二开即试点的澄清](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/01_logs/26%E5%8F%B7%E8%AE%BE%E8%AE%A1%E7%90%86%E5%BF%B5%E5%85%B1%E5%88%9B%E8%AE%B0%E5%BD%95.md#current-work-and-repository-location)、[原安排与边界](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/01_logs/26%E5%8F%B7%E8%AE%BE%E8%AE%A1%E7%90%86%E5%BF%B5%E5%85%B1%E5%88%9B%E8%AE%B0%E5%BD%95.md#diagrams-and-thoth-pilot)、[架构与适配依据](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/12_Thoth%E8%BF%91%E6%9C%9F%E6%9E%B6%E6%9E%84%E4%B8%8E%E9%98%B6%E6%AE%B5A%E4%BA%A7%E5%93%81%E8%A6%81%E6%B1%82.md#teambuddy-adaptation)


## MOD-01 · 人、桌面AI与来源指示
- 职责：自然沟通形成已有安排；记录者受人授权，身份与引用中的原说话人分别表达。
- 实现：Client与MCP接受同一原生命令；App只读展示与提问预览，当前没有完整人工写入表单。
- 边界：提问预览未调用模型；原生记录不远控桌面、不证明引用发言者已认证，也不代替用户的执行授权。
- 验收：真实OAuth、WorkBuddy／Codex实际连接与第二位成员采用仍需真实证据。
- 关联：TB-03、TB-08、TB-15
- 来源：[19号范围与契约](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md#completion-review)；后端候选`8975f8d82e6608cec098c0712881948f303ca1a5`与主仓`a81c31a6e5b738d8bbb8db999ae3487b1241ed66`的App与EV-087，已推送核验；`source/thoth/packages/protocol/src/native-collaboration.ts`；`source/thoth/packages/app/src/panels/native-collaboration-evidence.tsx`。 责任接续增量说明：以下模块与细图对照后端`ac5d9e3`、App`79b030e`及最终主仓`a7c96c1541857069bf043f31f8997e95eaf6fdb4`；实际浏览器被测代码为`331219b`，EV-088保存独立审阅、整合验证及限度。此前`a81c31a／EV-087`仍是普通记录阶段的证据。真实账号、团队采用、完整变更／验收及权威迁移没有由工程通过代替。

## MOD-02 · 统一传输与严格协议
- 职责：入口只负责连接、校验和调用正式用例；WebSocket RPC与MCP复用同一NativeCollaborationService。
- 实现：recordNativeCollaboration／getNativeCollaborationSnapshot／getNativeCollaborationContext／getNativeCollaborationReceipt对应同一协议。MCP工具由TeamRpcDispatcher分派。
- 边界：五类普通记录完整JSON命令限256 KiB；六类责任命令另限16 KiB，响应仍640 KiB。动作共用入口但分别显式授权，CLI交互与真实连接器采用另验。
- 验收：公开Client/RPC/MCP的同义行为、非法字段、超限完整序列化负载及错误类型须同范围验收。
- 关联：TB-08、TB-09、TB-12
- 来源：[19号范围与契约](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md#completion-review)；主仓`a81c31a6e5b738d8bbb8db999ae3487b1241ed66`的代码与EV-087，已推送核验；`source/thoth/packages/protocol/src/native-collaboration.ts`；`source/thoth/packages/protocol/src/messages.ts`；`source/thoth/packages/client/src/daemon-client.ts`；`source/thoth/packages/daemon/src/server/team-identity/team-rpc.ts`；`source/thoth/packages/daemon/src/server/team-identity/mcp-http.ts`。

## MOD-03 · 身份、仓库权限与绑定围栏
- 职责：认证实际成员及受托AI；项目身份绑定指定仓库和Workspace，数据读取前后均核权。
- 实现：identity-service.authenticate／authorize／withProject及nativeCommitFence；AI按动作另需collaboration.record或collaboration.handoff，旧授权不自动升级。责任目标须是已登记成员，但不以对方在线或已核实仓库权限作为登记已有安排的前提。
- 边界：Gitee管理基础仓库权限；父仓写权限不授予子仓权限。提交前本机凭据、绑定与Workspace再查，返回前再核权；远端与SQLite不是一个原子事务。
- 验收：撤销令牌、项目改绑、仓库失权和Workspace替换的晚到请求都需拒绝；提交后拒绝返回须保留结果可能已写的语义。
- 关联：TB-03、TB-04、TB-27
- 来源：[19号范围与契约](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md#completion-review)；主仓`a81c31a6e5b738d8bbb8db999ae3487b1241ed66`的代码与EV-087，已推送核验；`source/thoth/packages/daemon/src/server/team-identity/identity-service.ts`；`source/thoth/packages/daemon/src/server/team-identity/identity-store.ts`；`source/thoth/packages/daemon/src/server/team-identity/gitee-provider.ts`；`source/thoth/packages/daemon/src/server/collaboration-map/collaboration-read-service.ts`。

## MOD-04 · 原生协作应用用例
- 职责：将授权、实际归因、Workspace访问与返回规则串在同一条正式路径。
- 实现：NativeCollaborationService.record执行前后授权，构造服务器注入actor，传提交围栏到repository；读取统一包在read／withProject中。
- 边界：实际登记者由服务端注入，来源中的安排者与工作负责人分别保留；有记录权限不等于能编造决定或批准验收。它不另存事项状态、不调度Provider；提交后失权仍表示结果可能已写入。
- 验收：同操作重试、提交后断线、返回前撤权及重启回执恢复均由公开路径验证。
- 关联：TB-07、TB-12、TB-27
- 来源：[19号范围与契约](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md#completion-review)；主仓`a81c31a6e5b738d8bbb8db999ae3487b1241ed66`的代码与EV-087，已推送核验；`source/thoth/packages/daemon/src/server/team-identity/native-collaboration-service.ts`；`source/thoth/packages/daemon/src/server/team-identity/team-rpc.ts`。

## MOD-05 · 纯函数与数据契约
- 职责：对输入、输出、来源一致性及选点进行确定性校验，不做网络、存储或Provider调用。
- 实现：protocol共享确定性的“命令→回执事实”推导，验证责任人、本人表达与结果一致；core包装领域冲突及规范化摘要，摘要绑定实际登记者所属成员与完整命令。选点只从固定快照取值和来源。
- 边界：共享推导包含提议不转责、更正等语义约束，不能称为纯JSON格式校验；它没有IO、登录核权或调度。实际授权、当前状态读取与事务仍在service/repository，避免两份规则或protocol反向依赖core。
- 验收：同命令不同临时requestId不影响幂等；更换实际登记者所属成员或负载冲突。命令指定人与结果不符、伪造本人同意、上下文要求与来源版本错配必须拒绝。
- 关联：TB-02、TB-12、TB-15
- 来源：[19号范围与契约](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md#completion-review)；主仓`a81c31a6e5b738d8bbb8db999ae3487b1241ed66`的代码与EV-087，已推送核验；`source/thoth/packages/protocol/src/native-collaboration.ts`；`source/thoth/packages/core/src/native-collaboration.ts`；`source/thoth/packages/core/src/task-arrangements.ts`。

## MOD-06 · Workspace事务与共同记录
- 职责：在同Workspace保存事项版本、责任事件、回报／修正、Task关联及回执；handlingRevision独立于事项／要求修订，普通回报不争抢责任更新。
- 实现：repository在同一SQLite事务内核围栏、幂等、CAS和前置条件；增量迁移14索引责任修订，仍复用authority_commands，不复制Task执行权威。
- 边界：原生项目100事项、每事项128条回报历史及32关联保持。责任历史持久追加，快照最多展开近期16条并声明覆盖；保留最新完整回执及固定旧引用，预留192 KiB，不能因回报挤满而令已有交接无法接受或撤回。未开始责任记录的旧大事项若无法预留则明确拒绝。
- 验收：只有原认证登记成员能修正自己登记的同一回报；竞争后继只能一条。历史要求合法则保留并标漂移，未知要求版本拒绝。容量生命周期和归档仍待产品设计。
- 关联：TB-02、TB-07、TB-12
- 来源：[19号范围与契约](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md#completion-review)；主仓`a81c31a6e5b738d8bbb8db999ae3487b1241ed66`的代码与EV-087，已推送核验；`source/thoth/packages/daemon/src/server/workspace-authority/native-collaboration-repository.ts`；`source/thoth/packages/daemon/src/server/storage-native-collaboration-migration.ts`；`source/thoth/packages/daemon/src/server/workspace-authority/workspace-authority-store.ts`。

## MOD-07 · 同源快照、保留与选点
- 职责：给人和AI一份固定且受权限范围约束的观察，不用变化中的当前值解释旧画面。
- 实现：快照同时固定责任状态、来源、要求偏差、服务端attention、回报及所见Task。App筛当前成员关注项，AI按同一snapshotId取得相同上下文，不从最近回报猜负责人。
- 边界：保留周期和范围上限不变；过期／淘汰／损坏明确不可用。historyCoverage与recordReferences说明哪些责任原文未展开，可按固定原ID取回，不能冒充当前快照已包含或来源已核验。全项目超限可按itemIds收窄，App选择入口待补。
- 验收：新回报或Task变化产生新snapshotId；旧选点仍来自原快照。必须核对外部Task变大也不令事项本身不可读，异常不得伪装权限错误。
- 关联：TB-04、TB-12、TB-15
- 来源：[19号范围与契约](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md#completion-review)；主仓`a81c31a6e5b738d8bbb8db999ae3487b1241ed66`的代码与EV-087，已推送核验；`source/thoth/packages/daemon/src/server/workspace-authority/native-collaboration-repository.ts`；`source/thoth/packages/core/src/native-collaboration.ts`；`source/thoth/packages/protocol/src/native-collaboration.ts`。

## MOD-08 · 真实Task及显式关联
- 职责：共同事项收纳认知和贡献；Task独占已确认执行合同、运行生命周期、Evidence与Review。
- 实现：task.link固定item／Task／contract版本，必须引用绑定Workspace内现有confirmed Task；之后只观察差异，不覆盖原pin。
- 边界：每Task一个主事项、只同Workspace的限制保持。事项责任安排不重新指派Task、不批准合同、不启动Provider；协作要求依据采用也不等于Task执行合同已采用。
- 验收：关联前后真实Task合同、状态与调度不变；错版本／错Workspace／重复关联拒绝。Task投影缺失或超限时保留pin，分别给出task_missing／projection_limit；不因为Task后来变大而让事项本身不可读。
- 关联：TB-02、TB-09、TB-11
- 来源：[19号范围与契约](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md#completion-review)；主仓`a81c31a6e5b738d8bbb8db999ae3487b1241ed66`的代码与EV-087，已推送核验；`source/thoth/packages/daemon/src/server/workspace-authority/native-collaboration-repository.ts`；`source/thoth/packages/protocol/src/task-authority.ts`；`source/thoth/packages/daemon/src/server/workspace-authority/task-orchestrator.ts`。

## MOD-09 · Git既有来源与项目登记
- 职责：旧项目继续以已登记Git原账为正式来源；父仓仅登记项目和共同方法。
- 实现：repository-reader读取允许的固定ref和文件；collaboration-read-service投影原事项多回报，snapshot-store保留版本。新项目登记不会自动切成原生模式。
- 边界：原Git v1字节和语义兼容；同一绑定的native写命令拒绝legacy项目。Git读取与原生来源各自有出处，不让页面回写成第二套状态。
- 验收：已验读链回归保留；既有字段、ID、两份真实回报不能被新增能力清空。自动分支汇集、项目级切换和所有新项目自动接入仍未具备。
- 关联：TB-01、TB-02、TB-19
- 来源：[19号范围与契约](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md#completion-review)；既有Git读链`4e918358f5eba9e2471826bd5b4f20c5e374e224`的本机代码核对，远端候选可达性未验；`source/thoth/packages/daemon/src/server/collaboration-map/repository-reader.ts`；`source/thoth/packages/daemon/src/server/collaboration-map/collaboration-read-service.ts`；`source/thoth/packages/daemon/src/server/collaboration-map/snapshot-store.ts`；`source/thoth/packages/core/src/collaboration-map.ts`。

## MOD-10 · 幂等回执与恢复
- 职责：一次动作稳定关联commandId、完整规范化负载和实际登记者所属成员，工作负责人不是幂等principal。共同记录与回执原子提交。
- 实现：authority_commands保存原回执：普通记录为recorded_only，责任动作以handling_applied及明确effect表示变更。相同操作与身份重试返回原结果，恢复仍查原commandId。
- 边界：记录成功与成功收到响应分别判断。授权恢复前不能借回执查询泄露内容；已知结果未知时不换操作号重做。幂等仅覆盖记录，不覆盖桌面副作用。
- 验收：丢响应、重启、替换同成员客户端和同号改内容分别验证；结果未知状态保持到确有回执。
- 关联：TB-12、TB-27
- 来源：[19号范围与契约](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md#completion-review)；主仓`a81c31a6e5b738d8bbb8db999ae3487b1241ed66`的代码与EV-087，已推送核验；`source/thoth/packages/core/src/native-collaboration.ts`；`source/thoth/packages/daemon/src/server/workspace-authority/native-collaboration-repository.ts`；`source/thoth/packages/daemon/src/server/team-identity/native-collaboration-service.ts`。

## MOD-11 · 正式App与来源面板
- 职责：按项目authorityMode选择原生或Git视图；前端只展示受权来源，并给出字段／回报／关联选点。
- 实现：既有panel按scope/client/generation和请求序号校验；地图增加当前责任、待接提议和个人关注，来源面板分开实际登记者、来源安排者与负责人。旧回报与Task关联保留。
- 边界：会议安排不伪称本人同意；缺少证据显示开工情况未记录、访问条件未核实。页面只读展示，没有强制签收表单；本轮正式浏览器验收仍在进行，真实用户采用另验。
- 验收：切账号／项目或异步返回乱序不能显示旧数据；context失配清除当前展示。原生与Git界面共存，真实浏览器和真实成员体验另验。
- 关联：TB-14、TB-15、TB-21
- 来源：[19号范围与契约](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md#completion-review)；主仓`a81c31a6e5b738d8bbb8db999ae3487b1241ed66`的App与EV-087，已推送核验；`source/thoth/packages/app/src/team-identity/team-collaboration-page.tsx`；`source/thoth/packages/app/src/panels/native-collaboration-panel.tsx`；`source/thoth/packages/app/src/panels/native-collaboration-view.tsx`；`source/thoth/packages/app/src/panels/native-collaboration-evidence.tsx`。

<!-- architecture:end -->

## TB-01 · 项目创建后自然登记
- 类别：建设议题
- 领域：协作对象
- 落点：父项目、Thoth、个人AI
- 讨论：方向明确
- 优先级：随后衔接
- 诉求：新建子项目时，同次完成父级登记并连接 Thoth，让人少记一个操作。
- 认识：设计保留父目录内和外部建独立子仓，并在同次工作中登记父级。用户认为外置更自然；两种位置都不改变独立仓库及其权限边界。当前工具init固定父仓projects目录，register接受既有外部路径；父仓README冷启动话与AGENTS现已明确优先外置，内部仍可选；旧0.3.0工具默认未改变，外置先建／取得独立仓，再同次register登记。新项目直接指定外部位置的统一初始化能力待补。手工建目录不会自动触发登记，父级到Thoth链尚未接通。0.3.0已兼容旧ID和缺省work入口，TASE-006经工具登记为第三个平级子项目；研究设计与Thoth实现各保留自己的入口。新建／首次clone／换机由入场Skill接本机hook，工作接续核验兜底。
- 待定：如何让初始化Skill沿人已选定的目录建仓并自动登记，内外都自然可用？工具默认与外置优先指导怎样统一；重试、重名、已有项目认领和登记失败怎样呈现？
- 验证：一句话新建项目后能从父仓和 Thoth 找到同一项目；失败显示待同步，重试不重复创建。
- 相关：TB-02、TB-03、TB-16、TB-19
- 来源：[26·建设](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#rollout)、[16·本地交付](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/16_%E7%88%B6%E5%AD%90%E9%A1%B9%E7%9B%AE%E5%90%AF%E5%8A%A8%E5%8C%85_%E5%AE%9E%E6%96%BD%E4%B8%8E%E9%AA%8C%E8%AF%81.md)、[内外建仓的新想法](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/01_logs/26%E5%8F%B7%E8%AE%BE%E8%AE%A1%E7%90%86%E5%BF%B5%E5%85%B1%E5%88%9B%E8%AE%B0%E5%BD%95.md#current-work-and-repository-location)
- 落地关联：未转需求

## TB-02 · 共享项目、事项与执行工作区
- 类别：建设议题
- 领域：协作对象
- 落点：Thoth、个人AI
- 讨论：已有建议
- 优先级：当前聚焦
- 诉求：换人、换机器、换 AI，仍围绕同一项工作继续；项目不被某个本机目录绑定。
- 认识：原生 Workspace 对应 cwd/worktree，Task 归属 Workspace；共享项目与本地执行环境分开关联是当前建议。 规模推演建议把身份登记与目标分组分开，允许一项目服务多个共同目标。
- 待定：怎样映射稳定项目ID、普通协作事项、正式Task与多个执行环境，保留原内核且不新建第二份任务权威？实现发现已有native Task须先确认执行合同，新登记增量尚未覆盖自然产生的一般讨论或调查；需先用真实使用过程确定关系，不能直接绕过合同门禁或强迫每条协作记录启动执行。
- 验证：同一事项在两个成员的独立 checkout 接续，目标、决定、历史连续；无需共写一个目录。
- 相关：TB-01、TB-04、TB-08、TB-09、TB-20
- 来源：[26·工作区](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#execution)、[源码观察](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/01_logs/26%E5%8F%B7%E8%AE%BE%E8%AE%A1%E7%90%86%E5%BF%B5%E5%85%B1%E5%88%9B%E8%AE%B0%E5%BD%95.md#cognitive-flow-and-dual-execution)
- 落地关联：未转需求

## TB-03 · 人、AI、运行与工位身份
- 类别：建设议题
- 领域：协作对象
- 落点：团队协作、Thoth、个人AI、企微
- 讨论：方向明确
- 优先级：当前聚焦
- 诉求：能说明谁作安排、AI 替谁登记、谁实际执行；换机器不丢成员身份。
- 认识：用户已确认Gitee核验人的身份并关联稳定member_id；AI工具连接Thoth取得限域可撤销授权，不绑定各AI厂商账号。实际执行者、代办归属人、业务决定者与下一接手者分开；clientId和工位不证明认证。
- 待定：工程证据NTH-EV-082保留，用户已恢复实施且NTH-EV-083补齐窄屏；真实Gitee应用配置、普通成员查询与继承权限、实际桌面连接兼容；企微跨人发起与会话隔离尚待实测。
- 验证：小李的 AI 登记会议上小王已接受的安排，保留决定来源，实际调用仍归因小李的受托 AI。
- 相关：TB-04、TB-06、TB-08、TB-10
- 来源：[身份方案确认](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/01_logs/26%E5%8F%B7%E8%AE%BE%E8%AE%A1%E7%90%86%E5%BF%B5%E5%85%B1%E5%88%9B%E8%AE%B0%E5%BD%95.md#identity-and-access-approved)、[26·身份](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#handoff)、[当前身份边界](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/01_logs/26%E5%8F%B7%E8%AE%BE%E8%AE%A1%E7%90%86%E5%BF%B5%E5%85%B1%E5%88%9B%E8%AE%B0%E5%BD%95.md#cognitive-flow-and-dual-execution)
- 落地关联：[19·身份工程停点](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md#identity-checkpoint)；D-06；NTH-REQ-036／AC-033／MS-021，TD-060—063；当前状态回原NTH账。

## TB-04 · 为未来项目权限留位置
- 类别：建设议题
- 领域：协作对象
- 落点：Thoth、知识库
- 讨论：方向明确
- 优先级：随后衔接
- 诉求：当前保持简单，将来能按项目限制访问，不推倒重建。
- 认识：用户明确预留方向，并提出由各独立远端仓库管理代码及仓库文档的成员权限。此边界由独立仓库决定，与本机目录在父目录内外无关。Thoth中仓库衍生内容沿同一项目权限检查；用户确认Gitee作为基础权限来源，由Thoth自动核验映射，避免重复维护成员表。父级登记不授予子仓权限，仓库写权不等于业务决定权。身份工程联动已按NTH-EV-082收口，真实Gitee及共享环境的权限联动仍待验证。
- 待定：初期谁可读写哪些项目？跨项目视图、搜索和证据链接怎样遵守同一权限？
- 验证：收紧一个项目权限后，页面、AI 接口及跨项目汇总一致限制访问；本机目录名不能授予权限。
- 相关：TB-02、TB-03、TB-13、TB-23
- 来源：[26·权限预留](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#execution)、[仓库与平台权限的澄清](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/01_logs/26%E5%8F%B7%E8%AE%BE%E8%AE%A1%E7%90%86%E5%BF%B5%E5%85%B1%E5%88%9B%E8%AE%B0%E5%BD%95.md#current-work-and-repository-location)
- 落地关联：未转需求

## TB-05 · Wiki 文档与多维表格共管
- 类别：建设议题
- 领域：认知与约定
- 落点：知识库、Thoth、个人AI
- 讨论：方向明确
- 优先级：待触发
- 诉求：人和 AI 都能维护需求背景与分类视图，并自然关联正式事项。
- 认识：文档解释背景、表格便于组织；Wiki 修改不自动改变有效要求。具体 Gitee 产品、接口和连接尚未核验。
- 待定：选哪一种 Wiki/表格能力？页面、表格行与事项怎样对应，人工和 AI 同时修改怎样保留双方内容？
- 验证：同一需求的文档和表格能找到关联事项；正式状态来自同一来源，页面建议不会直接替换有效要求。
- 相关：TB-06、TB-07、TB-12、TB-18
- 来源：[26·共同入口](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#cognition)、[26·协作关系](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#collaboration)
- 落地关联：未转需求

## TB-06 · 真实沟通进入共同认识
- 类别：建设议题
- 领域：认知与约定
- 落点：团队协作、个人AI、Thoth、知识库
- 讨论：方向明确
- 优先级：随后衔接
- 诉求：接住会议、群聊、口头和电话中的安排，保留判断理由、分歧与新认识。
- 认识：会议是主要线下来源；纪要可落子项目，已有原件按位置和版本引用。AI 按取得的信息及已有授权登记，已明确安排不重复签收。
- 待定：哪些入口触发整理？怎样标明提议、已决定和待核实？信息不足或涉及多项目时如何补齐？
- 验证：会议已约定且对方同意的条件性交接，在条件满足后直接登记；未知承接仍保留未知，不凭 AI 摘要制造批准。
- 相关：TB-03、TB-05、TB-07、TB-10、TB-17
- 来源：[26·人的体验](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#principle)、[真实沟通澄清](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/01_logs/26%E5%8F%B7%E8%AE%BE%E8%AE%A1%E7%90%86%E5%BF%B5%E5%85%B1%E5%88%9B%E8%AE%B0%E5%BD%95.md#principle-and-human-arrangements)
- 落地关联：未转需求

## TB-07 · 正式要求、决定与变更生效
- 类别：建设议题
- 领域：认知与约定
- 落点：Thoth、个人AI、父项目
- 讨论：方向明确
- 优先级：随后衔接
- 诉求：所有参与者知道当前有效要求；需求变更的理由、影响和生效情况可追溯。
- 认识：已有决定与合同修订机制、受限 A1 存储测试；“决定已记录”“要求已生效”“执行端已采用”是不同事实。
- 待定：通用过程决定怎样接现有合同路径？哪些更新只记进展，哪些需要变更要求；失败时谁处理、如何展示？
- 验证：R1 改 R2，两端读同一有效版本；正式变更未生效时 R1 仍有效，R2 已生效但执行端未采用时显示接续缺口，不回退有效要求；旧结果不自动完成 R2。
- 相关：TB-06、TB-08、TB-09、TB-11、TB-12
- 来源：[26·变更](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#handoff)、[12·阶段A草案](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/12_Thoth%E8%BF%91%E6%9C%9F%E6%9E%B6%E6%9E%84%E4%B8%8E%E9%98%B6%E6%AE%B5A%E4%BA%A7%E5%93%81%E8%A6%81%E6%B1%82.md#scope)
- 落地关联：未转需求

## TB-08 · 个人桌面 AI 接入正式工作
- 类别：建设议题
- 领域：执行与接续
- 落点：Thoth、个人AI
- 讨论：方向明确
- 优先级：当前聚焦
- 诉求：保留 Codex 桌面端、WorkBuddy 等成熟产品，在原会话里读取任务、登记进展并回传成果。
- 认识：已有 Task/上下文读接口与部分写入口；现有 MCP 偏内部 Agent，生产创建与结果提交仍绑定内部运行语义。
- 待定：先接哪个客户端，使用什么稳定工具接口？外部执行如何合法创建、关联和报告，断线如何接续？
- 验证：不开内部 Provider 也能完成一次外部执行回报；无须伪造内部运行 ID、绕过正式接口或直接改数据库。
- 相关：TB-02、TB-03、TB-07、TB-11、TB-12
- 来源：[26·两种执行](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#execution)、[接口缺口](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/01_logs/26%E5%8F%B7%E8%AE%BE%E8%AE%A1%E7%90%86%E5%BF%B5%E5%85%B1%E5%88%9B%E8%AE%B0%E5%BD%95.md#cognitive-flow-and-dual-execution)
- 落地关联：未转需求

## TB-09 · 保留 Thoth 内执行并支持接续
- 类别：建设议题
- 领域：执行与接续
- 落点：Thoth、个人AI
- 讨论：方向明确
- 优先级：当前聚焦
- 诉求：Thoth 内 CLI/Provider 执行与个人桌面方式共存，未来按能力和任务需要选择。
- 认识：原系统已有内部执行路径；两路围绕同一正式事项是用户方向，跨入口切换协议尚未确定。
- 待定：执行环境在哪里，谁授权，如何交付代码和上下文？切换时怎样处理未结束的旧执行及资源占用？
- 验证：分别全程采用任一路径；再验证一次有依据的接续，事项身份和要求连续，旧执行状态未知不冒称已停止。
- 相关：TB-02、TB-07、TB-08、TB-12、TB-13
- 来源：[26·执行](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#execution)、[DEC-026](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/00_state/DECISIONS.md#dec-026)
- 落地关联：未转需求

## TB-10 · 自然接续、阻塞与求助
- 类别：建设议题
- 领域：执行与接续
- 落点：团队协作、Thoth、个人AI
- 讨论：方向明确
- 优先级：随后衔接
- 诉求：看清下一步由谁推进、需要谁帮助；不强制经过固定岗位或为同人继续制造交接。
- 认识：实际处理者按真实沟通安排下一位；提议、承接与开工分开。整合负责人按事项／阶段灵活指定，其AI调用work-deliver执行；职责不是固定岗位，也不自动授予写权限或验收权。原生澄清Handoff不等于跨人的业务交接。 FOFRelay真实入场暴露“AI要求人提供用户ID”的断点：先复用已有成员声明，新增身份再确认对应Gitee账号；Thoth应提供有权限范围的姓名／账号查询，内部ID由程序传递。同名、未知及资料时效须明确，不能猜人或把查询变成授权。
- 待定：共同推进、临时求助、退回、无人接住和跨项目依赖怎样表达，哪些变化需要通知？跨项目约定受影响时，谁有权协调并重新取得相关人的承诺？本次FOFRelay实际审计转交已登记，但Git 0.3.0旧offered尚不能直接关闭；区分方案整体责任和审计责任，不把W-3临时绕行固化为每次转交都新建事项。正式原生已有撤回提议和登记安排的基础能力，完整自然转交仍沿TD-078验证。
- 验证：一人完成澄清与开发，只请同事判断口径；负责人不被自动转移。整合负责人可按实际安排更换，范围、未完成项和接续清楚；同一共享写入位置没有多个整合端互相覆盖。以固定FOFRelay场景验证人和AI无需原聊天即可理解“审计归zgq、方案归小杰、不再等待jewel-lu”，打开安排依据；仅自荐不替换现责任，撤回成功但新安排失败应如实显示未接续。场景已提出、尚未执行。
- 相关：TB-03、TB-06、TB-14、TB-18、TB-22
- 来源：[26·自然接续](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#handoff)、[26·认知流动](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#cognition)、[18·转交的数据责任与验收](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/18_Thoth%E5%89%8D%E7%AB%AF%E5%8D%8F%E4%BD%9C%E8%8D%89%E5%9B%BE.md#handoff-data-ownership)
- 落地关联：NTH-TD-076／REQ-041／AC-038识别接手人；TD-078关联真实转交，TD-080关联展示；原NTH账维护唯一工程状态。益明主导后续改造与整合，本会话答复不是新增审批门槛。

## TB-11 · 成果、可访问证据与验收
- 类别：建设议题
- 领域：执行与接续
- 落点：Thoth、个人AI、工程工具
- 讨论：方向明确
- 优先级：随后衔接
- 诉求：知道成果针对什么要求、别人能否复核、由谁接受；执行成功不冒充业务完成。
- 认识：源码已有 Review、证据和完成权威区分；外部产物引用、人的实际接受和不同任务的检查方式仍需适配。
- 待定：代码、文档、测试证据怎样可访问并绑定版本？何种事项需要独立检查，验收退回如何接续？ 共用成果被多方采用时，各方接受范围及版本怎样分别留据？
- 验证：接口已测试但页面未验收时不显示全部完成；若当前范围仅接口则不追加无关门槛。本机路径不能充当共同交付。
- 相关：TB-07、TB-08、TB-09、TB-16、TB-23
- 来源：[26·作战地图](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#map)、[26·过程管理](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#workspace)
- 落地关联：未转需求

## TB-12 · 并发、断线与未知结果恢复
- 类别：建设议题
- 领域：执行与接续
- 落点：Thoth、个人AI、工程工具
- 讨论：已有建议
- 优先级：随后衔接
- 诉求：多人、多 AI 重复或同时回报时，不丢决定、不重复生效、不用旧结果覆盖新要求。
- 认识：已有版本检查、持久记录及部分恢复基础；受限存储测试不代表正式接口、跨客户端或进程故障链全部通过。
- 待定：操作号、冲突、待提交动作和查询回执如何贯通两路？取消请求、停止结果与晚到回报怎样处理？
- 验证：丢回执后查询并重试得到同一结果；两个客户端基于旧版本改动产生可见冲突；重启后恢复真实中间状态。
- 相关：TB-07、TB-08、TB-09、TB-19、TB-24
- 来源：[12·A验收草案](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/12_Thoth%E8%BF%91%E6%9C%9F%E6%9E%B6%E6%9E%84%E4%B8%8E%E9%98%B6%E6%AE%B5A%E4%BA%A7%E5%93%81%E8%A6%81%E6%B1%82.md#acceptance)、[26·Git过渡](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#rollout)
- 落地关联：未转需求

## TB-13 · 团队可访问的共享服务
- 类别：建设议题
- 领域：产品与运行
- 落点：Thoth、工程运行
- 讨论：方向明确
- 优先级：随后衔接
- 诉求：不同电脑上的成员访问同一协作状态，协同层可部署到团队可达的云端。
- 认识：当前真实预览为本机隔离服务；local-first daemon 不能直接等同生产多人服务。运行数据库不通过同步盘多机共写。用户确认尚未部署或创建OAuth应用；免费云与账号风险已做公开资料评估，尚未选型，先完成本机验证。
- 待定：选用哪台主机、如何获取云端仓库记录、由谁维护？真实OAuth最小权限、HTTPS入口、备份恢复与费用上限仍待验证；不先上传真实凭据和私有代码。
- 验证：两台机器经正式入口看到同一事项，个人掉线不影响其他成员；服务恢复后正式决定仍可查。
- 相关：TB-02、TB-03、TB-04、TB-09、TB-24
- 来源：[26·共享协同](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#collaboration)、[11·代码与运行数据边界](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/11_Thoth%E6%BA%90%E7%A0%81%E6%A0%B8%E5%AF%B9%E4%B8%8E%E5%8D%8F%E4%BD%9C%E5%AE%9E%E9%AA%8C.md#checkout)
- 落地关联：[19·免费云与凭据风险评估](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md#hosting-risk)；部署尚未转成实施任务

## TB-14 · 跨项目作战地图与待我关注
- 类别：建设议题
- 领域：产品与运行
- 落点：Thoth
- 讨论：方向明确
- 优先级：随后衔接
- 诉求：一眼看到各子项目的有效目标、卡点、待决定、所需帮助与下一步，找到自己需要关注的事。
- 认识：已看真实首页和项目/工作区入口，当前重心是本机执行；跨项目业务地图需要新的聚合与呈现。 规模推演建议汇总同时显示覆盖、版本和未知，局部绿灯不能推出整体成功。
- 待定：建议默认展示阶段成果与需要共同判断、接续、影响交付的协作事项，执行细节下钻；小事项有协作影响也应突出。怎样区分事实、AI摘要、过期数据及跨项目依赖，避免只看完成百分比？这是展示建议，不新增父项目层级。
- 验证：成员能指出一件卡住的事、原因与可帮助者，并打开原始依据；无须先进入某个Provider会话。已有AI因发现远端新工作台而改变整合动作的实际案例，但不等于真人因首页排序改变行动；后一类证据继续收集，不把功能演示当用户成效。
- 相关：TB-02、TB-04、TB-10、TB-15、TB-21
- 来源：[26·地图](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#map)、[真实前端观察](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/01_logs/26%E5%8F%B7%E8%AE%BE%E8%AE%A1%E7%90%86%E5%BF%B5%E5%85%B1%E5%88%9B%E8%AE%B0%E5%BD%95.md)、[18·真实案例与证据边界](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/18_Thoth%E5%89%8D%E7%AB%AF%E5%8D%8F%E4%BD%9C%E8%8D%89%E5%9B%BE.md#coach-response)
- 落地关联：未转需求

## TB-15 · 事项详情与自然创建入口
- 类别：建设议题
- 领域：产品与运行
- 落点：Thoth
- 讨论：已有建议
- 优先级：当前聚焦
- 诉求：一页看清事项、关系与关键情况，以图为主，减少来回切页；明确当前用户需要做什么，每个业务信息都有可查出处，AI读取同一份结构化事实；登记工作不必先选择执行产品。既支持安排下来的工作，也支持主动选取已有待办、发现问题后登记想推进的事项。
- 认识：实见带对话的 /new 入口要求项目和Provider；本轮源码补核发现空工作区创建另有分支，不要求先选Provider。无当前工作区时Tasks曾落到会话历史；已有单Workspace详情含目标、决定、证据与时间线，未实见完整业务数据详情。
- 待定：真实原账→固定快照→草图及正式只读页面已有EV-080／081证据；身份与登记工程见19／20。仍需让普通事项的自然登记、实际写入与同一张地图接通；对象登记和启动执行继续分开。页面不仅有出处，还应说明工程完成与外部待配置的区别；18本轮已展示阶段证据及下一步，正式App如何采用须按真实反馈安排。
- 验证：不切页即可指出目标、承担者、下一步、卡点及当前用户动作；字段、统计与关系无需先问AI即可查原始依据或计算过程，未知承接不被补成安排，过期或不可访问上下文明确显示；已有安排可直接登记，两路执行仍围绕同一事项。
- 相关：TB-07、TB-08、TB-09、TB-10、TB-14
- 来源：[12·薄工作卡](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/12_Thoth%E8%BF%91%E6%9C%9F%E6%9E%B6%E6%9E%84%E4%B8%8E%E9%98%B6%E6%AE%B5A%E4%BA%A7%E5%93%81%E8%A6%81%E6%B1%82.md#scope)、[26·诉求澄清](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#clarification)、[18·一页作战图与AI适配](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/18_Thoth%E5%89%8D%E7%AB%AF%E5%8D%8F%E4%BD%9C%E8%8D%89%E5%9B%BE.md)
- 落地关联：未转需求

## TB-16 · 父子规范、Skill 与文件治理接上平台
- 类别：建设议题
- 领域：方法与生态
- 落点：父项目、个人AI、工程工具、Thoth
- 讨论：方向明确
- 优先级：随后衔接
- 诉求：AI接住日常过程维护，代码仓保持清楚；父仓共同规范／Skill有更新时，人和AI能知道内容、理由和影响，平台不要求人再录一遍。
- 认识：父仓已有两主六共用、十 Skill 与本地工具；过程落 ai-workplace，临时产物有边界。通用审查/合并/联调门槛仍待按情境简化。 用户指出规范会在实践中漂移，较弱模型可能被过时环境误导；本轮已将进入、收口和自有缓存修复接入work-resume／work-save，并提供本地Git提交复核；桌面开工时仍需AI依规则调用。
- 待定：哪些Skill调用Thoth、哪些继续维护本地？按项目类型选择的检查怎样接入实际入口，交代覆盖与版本，并在已有授权内修复确定性偏差？沿现有版本／采用记录，怎样由维护AI整理更新理由及来源，让Thoth面向人显示相关变化、面向AI开工／接续返回适用更新？触发、失败补送、去重、影响范围和采用反馈如何实现？子项目讨论不搬成父仓规则，蓝图副本同步不冒充方法发布；保留旧项目入口及必要例外。
- 验证：普通小事项无需逐项填不适用；同事拉仓得到必要代码与文档，临时脚本不会变成几百个无关变更。 已用合成反例核验坏链接、缺失依赖、内容／属性漂移、未知锁、受管缓存和合法legacy入口；真实研究仓检查发现跨仓背景链接，已明确外部取得边界。工具不裁定旧状态的语义真假，较弱模型与真实团队效果待验。
- 相关：TB-01、TB-07、TB-11、TB-17、TB-19
- 来源：[26·AI过程管理](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#workspace)、[26·Skill](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#skills)、[16·实施](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/16_%E7%88%B6%E5%AD%90%E9%A1%B9%E7%9B%AE%E5%90%AF%E5%8A%A8%E5%8C%85_%E5%AE%9E%E6%96%BD%E4%B8%8E%E9%AA%8C%E8%AF%81.md)、[主动纠偏与能力边界](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/01_logs/26%E5%8F%B7%E8%AE%BE%E8%AE%A1%E7%90%86%E5%BF%B5%E5%85%B1%E5%88%9B%E8%AE%B0%E5%BD%95.md#active-governance)
- 落地关联：父级0.3.0闭环及本机采用见[22号](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/22_%E4%B8%BB%E5%8A%A8%E7%BA%A0%E5%81%8F%E9%97%AD%E7%8E%AF_%E5%AE%9E%E6%96%BD%E4%B8%8EThoth%E6%96%B9%E6%A1%88%E6%A0%A1%E5%87%86.md)；父仓更新送达沿19号D-13／14细化，Thoth接入未实施；本轮边界见[26·方法更新](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#method-updates)及[DEC-036](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/00_state/DECISIONS.md#dec-036)。

## TB-17 · 教练及管理 AI 从实际流程生长
- 类别：建设议题
- 领域：方法与生态
- 落点：父项目、个人AI、Thoth
- 讨论：方向明确
- 优先级：待触发
- 诉求：把真实纠正和好经验变成下一次能用的方法，未来父项目与 Thoth 可接模型辅助管理。
- 认识：早期教练是现有 AI 的一种工作方式，通过 Skill 主动调用并同次写回；共享常驻 Agent 并非前提。本次TD-076分工被用户纠正：不能把端到端交付变成“先方案、等主会话批准”。工作包应传递26／17定位、目标边界、相关踩坑经验及验收依据，让同事自主闭环；主整合者协调冲突、复核结果和整合。原包及教练案例已修订，实际采用效果待下一次真实交付观察。用户另认可前任AI在交棒时带一小段实际工作，传递取舍依据，并检验新AI独立行动后放手；不以复述或文档齐全代替掌握。
- 待定：主动带教怎样自然触发、交流、退出；前任不可用时怎样继续；如何减少用户传话和重复解释又不形成审批瓶颈？见[给益明的共创入口](#guided-handoff-design)。项目修正、经验候选、发布采用怎样接续？父级巡检、Thoth管理建议与教练各管什么，如何避免擅自改正式状态？益明提出的两个带教问题已获前一会话答复；真实AI整合案例、分工衔接断点、冷启动观察与尚缺的真人反馈分别保留。原分派可能限制闭环范围，不直接归咎于接收AI；最小提示的效果仍未独立验证。
- 验证：先修当前工作，再检验可迁移候选及不适用反例；下一实际任务取得适用版本、采用并回填效果或额外负担。无新认识不造文档，AI 建议不自动成为共同规则。
- 相关：TB-06、TB-14、TB-16、TB-21、TB-25
- 来源：[26·主动带教](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#guided-handoff)、[26·教练](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#coach)、[26·自主闭环](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#autonomous-delivery)、[19·同事工作包与进展回报](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md#completion-review)、[18·前一会话的案例答复](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/18_Thoth%E5%89%8D%E7%AB%AF%E5%8D%8F%E4%BD%9C%E8%8D%89%E5%9B%BE.md#coach-response)
- 落地关联：未转需求

## TB-18 · 企微、WorkBuddy 与日常工具入口
- 类别：建设议题
- 领域：方法与生态
- 落点：企微、个人AI、Thoth、知识库
- 讨论：方向明确
- 优先级：待触发
- 诉求：使用已注册企微，让个人助手访问相应文档、知识库与工具，把消息连接到明确事项。
- 认识：注册企微不等于连接器、成员身份、文档权限及Thoth已互通；产品入口与授权范围仍需分别核验。此次问题与回复已在共享仓落盘，仍要用户居中提醒，暴露“写回不等于被发现”。建议复用原事项与接收人，不另建聊天任务账；通知只给变化摘要和固定来源。
- 待定：用户已认可[程序化收发闭环](#deterministic-coordination)，沿TD-079实施开工／恢复／阶段关键节点取得相关增量，TD-083接站点刷新，TD-080接展示。具体客户端触发、轮询间隔、版本去重、断线恢复和停止条件由工程验证；企微通知与自动唤醒不是本次默认前提。
- 验证：已有群聊约定能被授权整理并关联事项；敏感内容不扩散，已沟通事实不因缺少系统回执被判未通知。回复共享后目标读取端能发现并打开依据，无变化不重复打扰；送达／已读不冒充已承接或完成；通知失败不丢原记录，也不改变责任。
- 相关：TB-03、TB-05、TB-06、TB-10、TB-23
- 来源：[26·协作关系](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#collaboration)、[26·及时写回与获知](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#deterministic-coordination)、[18·减少人传话的接法](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/18_Thoth%E5%89%8D%E7%AB%AF%E5%8D%8F%E4%BD%9C%E8%8D%89%E5%9B%BE.md#notification-loop)
- 落地关联：TD-079程序化收发闭环；TD-083源刷新；TD-080展示。其他生态连接仍待展开。

## TB-19 · Git 过渡与 Thoth 切换
- 类别：建设议题
- 领域：方法与生态
- 落点：父项目、Thoth、工程工具
- 讨论：方向明确
- 优先级：随后衔接
- 诉求：Thoth 上线前能正式协作，接入后仍清楚唯一有效记录在哪里。
- 认识：当前按登记使用Git；父仓远端已核验共享，旧403是历史障碍，真实成员入场另验。切换时对账在途工作，接入后断线不能自动改用另一套权威。
- 待定：迁移哪些历史与在途记录？旧客户端晚到写入如何处理，失败回退如何对账而不丢已生效变化？
- 验证：保留业务标识切换一件在途工作；旧入口不会继续独立生效，断线保存待提交动作并在恢复后核对。
- 相关：TB-01、TB-07、TB-12、TB-16
- 来源：[26·过渡](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#rollout)、[14·原实施方案](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/14_%E7%88%B6%E5%AD%90%E9%A1%B9%E7%9B%AE%E4%B8%8E%E5%8D%8F%E4%BD%9C%E5%90%AF%E5%8A%A8%E5%8C%85_%E5%AE%9E%E6%96%BD%E6%96%B9%E6%A1%88.md)
- 落地关联：未转需求

## TB-20 · Thoth 契合度与上游吸收成本
- 类别：建设议题
- 领域：选型与体验
- 落点：Thoth、父项目
- 讨论：已有建议
- 优先级：随后衔接
- 诉求：说明为何继续选 Thoth，以及能否保留上游价值并持续成长。
- 认识：任务、要求、决定、证据、恢复和内部执行有复用价值；多人共享及外部执行的适配成本尚未验证。
- 待定：哪些扩展可放在稳定边界，哪些必须改核心？什么代价或验证失败会让我们重新考虑底座？
- 验证：用一件真实事项验证两路接续，再吸收一次实际更新并复验关键场景；合并无冲突不等于行为兼容。
- 相关：TB-02、TB-08、TB-09、TB-12、TB-21
- 来源：[26·底座检验](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#clarification)、[累计源码与选型讨论](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/01_logs/26%E5%8F%B7%E8%AE%BE%E8%AE%A1%E7%90%86%E5%BF%B5%E5%85%B1%E5%88%9B%E8%AE%B0%E5%BD%95.md#cognitive-flow-and-dual-execution)
- 落地关联：未转需求

## TB-21 · 真实试点与人的负担反馈
- 类别：建设议题
- 领域：选型与体验
- 落点：团队协作、父项目、Thoth、个人AI
- 讨论：方向明确
- 优先级：随后衔接
- 诉求：用真实工作判断是否省心、认知是否接续，而不是用文档数、测试数或 AI 自评代替。
- 认识：已有本地工具与合成情境验证；真实团队无感效果未验证。用户准备让同事从父仓冷启动，沿实际记录观察重复解释、提醒登记、等待整合和纠正AI误解；信息可进入上下文和Skill可被发现都不保证恰当写回。
- 待定：先选哪件真实工作、哪些参与者？如何观察重复说明、提醒登记、误解与返工，又不让测量增加负担？
- 验证：遇到一次需求变化或认知补充后，后来者能继续；必要判断可见，团队不需要反复提醒“记一下、找那份文档”。
- 相关：TB-06、TB-10、TB-14、TB-16、TB-20
- 来源：[26·人的体验](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#principle)、[26·认知接续](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#continuity)
- 落地关联：未转需求

## TB-22 · 多事项竞争时怎样作取舍
- 类别：建设议题
- 领域：待补齐问题
- 落点：团队协作、父项目、Thoth
- 讨论：待展开
- 优先级：待触发
- 诉求：本轮补充问题：AI 能并行更多工作后，人的注意力、决定时间和跨项目资源怎样分配？
- 认识：已讨论责任与阻塞，还没有明确优先级冲突、容量限制和成本预算的处理方式；真实试用需区分等待判断、等待整合与权限缺口，不能直接引入复杂排期制度。
- 待定：两件事都急、同一个人被多处需要时，谁作取舍，Thoth 应显示什么；模型费用与资源上限如何约定？ 同一个人同时收到多个项目AI请求时，怎样显现注意力冲突而不自动替人承诺？
- 验证：推演两个项目争用同一人的判断或执行资源，相关人能理解取舍原因，系统不替人承诺不存在的容量。
- 相关：TB-09、TB-10、TB-14
- 来源：[本轮提出，源于26·自然协作](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#cognition)
- 落地关联：未转需求

## TB-23 · 资料共享范围与保留边界
- 类别：建设议题
- 领域：待补齐问题
- 落点：团队协作、父项目、Thoth、知识库、企微
- 讨论：待展开
- 优先级：待触发
- 诉求：本轮补充问题：哪些原材料可进入共同状态或模型上下文，哪些只共享摘要与引用？
- 认识：已要求授权与项目权限，也强调不搬运全部记录；原始纪要、业务数据、模型输入和保留期限尚未形成具体约定。
- 待定：不同来源如何定共享范围、脱敏、保留与删除规则？成员退出或权限收紧后，证据链接怎样继续合规可查？ 跨项目展示如何避免泄露受限对象的存在性与数量，仅共享获准披露的影响？
- 验证：一份含受限内容的纪要只让有权成员取得原文，其他人仍能看到允许共享的工作结论与来源说明。
- 相关：TB-04、TB-05、TB-06、TB-11、TB-18
- 来源：[本轮提出，源于26·来源与授权](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#execution)
- 落地关联：未转需求

## TB-24 · 共享服务由谁维护与恢复
- 类别：建设议题
- 领域：待补齐问题
- 落点：Thoth、工程运行
- 讨论：待展开
- 优先级：待触发
- 诉求：本轮补充问题：云端故障、升级或数据损坏时，团队怎样恢复工作？
- 认识：已有任务级持久化、部分恢复实现与受限历史证据；服务维护责任、备份恢复、升级回退与可接受中断尚未讨论清楚。
- 待定：谁接故障，哪些数据必须备份，如何验证恢复和升级回退？内置模型执行的资源故障如何隔离？
- 验证：恢复一次备份或回退一次升级后，正式决定、在途事项和证据关联能对账；不能以备份文件存在代替恢复成功。
- 相关：TB-09、TB-12、TB-13、TB-19、TB-20
- 来源：[本轮提出，源于26·共享部署](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#collaboration)
- 落地关联：未转需求

## TB-25 · 工作结束后怎样归档、重开与修正经验
- 类别：建设议题
- 领域：待补齐问题
- 落点：团队协作、父项目、Thoth
- 讨论：待展开
- 优先级：待触发
- 诉求：本轮补充问题：任务完成、需求放弃或项目结束后，留下什么，出现新问题时从哪里继续？
- 认识：当前父仓 contracts/work.md 规定归档后只读、后续新建关联事项；平台是否沿用，以及项目归档和旧经验失效尚未展开。父仓取得方式见16号。
- 待定：是否沿用现有归档约束？改变重开语义时怎样兼容并保留历史；错误经验怎样失效并传到已采用项目？
- 验证：已验收成果出现新问题时保留旧结论及新事实；失效经验有替代说明，后续 AI 不继续把它当有效规则。
- 相关：TB-07、TB-11、TB-16、TB-17
- 来源：[本轮提出，源于26·实践演进](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#evolution)、[16·父仓与工具](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/16_%E7%88%B6%E5%AD%90%E9%A1%B9%E7%9B%AE%E5%90%AF%E5%8A%A8%E5%8C%85_%E5%AE%9E%E6%96%BD%E4%B8%8E%E9%AA%8C%E8%AF%81.md)
- 落地关联：未转需求

## TB-26 · 当前不建设桌面会话远程控制
- 类别：范围边界
- 领域：当前边界
- 落点：Thoth、个人AI
- 讨论：当前不做
- 优先级：当前不做
- 诉求：保留个人与自己的桌面 AI 工作方式；当前不让 Thoth 主动唤醒或控制某个已有桌面会话。
- 认识：这是用户明确边界；不排除由 Thoth 在受管环境中接 CLI 执行，也不排除桌面 AI 主动调用协同接口。
- 待定：若未来重新考虑远程控制，另行讨论用户需求、产品能力与授权；本轮不据此建开发任务。
- 验证：外部接入无需接管现有桌面会话；内部执行不以突破这个边界为前提。
- 相关：TB-08、TB-09
- 来源：[26·协作边界](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#collaboration)
- 落地关联：不转需求，保留边界

## TB-27 · AI 登记错误以后如何纠正
- 类别：建设议题
- 领域：待补齐问题
- 落点：团队协作、个人AI、Thoth
- 讨论：待展开
- 优先级：待触发
- 诉求：本轮补充问题：AI 把口头约定理解错、关联错项目或记错决定者以后，如何让真实工作恢复一致？
- 认识：已要求关键变化可见可纠正，但更正权限、历史保留和已经采用错误记录的参与者怎样获知，尚未展开。
- 待定：谁可更正归因与有效记录，何时撤回、何时形成后继决定；纠正如何传到已经开工的人和 AI？
- 验证：更正一条已被执行端读取的误登记，原记录与理由可追溯，受影响者知道当前有效依据，未假装已发生的动作被撤销。
- 相关：TB-03、TB-06、TB-07、TB-12
- 来源：[本轮补充，源于26·可见可纠正](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#principle)
- 落地关联：未转需求

## TB-28 · 两路执行的真实副作用如何协调
- 类别：建设议题
- 领域：待补齐问题
- 落点：Thoth、个人AI、工程工具
- 讨论：待展开
- 优先级：待触发
- 诉求：本轮补充问题：桌面和 Thoth 内执行同时工作、或接续时旧运行尚未结束，怎样避免重复修改实际业务对象？
- 认识：正式记录幂等不保证外部操作只发生一次；工作事项一致与实际动作安全是两个需要分别验证的边界。
- 待定：怎样识别写入冲突、部分成功和重复副作用，谁决定暂停、整合或补偿？何种并行可自然允许？
- 验证：用合成目标模拟一端已写入但丢回报，另一端接续；先核对实际结果，不盲目重做，必要补偿有明确承担者。
- 相关：TB-08、TB-09、TB-11、TB-12
- 来源：[本轮补充，源于26·两种执行](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#execution)
- 落地关联：未转需求

## TB-29 · AI 越来越强，人的价值与责任在哪里
- 类别：探索命题
- 领域：组织探索
- 落点：团队协作、个人AI、共同方法
- 讨论：已有建议
- 优先级：持续探索
- 诉求：让人的判断、经验与创造力充分发挥，同时说得清共同承诺由谁承担。
- 认识：助手提出的开放命题：AI增强执行能力以后，人的价值可能更多体现在发现问题、判断取舍、理解情境与承担责任；不能据此预先规定人人必须变成管理者。
- 待定：哪些判断需要人参与，哪些可以委托？能力、判断权与责任怎样匹配？当资深者与新同事、人与AI意见不同时，怎样让依据进入共同讨论？
- 验证：复盘一次AI执行顺利但人的判断改变了结果的真实事项，也找一次人工介入没有增加价值的反例；辨认人贡献了什么、哪里可以更少干预。
- 相关：TB-03、TB-04、TB-10、TB-11、TB-17、TB-21、TB-22
- 来源：[用户探索方向与助手命题](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/01_logs/26%E5%8F%B7%E8%AE%BE%E8%AE%A1%E7%90%86%E5%BF%B5%E5%85%B1%E5%88%9B%E8%AE%B0%E5%BD%95.md#teambuddy-method-exploration)、[既有认知流动讨论](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#cognition)
- 落地关联：待共创，尚未确定落地安排

## TB-30 · 个体自主行动，怎样形成可靠的共同承诺
- 类别：探索命题
- 领域：组织探索
- 落点：团队协作、个人AI、共同方法
- 讨论：已有建议
- 优先级：持续探索
- 诉求：人和自己的AI能够自然推进工作，其他人仍知道可以依赖什么、哪里需要一起判断。
- 认识：共同目标、有效约定和可见变化可能比固定岗位流水线更重要；自主不是各自为战，过程可见也不意味着所有行为都要集中批准。用户补充主动认领和主动发现问题两种入口：已有登记、安排和承接能力只覆盖部分，仍需区分无人认领、参与已有事项与沟通后的转责，不能把本人的积极意愿写成对其他人责任的覆盖。
- 待定：何时自己决定，何时征求意见，何时重新形成共同约定？同人跨活动、多人并行和临时求助如何接续？怎样避免透明变成监控、协同变成等待？具体推演无人事项首次认领、两人同时认领、新问题去重、已有负责人时参与、建议与共同承诺的区别；见[19号主动发起](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md#initiative-entry)，原开发待办TD-078尚未实施。
- 验证：跟随一项真实工作跨人或跨执行方式推进，记录实际沟通、依赖与等待。本次用户提出时效疑问，AI核实断点并提出闭环建议，用户认可后沿原TD-079登记和分派，作为[主动改进案例](#deterministic-coordination)；未观察到益明开始新增实现，不能宣称无人提示发现或原生认领功能已通过。继续比较哪些登记帮助接续，哪些只增加负担。
- 相关：TB-01、TB-02、TB-07、TB-08、TB-09、TB-10、TB-12、TB-13、TB-19、TB-26、TB-27、TB-28
- 来源：[用户探索方向与助手命题](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/01_logs/26%E5%8F%B7%E8%AE%BE%E8%AE%A1%E7%90%86%E5%BF%B5%E5%85%B1%E5%88%9B%E8%AE%B0%E5%BD%95.md#teambuddy-method-exploration)、[既有设计之道](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#principle)
- 落地关联：TD-078保留主动参与与转交的产品入口；TD-079本轮分派提供真实实践案例，不替代TD-078工程验收。

## TB-31 · 个人的判断与经验，怎样成为组织可以继续使用的智慧
- 类别：探索命题
- 领域：组织探索
- 落点：团队协作、知识库、共同方法
- 讨论：已有建议
- 优先级：持续探索
- 诉求：不同人的认识能够汇合、被理解和质疑，在下一次行动中继续发挥作用。
- 认识：助手提出的开放命题：记录只是起点，共同认识还需要保留来由、分歧与适用条件，并在后续工作中被采用和检验；文档数量不代表组织智慧。
- 待定：哪些经验值得共享，谁来判断它适用于下一件事？少数意见和失败怎样留下？AI总结把分歧抹平或读者理解不同，应怎样发现和纠正？
- 验证：追踪一条从会议产生的认识，经过登记、争议、采用，再到另一项目反馈；同时找一条保存了却没人能用的记录，比较问题出在哪里。
- 相关：TB-05、TB-06、TB-07、TB-14、TB-15、TB-16、TB-17、TB-18、TB-23、TB-25、TB-27
- 来源：[用户探索方向与助手命题](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/01_logs/26%E5%8F%B7%E8%AE%BE%E8%AE%A1%E7%90%86%E5%BF%B5%E5%85%B1%E5%88%9B%E8%AE%B0%E5%BD%95.md#teambuddy-method-exploration)、[既有认知流动讨论](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#cognition)
- 落地关联：待共创，尚未确定落地安排

## TB-32 · 怎样判断团队更有价值、成员也在成长
- 类别：探索命题
- 领域：组织探索
- 落点：团队协作、共同方法
- 讨论：已有建议
- 优先级：持续探索
- 诉求：建设是否值得，应由真实问题解决得怎样、共同能力是否增长来判断。
- 认识：助手提出的开放命题：成果质量、人的负担、判断与学习、协作可靠性都值得观察；不能用生成量、任务数或AI运行时长代替价值，也不预设一套绩效考核体系。
- 待定：什么变化算改善，谁的体验需要进入评价？速度与质量、个人效率与团队收益冲突时怎样判断？困难问题与失败探索的贡献如何被理解？
- 验证：选一次真实试点，保留使用前的具体困难、实际结果、参与者反馈与意外成本；寻找与预期相反的证据，再决定继续、调整或停止哪部分建设。
- 相关：TB-11、TB-14、TB-16、TB-17、TB-20、TB-21、TB-22、TB-25
- 来源：[用户探索方向与助手命题](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/01_logs/26%E5%8F%B7%E8%AE%BE%E8%AE%A1%E7%90%86%E5%BF%B5%E5%85%B1%E5%88%9B%E8%AE%B0%E5%BD%95.md#teambuddy-method-exploration)、[既有人的体验讨论](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#principle)
- 落地关联：待共创，尚未确定落地安排

## TB-33 · 管理方法怎样从实践生长，并持续接受修正
- 类别：探索命题
- 领域：组织探索
- 落点：团队协作、父项目、共同方法
- 讨论：已有建议
- 优先级：持续探索
- 诉求：敢于提出自己的管理思想，也能让实际经历改变它，逐步形成团队可使用的方法。
- 认识：助手提出的开放命题：从一个问题形成当前解释，用真实案例检验，再把有效做法沉淀进共同方法；完整初期能力与按需使用可以并存，实践中发现冗余就减掉。 用户明确26总纲／17作战图要持续回看；已确认目标与新建议分开，修订由实践证据进入原条目。 一次失序由原维护者修正，反复发生再由教练提出规则或工具改进；不把教练变成每步审批。
- 待定：怎样分清偶然成功、特定场景经验和可迁移方法？谁能提出修订，怎样处理反例、旧版本和项目例外？如何避免规范越来越多却不再服务真实工作？
- 验证：取一条已采用的规则，记录一次支持案例与一次失效或冗余案例，修订后在下一项工作检验；允许结论是保留、限定、简化或撤销。
- 相关：TB-04、TB-12、TB-13、TB-16、TB-17、TB-19、TB-20、TB-21、TB-23、TB-24、TB-25
- 来源：[用户探索方向与助手命题](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/01_logs/26%E5%8F%B7%E8%AE%BE%E8%AE%A1%E7%90%86%E5%BF%B5%E5%85%B1%E5%88%9B%E8%AE%B0%E5%BD%95.md#teambuddy-method-exploration)、[既有演进讨论](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#evolution)、[规范漂移问题](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/01_logs/26%E5%8F%B7%E8%AE%BE%E8%AE%A1%E7%90%86%E5%BF%B5%E5%85%B1%E5%88%9B%E8%AE%B0%E5%BD%95.md#active-governance)
- 落地关联：本次教练建议已转为父级闭环并接受反例修订，见[22号](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/22_%E4%B8%BB%E5%8A%A8%E7%BA%A0%E5%81%8F%E9%97%AD%E7%8E%AF_%E5%AE%9E%E6%96%BD%E4%B8%8EThoth%E6%96%B9%E6%A1%88%E6%A0%A1%E5%87%86.md)；跨项目有效性待实践

## TB-34 · 项目集、共同目标与跨项目承诺
- 类别：建设议题
- 领域：跨项目协作
- 落点：团队协作、Thoth、父项目
- 讨论：已有建议
- 优先级：待触发
- 诉求：用很多项目相互依赖的情境，检验局部自主能否形成可验证的共同成果，找出小团队设计遗漏。
- 认识：平级登记保存身份；目标／项目集是多对多分组；依赖是有条件的承诺。单项目完成率不能代替整体价值，摘要要保留版本、覆盖、未知与分歧。
- 待定：共同成果由谁验收，跨项目冲突谁协调？依赖变化怎样通知并重作约定？人同时被多个AI请求时怎样取舍？受限信息怎样只共享允许披露的影响？
- 验证：合成推演全绿却未集成、上游接口变更、同人多任务冲突、混合版本汇总、共同故障、多方共享成果；再选一条真实跨仓依赖验证，未做规模负载测试。
- 相关：TB-02、TB-07、TB-10、TB-11、TB-12、TB-14、TB-22、TB-23、TB-30、TB-31、TB-32
- 来源：[26·规模推演](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#scale)、[推演与蓝图维护来由](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/01_logs/26%E5%8F%B7%E8%AE%BE%E8%AE%A1%E7%90%86%E5%BF%B5%E5%85%B1%E5%88%9B%E8%AE%B0%E5%BD%95.md#portfolio-stress-and-blueprint)
- 落地关联：概念推演，未转开发；五项焦点不变，19号首轮不自动扩围


## TB-35 · 人人可贡献，共同规范与Skill怎样更新生效
- 类别：建设议题
- 领域：组织探索
- 落点：父项目、共同方法、个人AI、团队协作
- 讨论：待展开
- 优先级：随后衔接
- 诉求：用户已给成员父仓写权限，希望大家都能贡献规范与Skill，同时要把共同管理的细节想清楚，先登记待讨论。
- 认识：技术写权限、改进建议、共同方法确认、版本发布及项目采用是不同环节。当前方法包保持0.3.0，不把本轮讨论当新流程生效；父仓维护源若可直接编辑，也要考虑AI可能在发布前读到候选内容。
- 待定：贡献放在哪里、是否按改动影响分路径？谁审阅、谁整合、谁确认共同适用，职责如何指定？怎样用案例试用，处理分歧与撤回？主分支和已采用版本怎样区分候选／有效内容，怎样通知成员及其AI并确认采用？现有工具与原规范哪些可复用、哪些真有缺口？
- 验证：后续用两位成员同时提出有冲突的方法改进推演：意见不丢、当前规则可识别、候选不会提前生效，确认的改动有理由和试用依据、能发布采用或回退；本轮未实施此试验。
- 相关：TB-16、TB-17、TB-30、TB-31、TB-33
- 来源：[用户新增待讨论问题](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/docs/01_logs/26%E5%8F%B7%E8%AE%BE%E8%AE%A1%E7%90%86%E5%BF%B5%E5%85%B1%E5%88%9B%E8%AE%B0%E5%BD%95.md#method-contribution-governance)、[26·共同方法更新](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/c63684d3c60115065407db6de68887c7cbbd97c6/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#method-contribution-governance)
- 落地关联：待讨论；不修改现有规范、Skill、方法包或远端分支保护
