# teambuddy · IT团队协作父项目

**共同原则：顺着真实工作完成管理，让人的意图被接住，让每一次经验使下一次协作更省力。** 围绕真实问题，让不同人的判断、AI的执行和实践反馈不断汇合，形成组织可以继续使用的共同认识。个人桌面AI与Thoth内CLI／Provider执行是可共存的方向；父项目提供共同方法，AI承担过程维护，人保留关键判断与责任。

先读[26号：当前核心目标与设计理念](docs/design/26_协同平台一页纸_架构与待讨论问题.html)。它保留十四个互补视角，新增认知流动与自然登记、两种执行与工作区、诉求澄清与底座检验。既有接续、教练、作战地图、规范Skill与Git过渡继续保留；“我们的道与人的体验”持续约束后续设计实现。两路联通、共享成员权限和Wiki自动同步仍待验证。

teambuddy也承载我们对AI时代团队组织协作方法的探索：把大问题、当前认识、建设与实践反馈连接起来，Thoth是其中的重要载体。[本轮共创记录](docs/design/references/docs/01_logs/26号设计理念共创记录.md#frontend-every-information)提供全局台账的研究源入口，现含三张架构关系图、已确认的五项聚焦及18号一页作战图入口；页面每条业务信息都能查出处，草图03突出当前用户动作；真实子仓数据与模型尚未接入；当前仍为本地交付。

## 同事怎样开始

先把本父项目拉到本地，在自己的AI中打开父项目目录，然后自然表达工作：

- **“帮我完成项目入场，我参与项目A。”** AI核对身份和方法版本，按登记取得所需子仓，说明当前工作与下一步。
- **“新建一个项目B。”** AI在`projects/B/`建立独立Git、生成入口，并在本次初始化中完成父级登记；人不用另记登记步骤。
- **“接着做项目A。”** AI核对唯一入口、有效要求、已有成果和待办，按需要调用接续、变更、交接或验收方法。
- **“复看刚才哪里卡住了。”** 当前AI调用教练，修正本项目或提交方法候选，并把结果写回。

各子项目继续完整保存自己的代码与文档，Git历史独立。父仓忽略`projects/`内的子源码，只维护[登记](PROJECTS.json)和共同方法。更新父仓不会自动改变所有业务代码；AI按参与范围取得/检查子仓，不把所有项目都拉到每个人电脑。现有两个子项目：`mid-data-etl`（增量导出）和`thoth-dev`（Thoth二次开发），均在发起人机器保留原址，其他人可按登记取得到本目录下。二者均为旧仓只读登记，方法采用状态分别见[ETL](docs/adoption/mid-data-etl.md)与[Thoth](docs/adoption/thoth-dev.md)。

## 当前协作方式

Thoth上线前，以各项目登记的Git记录管理正式工作；本地准备、已提交和已在共享分支生效分别可见。Thoth未来承担跨项目作战地图与正式任务/决定/验收，临时断线不自行切换权威。Wiki承载共同理解与需求输入，页面修改不自动替换有效要求。

当前建设和验证状态只看[CURRENT](ai-workplace/CURRENT.md)。父仓远端为`https://gitee.com/jewel-lu/teambuddy.git`，远端库名由用户调整，本轮未核验远端更名；本地完成不等于已经推送或团队启用。

## 按需查方法

| 场景 | 入口 |
|---|---|
| 新建、登记和入场 | [初始化](skills/project-init/SKILL.md) · [成员工具入场](skills/team-onboard/SKILL.md) |
| 开工、变更和交接 | [接续](skills/work-resume/SKILL.md) · [需求变更](skills/work-change/SKILL.md) · [交接承接](skills/work-handoff/SKILL.md) |
| 交付和整理 | [整合验收](skills/work-deliver/SKILL.md) · [阶段保存](skills/work-save/SKILL.md) |
| 经验和方法维护 | [教练复盘](skills/coach-review/SKILL.md) · [父级巡检](skills/portfolio-review/SKILL.md) · [发布升级回退](skills/method-release/SKILL.md) |

两份主规范：[父项目](norms/01_父项目规范.md)、[子项目](norms/02_子项目规范.md)。六项共用约定由它们导航，不要求人背诵全部规则，也不要求每项任务运行全部Skill。

## 维护者入口

[工具、安装与版本交付](docs/使用与发布.md) · [项目工具契约](contracts/projects.md) · [工作动作契约](contracts/work.md) · [发布与26号同步](contracts/methods.md) · [旧项目兼容](contracts/旧项目适配.md)。

规范和Skill正文在本父仓维护；安装副本带版本，不独立修改。26号继续以研究项目为维护源，父仓保留有来源版本的阅读副本，更新时由AI在同一交付中同步并检查。不会因本仓存在副本就开启后台自动同步。
