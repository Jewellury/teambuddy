> 本文是26号阅读副本的来源摘存，维护与进一步引用回到[研究源](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/9822eed20f8bf148d766de06c977a54297a7b799/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/18_Thoth%E5%89%8D%E7%AB%AF%E5%8D%8F%E4%BD%9C%E8%8D%89%E5%9B%BE.md)；不在此副本独立修订。

# Thoth 前端协作草图

[打开真实进展草图](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/9822eed20f8bf148d766de06c977a54297a7b799/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/18_Thoth%E5%89%8D%E7%AB%AF%E5%8D%8F%E4%BD%9C%E8%8D%89%E5%9B%BE.html) · [17号全局作战图](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/9822eed20f8bf148d766de06c977a54297a7b799/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/17_teambuddy%E5%85%B1%E5%88%9B%E4%B8%8E%E5%BB%BA%E8%AE%BE%E5%8F%B0%E8%B4%A6.html#frontend) · [19号方案与分派](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/9822eed20f8bf148d766de06c977a54297a7b799/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md)

用户认可复盘后已恢复实施；状态来自原NTH账，工程完成与真实接入验收分开。当前页面已使用本次thoth-dev改造的真实记录：已验证的读链阶段NTH-MS-020及四项工作NTH-TD-056—059继续保留；身份与工具接入阶段NTH-MS-021及四项工作NTH-TD-060—063继续承接，063的窄屏已验证，真实账号联调仍待配置；追加安排登记阶段NTH-MS-022及NTH-TD-064—066，以及多分支回报阶段MS-023和TD-067—069。它是固定提交的离线展示快照，不是实时服务；正式RPC、App接入及本机整链已由NTH-TD-057—059完成工程验证，依据NTH-EV-081；离线文件与正式服务是两种消费方式。当前离线查看者身份未建立，因此显示“本次工作视角”，不伪造个人待办或接手人。

身份阶段仍按原证据解释：TD-060—062的`done`指实现完成，工程检查已有EV-082／083／085证据；TD-063的`blocked`指真实OAuth应用与桌面连接配置尚缺，MS-021因此仍为`doing`。它们与MS-022已通过的安排登记增量不是同一验收范围。阶段的“当前证据”和“下一步”直接展示，验收条件可展开，字段仍可点出处。本轮正式App也采用相同语义，保留已有完成项和原状态。

<a id="progress-before-merge"></a>


本轮追加原生协作事项阶段MS-024与TD-070—072：后端契约／接口正在推进，正式页面与独立整合待接续；并非实现通过。来源更新为`4f09ae84ea3a878878d04f6bd3400ef73c1ff8dd`，原18条记录的状态、负责人、执行人、下一动作、验收与既有回报业务内容逐字段保持，来源定位随本次原账提交更新；新增四条后共22条可见记录。该快照仍由Git原账导出，不表示真实项目已迁入原生Thoth。


## 进展先汇合，代码可以后合并

这是用户确认的验收预期，具体正反场景见[19号验收表](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/9822eed20f8bf148d766de06c977a54297a7b799/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md#progress-before-merge-acceptance)。执行AI先在各自分支保存报告和证据；本次整合负责人的AI读取已共享的固定提交，把协作所需的回报独立写进共享原事项。程序再把同一原账送到正式页面和18号，不要求先合并功能代码。

本片已按NTH-EV-086完成Git读链工程验收；上一工程验收检查点为`4e918358f5eba9e2471826bd5b4f20c5e374e224`。本次以原NTH-TD-069承接前后端贡献，新增阶段MS-023及工作TD-067—069；原14项继续保留。选中事项可并列查看各份回报：谁的贡献、做了什么、问题、下一动作，以及报告、被测代码、要求各自的固定版本。分支验证、代码整合、集成验证和整体接受分别展示；没有记录就显示未知，不能用测试通过代替人的接受。历史回报保留报告当时的状态，当前整合结论看原事项的验证说明与证据。

实际读取的出处是共享原账中的回报区块。区块里引用的分支报告或代码目标不会被前端自动打开、拉取或宣称已核验，人的名称也只是原记录归因。正式服务的选点提问从已保留的同版本快照取值，客户端不能自行塞入一段回报当作服务端依据。草图继续消费相同导出格式，不再另写一套文档解析器。

未记载、明确空集合、歧义和不可读分别保留；重复标记、坏格式、示例文本和超限记录不能悄悄成为进展事实。本片提供Git方式的有据汇合与读取，自动分支发现、原生进展写入、回报修正并发和真实多人采用仍按后续范围验收。

<a id="record-maintenance"></a>

## 从实践中确认的分工

**把少量关键记录维护好，是AI必须承担的工作；程序负责让这些记录稳定地流动到各处。**

人继续自然地讨论、安排、判断，AI承接记录和更新，系统把来源、变化与缺口呈现出来。这是用户确认的设计原则：人的真实安排及执行证据→AI维护原项目记录→程序读取带版本和出处的信息→人的作战图与AI上下文共用→反馈回到原记录。

“少量关键记录”按事项保留有效目标、责任与下一动作、变化决定、结果与验收依据，复用已有入口；需要的证据不能因追求简短而省略。会议、群聊、口头或电话安排可以先发生，AI在已有授权下整理和写回；未记录不等于现实没沟通，提议也不自动成为承诺。

本轮自动化从已提交的选定记录开始，来源选择是明确配置，页面不会自动理解全仓或证明团队整体进展。会议提炼、正式写回和真人身份仍待验证；正式服务已保留可核验的所见快照，空值兼容扩展为未分派／未记载／歧义／不可读。旧快照没有细分原因时保持未知。显示“验证通过”需要可继续查看其验收证据，读取状态本身不完成验收。

这轮经验已归入[19号后续开发要求](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/9822eed20f8bf148d766de06c977a54297a7b799/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md#record-maintenance-lessons)；[20号](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/9822eed20f8bf148d766de06c977a54297a7b799/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/20_Thoth%E5%BC%80%E5%8F%91%E6%96%B9%E6%A1%88%E5%AE%A1%E8%AE%A1.md#record-maintenance-followup)区分已修复、仍待实现及本次文档核验，实际状态继续回子仓原NTH记录。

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

[导出快照](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/9822eed20f8bf148d766de06c977a54297a7b799/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/18_Thoth%E5%8D%8F%E4%BD%9C%E5%BF%AB%E7%85%A7.json)记录项目、原ID、字段值、来源文件、固定commit、行段、原文与内容指纹。每个字段分别引用来源；关系引用原依赖记录；统计从同一快照计算并列出条件和全部状态输入，未知不算零。来源不可读、未记载和明确未分派不能解释成现实中没有沟通。页面中的中文译述保留原英文，只有原字段完全匹配时使用，来源改变后显示新原文，避免旧译文掩盖变化。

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

阶段按原记录中已登记的归属关系分组；已完成阶段紧凑保留，可展开查看证据。跨阶段依赖单独标出，未确定归属的事项不擅自归类。当前快照包含三个阶段、十一项工作，新增阶段不清空已完成成果。

一次阶段收口刷新一次快照，不要求人再填一份表。浏览器普通刷新只重读已经生成的HTML，不会自动扫描仓库。机器检查通过也不等于业务接受；实现完成、验证通过和用户反馈分别保存。

在thoth-dev的`source/thoth`使用锁定Node/npm工具链：

```text
npm run export:collaboration-map -- --repo <thoth-dev仓根> --ref <完整提交> --config source/thoth/.agent-os/designs/teambuddy-map-sources.json --output <新的临时JSON路径>
```

先验证新导出，再将其更新为研究仓的`18_Thoth协作快照.json`。CLI拒绝覆盖既有输出，避免误写来源；研究仓生成命令：

```text
python scripts/build_thoth_work_map.py
python scripts/build_thoth_work_map.py --check
```

Thoth的protocol定义快照，core做纯投影，daemon读取Git，导出入口复用这些模块。研究仓构建器只验证摘要和引用、转义并打包JSON，不重复解析业务Markdown。模板是`scripts/templates/thoth-work-map.html.in`，链接相对生成后的18号页面；不能把模板当独立页面。正式RPC已复用同一读取模块，App通过现有Workspace的Tasks／Schedules旁新增“协作图”入口，三类客户端查询负责发现项目、读取快照和请求选点上下文。

## 本轮验证与边界

NTH-EV-080记录早期固定读取与离线草图；NTH-EV-081记录正式Client/WebSocket、服务端保留快照与真实App验收。主会话实际构建daemon和Web，在隔离运行环境中读取真实源码提交的独立副本，对照字段原值、出处、任务统计组成和提问所见版本，检查Tasks／Schedules导航，实际撤销绑定后旧图及旧上下文消失；未调用模型或发起业务写入。1440／700宽度截图已目视核对，窄屏地图保留横向滚动。

真实来源副本保留原提交和文件，不是合成项目；它隔离共享checkout的Git元数据刷新干扰，原仓HEAD／状态与副本HEAD／状态／index字节均核对未变。来源异常、V1→V2、重启、撤权、过期和损坏反例见[20号正式读链审计](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/9822eed20f8bf148d766de06c977a54297a7b799/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/20_Thoth%E5%BC%80%E5%8F%91%E6%96%B9%E6%A1%88%E5%AE%A1%E8%AE%A1.md#formal-read-chain)。详细工程证据在Thoth原NTH-EV-081；18只展示所选提交的原记录，不再建立完成状态账。

原NTH-EV-081的读链验收不覆盖多人身份、Gitee登录、AI委托、完整验收报告正文读取、真实模型回答、正式写链、云部署和真实团队使用；身份工程另由NTH-EV-082记录。当前“验证记载”取原事项Verification行及其出处，完整报告未选入读取范围时明确提示，不能把状态文字当验收全文。用户对正式产品的反馈与工程验证分开，Gitee身份与仓库权限沿用已按DEC-035获准实施；后续NTH-MS-021新增显示，原读链验证保留，实际联通仍待证据。

前几轮合成草图用于澄清信息密度、个人动作和逐字段出处，已由真实来源视图替换。原讨论保留在[共创记录](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/9822eed20f8bf148d766de06c977a54297a7b799/docs/01_logs/26%E5%8F%B7%E8%AE%BE%E8%AE%A1%E7%90%86%E5%BF%B5%E5%85%B1%E5%88%9B%E8%AE%B0%E5%BD%95.md#frontend-draft-01)及Git历史；[26号总纲](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/9822eed20f8bf148d766de06c977a54297a7b799/output/26_%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E4%B8%80%E9%A1%B5%E7%BA%B8_%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%BE%85%E8%AE%A8%E8%AE%BA%E9%97%AE%E9%A2%98.html#blueprint)继续约束目标、自然接续和认知流动。

本轮身份检查点依据NTH-EV-082：TD-060—062实现完成，TD-063的窄屏缺口已由NTH-EV-083关闭，真实接入仍待配置；MS-021不宣称全部验收。本轮固定检查点为6f8256ff827cfc801a0465a802ad7278b8748af9：NTH-EV-085已完成独立交叉审计和修复复验，D-07的TD-064—066及MS-022在recorded-only增量内验证通过。此前完成项与阶段历史继续保留；真实账号接入、完整native地图与接续生效仍单独处理。实际状态沿原台账追加。详情见[19号当前推进](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/9822eed20f8bf148d766de06c977a54297a7b799/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md#identity-checkpoint)，继续保留原MS-020及四项完成工作。
