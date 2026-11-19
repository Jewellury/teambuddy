> 本文是26号阅读副本的来源摘存，维护与进一步引用回到[研究源](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/ee2ffbb1b08e3630b379722cdebec5ea52dfdb43/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/18_Thoth%E5%89%8D%E7%AB%AF%E5%8D%8F%E4%BD%9C%E8%8D%89%E5%9B%BE.md)；不在此副本独立修订。

# Thoth 前端协作草图

[打开真实进展草图](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/ee2ffbb1b08e3630b379722cdebec5ea52dfdb43/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/18_Thoth%E5%89%8D%E7%AB%AF%E5%8D%8F%E4%BD%9C%E8%8D%89%E5%9B%BE.html) · [17号全局作战图](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/ee2ffbb1b08e3630b379722cdebec5ea52dfdb43/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/17_teambuddy%E5%85%B1%E5%88%9B%E4%B8%8E%E5%BB%BA%E8%AE%BE%E5%8F%B0%E8%B4%A6.html#frontend) · [19号方案与分派](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/ee2ffbb1b08e3630b379722cdebec5ea52dfdb43/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md)

## 当前所见

本页 Thoth 端从 `595f5c27aa13f25b87e7274aa587cef3ef3203e2` 的原 NTH 账导出，保留31条阶段与事项。TD-076 是工程已验证的名册改造，原回执保留提交、审阅、修正与工程核验；TD-079 的记录及时性研究已补充记录形成和接续实证，研究验证与真实采用分开；TD-080 的离线阶段实测已进入原项回报，仍记作进行中；下一步用一例真实跨项目判断对照首屏排序。FOFRelay 的2条原事项及其来源版本继续保留。下面“进展先汇合”所述旧快照用于回查，首页显示的版本见各项目的来源入口。

<a id="portfolio-rounds"></a>

## 跨项目找事项与回报（NTH-TD-080）

例如，先在“跨项目工作”选“已有回报”，点开 TD-076，进入任一份提交或审阅的来源详情；关闭后原事项仍展开。切换目录到 FOFRelay，展开 W-2，可以分别查到原责任人、拟接手者和登记声明。两个项目里的同名 ID 通过项目、快照与事项三者定位；人的查看和 AI 提问预览都带上该项目的固定快照。

首屏默认展示原账记为 doing／running 的工作，带当前责任与下一步；已完成／已验证事项收起，项目卡保留数量与筛选入口。阶段、依赖及历史图可以独立展开。目录支持按编号、标题、负责人检索，每页八项。阻碍、暂停、待返工和未知状态可在“阻碍或状态待核对”查看，已记录的待接续／退回单列。优先展示需要处置的工作；完成项可在“全部协作事项”查回。报告按原账顺序每组五条，点击标题查看提交依据、贡献者及其归属、分支验证、整合和接受的独立声明。原数据未显式标记“第几轮执行”时，列表序号只表示报告顺序。Git 接续按原操作单列，研究或审阅报告也不创建新的可执行 Task。目录总数是选定快照及当前筛选下的匹配条数，翻页可逐项核对；项目卡的“来源”保留该快照的提交、读到的文件、缺件和未知。离线快照只能展示上次导出的版本。

这个首页沿[26号管理视角](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/ee2ffbb1b08e3630b379722cdebec5ea52dfdb43/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#map)回答平级项目的当前进展、卡点、需要谁判断以及依据。按[17号蓝图](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/ee2ffbb1b08e3630b379722cdebec5ea52dfdb43/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/17_teambuddy%E5%85%B1%E5%88%9B%E4%B8%8E%E5%BB%BA%E8%AE%BE%E5%8F%B0%E8%B4%A6.md)的 ARC-01，项目、事项和执行环境分别有自己的身份；按 ARC-07，地图从有权读取的原记录派生。UI-01／02对应首页与项目入口，突出进行中、阻碍和待接续；UI-03／04对应事项详情里的责任、下一步、要求与决定依据；UI-05／06对应提交、审阅、整合与接受的回报和证据。个人 AI 可以在原工具里工作、按项目回传固定依据，内部执行则走正式 Task／Workspace 的授权链，两条路径汇到同一协作事项。离线页尚无认证查看者，只能按原账呈现接续安排。仅工作账有来源时，页面说明推送结果尚未核验；有可见、可归属的第二份证据后才可并列说明差异。

| 视图 | 正式 Thoth 可复用的部分 | 接入还需要做的事 |
| --- | --- | --- |
| 事项、字段、关系、回报详情 | 协议 `CollaborationSnapshot`、Core 投影和 Daemon 读适配已提供字段出处、独立回报及覆盖；App 的 `collaboration-map-view.tsx`、`collaboration-progress-reports.tsx`、`collaboration-map-evidence.tsx` 消费这些事实。 | 将分页的事项与回报目录接到现有显示组件；继续保留来源值、未知与上下文版本。 |
| 跨项目概览和检索 | 离线页组合各自验证过身份摘要的单项目导出；内层选择与证据可复用同一份单项目快照。 | 正式 `collaboration-map-panel.tsx` 在当前 Workspace 调用 Client 的 `listCollaborationProjects`。团队跨项目收集需要逐项目权限检查、并发／页大小限制、部分失败覆盖、每个来源独立刷新，以及撤权后清除缓存和选择。当前离线页上限是16份项目快照，单份8 MiB、合计32 MiB；UI筛选和分页没有扩大这些读取上限。 |
| 执行、登记与接受 | 原生 `native-collaboration-view.tsx` 等展示原生服务返回的关联任务、履约与处理状态；已保留快照的服务端上下文可核对所选对象。 | 本草图所读两份 Git 来源没有提供一套通用原生 Task／子任务层级、强制审阅关系或已认证个人工作箱。真实团队采纳和在线组合仍需各自验证。 |

真实验收在 Chrome 1440 和 390 像素宽分别打开 TD-076 的同一份提交回报与 W-2 的待接续，核对来源、原责任人及 AI 上下文，并检查关闭详情后的选择和空结果。分离的“合成测试项目”使用65个事项、单事项16条回报（现有回报合同上限），翻页至第16条仍可按相同快照取得依据；这些测试数据不进入共享草图。本次固定来源截图见[桌面首屏](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/ee2ffbb1b08e3630b379722cdebec5ea52dfdb43/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/assets/18_%E8%B7%A8%E9%A1%B9%E7%9B%AE%E5%B7%A5%E4%BD%9C%E5%8F%B0_%E6%A1%8C%E9%9D%A2.png)与[手机宽度首屏](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/ee2ffbb1b08e3630b379722cdebec5ea52dfdb43/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/assets/18_%E8%B7%A8%E9%A1%B9%E7%9B%AE%E5%B7%A5%E4%BD%9C%E5%8F%B0_%E7%AA%84%E5%B1%8F.png)。结构和选择回归由 `scripts/tests/test_build_thoth_work_map.py` 承载。

<a id="coach-reading"></a>

### 新 AI 怎样从页面接手

带教从一个真实选点开始。让新 AI 在不读原聊天的情况下说出原事项、有效要求、眼下要做什么、谁能决定或接受、证据读到哪一版，然后打开对应该判断的字段出处。遇到歧义，先并列“实际记录的障碍”和“建议下一动作”。教练只补会改变判断的那一条历史说明，再让接手方重述并继续同类但不同的事项。只有下一次任务确实独立用上，才有理由把一次提醒归入可复用经验。尚需前一会话举例的问题集中在[原 CURRENT](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/ee2ffbb1b08e3630b379722cdebec5ea52dfdb43/docs/00_state/CURRENT.md#coach-questions)，页面说明保存读法。

HelixHarness 在固定版本中默认查 active，完成项另查；逐项目读取进展，任务总数未知时如实表示；状态脚本给出的下一命令是建议，问题与阻碍各有工件依据。它的归档流程单独筛选跨需求稳定或已有代码、测试等证实的知识。这提供了两个可借鉴的做法：新 AI 先看当前选点，需要时再打开更深的索引；经验升级前写明下一次在哪一类判断上可检验。我们此次只阅读上游工件，未运行 Helix 或验证其团队成效。[状态命令](https://github.com/didi/helixharness/blob/5bde4b3865cc30f678d0ca939c0b6ccd1e069557/helixharness/commands/status.md#L19-L43) · [状态脚本](https://github.com/didi/helixharness/blob/5bde4b3865cc30f678d0ca939c0b6ccd1e069557/helixharness/scripts/project_status.py#L66-L102) · [归档流程](https://github.com/didi/helixharness/blob/5bde4b3865cc30f678d0ca939c0b6ccd1e069557/helixharness/workflows/single/archive.md#L134-L150)

<a id="multiple-projects"></a>

## 第二个真实项目：FOFRelay

用户要求把有权读取的FOFRelay及待办也放进作战图。这轮扩展沿用同一正式读取链：Thoth原`.agent-os`用Markdown适配，FOFRelay用团队`team-work/v1`适配，各自从固定提交导出；草图只组合独立快照，不在研究仓另建业务解析器或影子任务账。顶部同时给出项目与接续概览，再选项目查看字段、依据和AI上下文；项目内相同的事项号不能串到其他项目。

FOFRelay来源为`bf03483846fce295f48253676a5fea7d2147567b`的`ai-workplace/work.json`修订3。原账有两项：W-1“项目初始化与成员入场”、W-2“Relay投前AI原生试点方案”；两项都仍记作`ready`，负责人都是`jiwaiji`。W-2交接是`offered`，拟接手人为`jewel-lu`，还不是已承接。登记中的Claude及其人类归属是来源声明，不冒充Thoth已认证身份。方案正文不在本次读取范围，页面只保留它的来源引用。

W-1的下一步仍含已过时的推送准备文字；`CURRENT`另报告共享核验完成。程序忠实呈现原工作账，不根据摘要悄悄改掉状态。原项目在该提交的 CURRENT 已说明，这是创建操作的历史 payload；本快照只读了 work.json。若实际又有了下一步，由有权者按原工作操作登记，之后重新导出。`local_candidate`也是原回执状态，不代表程序刚核验远端失败；本次取得的固定Git提交与业务接受是不同证据。

**有权看项目，不等于每项工作都由当前查看者接手。** 本机Git保存的登录信息不能直接充当已验证的Gitee用户身份；本次账号接口未成功验证，离线页继续显示未认证观察视角，不把`jewel-lu`的待接续自动映射给`zgq456`。当前组合是明确选取的两个项目，不宣称已自动发现所有授权仓库；也不是带撤权能力的在线个人工作台。

实际实现、核验版本与未覆盖部分见[20号本轮审计](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/ee2ffbb1b08e3630b379722cdebec5ea52dfdb43/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/20_Thoth%E5%BC%80%E5%8F%91%E6%96%B9%E6%A1%88%E5%AE%A1%E8%AE%A1.md#fofrelay-map)。FOFRelay原账、归属、提议和方法包不因展示发生修改。

用户认可复盘后已恢复实施；状态来自原NTH账，工程完成与真实接入验收分开。当前页面已使用本次thoth-dev改造的真实记录：已验证的读链阶段NTH-MS-020及四项工作NTH-TD-056—059继续保留；身份与工具接入阶段NTH-MS-021及四项工作NTH-TD-060—063继续承接，063的窄屏已验证，真实账号联调仍待配置；追加安排登记阶段NTH-MS-022及NTH-TD-064—066，以及多分支回报阶段MS-023和TD-067—069。它是固定提交的离线展示快照，不是实时服务；正式RPC、App接入及本机整链已由NTH-TD-057—059完成工程验证，依据NTH-EV-081；离线文件与正式服务是两种消费方式。当前离线查看者身份未建立，因此显示“本次工作视角”，不伪造个人待办或接手人。

身份阶段仍按原证据解释：TD-060—062的`done`指实现完成，工程检查已有EV-082／083／085证据；TD-063的`blocked`指真实OAuth应用与桌面连接配置尚缺，MS-021因此仍为`doing`。它们与MS-022已通过的安排登记增量不是同一验收范围。阶段的“当前证据”和“下一步”直接展示，验收条件可展开，字段仍可点出处。本轮正式App也采用相同语义，保留已有完成项和原状态。

<a id="progress-before-merge"></a>


原生协作事项阶段MS-024与TD-070—072已按AC-036完成工程验证，证据见原NTH-EV-087；该工程检查点为`a81c31a6e5b738d8bbb8db999ae3487b1241ed66`，原22条记录的完成状态和两份历史回报继续保留。后端实际公开API、正式App、宽窄屏与两份受托授权撤销通过；API是两位合成成员，浏览器是一位合成成员的两个AI连接，不代表真实团队已采用。该快照仍由Git原账导出，不表示真实项目已迁入原生Thoth。


自然承接阶段MS-025及TD-073—075已按AC-037完成工程验收，证据回原NTH-EV-088。该阶段来源为`a7c96c1541857069bf043f31f8997e95eaf6fdb4`，当时快照`51615354905df8050e9eb2e3493341ef3b06b41d3939b6f234f6d728e4a9d808`；共26条记录，仅推进本片四条，前22条业务字段与历史回报逐项核对不变。正式页面已验证有来源的会议安排、待定／撤回、更正、本人承接、要求差异和依据更新；公开接口与页面使用合成Gitee边界，两位测试身份不等于真实团队采用。AI登记进展不要求Thoth另起执行；会议已安排负责人时，项目有写权限的成员可受人指示统一登记，分别保留依据、实际登记者和负责人；不要求负责人再认领，也不补造本人同意。登记不自动改变已确认要求、启动测试或认定验收。

此前`10167ee98c790a0faf1ea6662f4762a5226ebb72`快照有27条，TD-076当时为待领取。上次交接前从`93c2220d458a77e9b94bddad2ec4efcee55ec255`导出（`743fcdc04be8e33cdf46feedbefaaf3c4605b236f6e80c4c2b96e07295a44411`），共31条：保留原27条，追加已验证的TD-077、多种主动参与／转交待设计TD-078，以及指派liuyiming的记录及时性调研TD-079和多项目／多轮呈现TD-080。除TD-076推进到方案阶段doing外，原有事项状态与历史回报保留。真实OAuth配置仍回TD-063。

在该旧快照，TD-076保留早期用户转述，追加益明／liuyiming的固定方案提交和本次独立审阅两份回报，点开可看分别是谁回报、哪个版本和什么结论；不等待功能分支合并。原方案需按用户新选择改为父仓姓名／Gitee账号／昵称名册，尚无功能交付或业务接受。TD-079是zgq按用户指示发起、指派liuyiming的ready工作，没有虚构对方已开始。当前通用回报能留痕，专用送审流程、手工子任务层级和完整转交入口仍是明确缺口；见[19号范围](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/ee2ffbb1b08e3630b379722cdebec5ea52dfdb43/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md#work-breakdown-review)。

## 进展先汇合，代码可以后合并

这是用户确认的验收预期，具体正反场景见[19号验收表](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/ee2ffbb1b08e3630b379722cdebec5ea52dfdb43/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md#progress-before-merge-acceptance)。执行AI先在各自分支保存报告和证据；本次整合负责人的AI读取已共享的固定提交，把协作所需的回报独立写进共享原事项。程序再把同一原账送到正式页面和18号，不要求先合并功能代码。

本片已按NTH-EV-086完成Git读链工程验收；上一工程验收检查点为`4e918358f5eba9e2471826bd5b4f20c5e374e224`。本次以原NTH-TD-069承接前后端贡献，新增阶段MS-023及工作TD-067—069；原14项继续保留。选中事项可并列查看各份回报：谁的贡献、做了什么、问题、下一动作，以及报告、被测代码、要求各自的固定版本。分支验证、代码整合、集成验证和整体接受分别展示；没有记录就显示未知，不能用测试通过代替人的接受。历史回报保留报告当时的状态，当前整合结论看原事项的验证说明与证据。

实际读取的出处是共享原账中的回报区块。区块里引用的分支报告或代码目标不会被前端自动打开、拉取或宣称已核验，人的名称也只是原记录归因。正式服务的选点提问从已保留的同版本快照取值，客户端不能自行塞入一段回报当作服务端依据。草图继续消费相同导出格式，不再另写一套文档解析器。

未记载、明确空集合、歧义和不可读分别保留；重复标记、坏格式、示例文本和超限记录不能悄悄成为进展事实。本片提供Git方式的有据汇合与读取，自动分支发现和真实多人采用仍待验证；原生事项、回报与修正并发另由AC-036／EV-087验证，不能反推本Git快照已切换权威。

<a id="record-maintenance"></a>

## 从实践中确认的分工

**把少量关键记录维护好，是AI必须承担的工作；程序负责让这些记录稳定地流动到各处。**

人继续自然地讨论、安排、判断，AI承接记录和更新，系统把来源、变化与缺口呈现出来。这是用户确认的设计原则：人的真实安排及执行证据→AI维护原项目记录→程序读取带版本和出处的信息→人的作战图与AI上下文共用→反馈回到原记录。

“少量关键记录”按事项保留有效目标、责任与下一动作、变化决定、结果与验收依据，复用已有入口；需要的证据不能因追求简短而省略。会议、群聊、口头或电话安排可以先发生，AI在已有授权下整理和写回；未记录不等于现实没沟通，提议也不自动成为承诺。

本轮自动化从已提交的选定记录开始，来源选择是明确配置，页面不会自动理解全仓或证明团队整体进展。会议提炼、正式写回和真人身份仍待验证；正式服务已保留可核验的所见快照，空值兼容扩展为未分派／未记载／歧义／不可读。旧快照没有细分原因时保持未知。显示“验证通过”需要可继续查看其验收证据，读取状态本身不完成验收。

这轮经验已归入[19号后续开发要求](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/ee2ffbb1b08e3630b379722cdebec5ea52dfdb43/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md#record-maintenance-lessons)；[20号](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/ee2ffbb1b08e3630b379722cdebec5ea52dfdb43/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/20_Thoth%E5%BC%80%E5%8F%91%E6%96%B9%E6%A1%88%E5%AE%A1%E8%AE%A1.md#record-maintenance-followup)区分已修复、仍待实现及本次文档核验，实际状态继续回子仓原NTH记录。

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

[导出快照](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/ee2ffbb1b08e3630b379722cdebec5ea52dfdb43/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/18_Thoth%E5%8D%8F%E4%BD%9C%E5%BF%AB%E7%85%A7.json)记录项目、原ID、字段值、来源文件、固定commit、行段、原文与内容指纹。每个字段分别引用来源；关系引用原依赖记录；统计从同一快照计算并列出条件和全部状态输入，未知不算零。来源不可读、未记载和明确未分派不能解释成现实中没有沟通。页面中的中文译述保留原英文，只有原字段完全匹配时使用，来源改变后显示新原文，避免旧译文掩盖变化。

本轮读取器只读取明确选择的已提交材料；未提交内容不会悄悄进入快照。Git模式不创建Thoth Task或权威数据库。读取采用一次解析的提交，拒绝越界路径和Git链接对象，清理会重定向仓库的Git环境变量。Markdown代码示例、注释和子标题中的历史字段不作为当前元数据；原文始终是数据，不产生执行授权。

来源、设计、教练不是三个并列业务系统。来源贴近每个信息点；设计在17／19；教练是围绕所选事实的复看动作，仍由现有AI与Skill承担。

## 人和AI读同一份依据

点击字段、连线或数字，侧栏显示原值与引用。选“围绕此处与AI继续”或“请教练复看”可以预览请求，包含项目／对象／字段、显示值、原值、所见snapshotId、关系、统计组成、来源与覆盖。没有连接模型，不发送消息、不改事项，也不替人安排下一位。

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

经核验的结果保存为[FOFRelay导出快照](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/ee2ffbb1b08e3630b379722cdebec5ea52dfdb43/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/18_FOFRelay%E5%8D%8F%E4%BD%9C%E5%BF%AB%E7%85%A7.json)。两份快照都保留各自的内容摘要、来源提交、字段行号；JSON来源另带JSON Pointer。界面中的交接细节和提问上下文来自所选项目的同一份快照，不从另一个项目猜人名或动作。

先验证新导出，再将其更新为研究仓的`18_Thoth协作快照.json`。CLI拒绝覆盖既有输出，避免误写来源；研究仓生成命令：

```text
python scripts/build_thoth_work_map.py
python scripts/build_thoth_work_map.py --check
```

Thoth的protocol定义快照，core做纯投影，daemon读取Git，导出入口复用这些模块。研究仓构建器只验证摘要和引用、转义并打包JSON，不重复解析业务Markdown。模板是`scripts/templates/thoth-work-map.html.in`，链接相对生成后的18号页面；不能把模板当独立页面。正式RPC已复用同一读取模块，App通过现有Workspace的Tasks／Schedules旁新增“协作图”入口，三类客户端查询负责发现项目、读取快照和请求选点上下文。

## 本轮验证与边界

NTH-EV-080记录早期固定读取与离线草图；NTH-EV-081记录正式Client/WebSocket、服务端保留快照与真实App验收。主会话实际构建daemon和Web，在隔离运行环境中读取真实源码提交的独立副本，对照字段原值、出处、任务统计组成和提问所见版本，检查Tasks／Schedules导航，实际撤销绑定后旧图及旧上下文消失；未调用模型或发起业务写入。1440／700宽度截图已目视核对，窄屏地图保留横向滚动。

真实来源副本保留原提交和文件，不是合成项目；它隔离共享checkout的Git元数据刷新干扰，原仓HEAD／状态与副本HEAD／状态／index字节均核对未变。来源异常、V1→V2、重启、撤权、过期和损坏反例见[20号正式读链审计](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/ee2ffbb1b08e3630b379722cdebec5ea52dfdb43/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/20_Thoth%E5%BC%80%E5%8F%91%E6%96%B9%E6%A1%88%E5%AE%A1%E8%AE%A1.md#formal-read-chain)。详细工程证据在Thoth原NTH-EV-081；18只展示所选提交的原记录，不再建立完成状态账。

原NTH-EV-081的读链验收不覆盖多人身份、Gitee登录、AI委托、完整验收报告正文读取、真实模型回答、正式写链、云部署和真实团队使用；身份工程另由NTH-EV-082记录。当前“验证记载”取原事项Verification行及其出处，完整报告未选入读取范围时明确提示，不能把状态文字当验收全文。用户对正式产品的反馈与工程验证分开，Gitee身份与仓库权限沿用已按DEC-035获准实施；后续NTH-MS-021新增显示，原读链验证保留，实际联通仍待证据。

前几轮合成草图用于澄清信息密度、个人动作和逐字段出处，已由真实来源视图替换。原讨论保留在[共创记录](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/ee2ffbb1b08e3630b379722cdebec5ea52dfdb43/docs/01_logs/26%E5%8F%B7%E8%AE%BE%E8%AE%A1%E7%90%86%E5%BF%B5%E5%85%B1%E5%88%9B%E8%AE%B0%E5%BD%95.md#frontend-draft-01)及Git历史；[26号总纲](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/ee2ffbb1b08e3630b379722cdebec5ea52dfdb43/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#blueprint)继续约束目标、自然接续和认知流动。

历史身份／安排检查点依据NTH-EV-082：TD-060—062实现完成，TD-063的窄屏缺口已由NTH-EV-083关闭，真实接入仍待配置；MS-021不宣称全部验收。当时固定检查点为6f8256ff827cfc801a0465a802ad7278b8748af9：NTH-EV-085已完成独立交叉审计和修复复验，D-07的TD-064—066及MS-022在recorded-only增量内验证通过。此前完成项与阶段历史继续保留；普通原生地图与自然接续此后分别按AC-036／037取得工程证据，真实账号接入仍待验证。实际状态沿原台账追加。详情见[19号当前推进](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/ee2ffbb1b08e3630b379722cdebec5ea52dfdb43/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md#identity-checkpoint)，继续保留原MS-020及四项完成工作。
