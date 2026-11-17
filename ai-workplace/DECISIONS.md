# 父项目决定导航与解释

正式记录在[work.json](work.json)的GOV-START-01；以下引用对应operation_id，补充来由，不另维护生效状态。

## GOV-DEC-001：统一入口与独立子仓

operation_id: `decision-layout`

来源：用户在建设主会话明确要求先进入父项目，新项目在父目录内建立。新子项目默认`projects/<id>`独立Git，初始化同次父登记和本机映射；父仓忽略子代码。既有ETL保留原址登记，避免改变正在运行的工程现场。

## GOV-DEC-002：共同方法与26号维护源

operation_id: `decision-methods`

两主规范、六共用约定和十Skill在本父仓唯一维护，按情境调用；安装副本记录版本。26号设计理念以研究项目为维护源，本父仓保存生成阅读副本及直接引用，更新源后同步校验，目标副本被修改则先合并回源。

## GOV-DEC-003：本地交付与共享分开

operation_id: `decision-local-delivery`

用户提供私有Gitee地址，并明确远端暂不可访问时先完成本地，由用户手工push。本地commit不是团队共享回执。共享前核对远端已有历史、目标分支和权限，不强推覆盖。Thoth接入和企微自动化另行验收，不以启动包存在冒充已上线。

## GOV-DEC-004：既有ETL写入责任

operation_id: `decision-etl-boundary`（整合者基于实际现场作出的处理）

本轮观察到ETL另一主会话正在开发并修改CURRENT；本会话不并发写入该checkout。先在父级登记既有固定版本及入口，准备采用补丁交原整合端处理；不创建第二CURRENT或问题台账。此为保护真实现场的实施边界，不是所有既有项目都禁止纳管。
