# TASE-006登记与采用

研究与teambuddy设计共创项目以原ID `TASE-006-agent-architecture` 登记，与thoth-dev、mid-data-etl平级。原址及独立Git历史保留，本机路径只在忽略的.local/checkouts.json；共享定位见[PROJECTS.json](../../PROJECTS.json)。研究提供总纲、方案与证据，Thoth开发仍在自己的项目负责实现及验收。

本次通过0.3.0工具inspect、register预演／应用、snapshot，未采用人工绕过校验。README、AGENTS、docs/00_state/CURRENT与DECISIONS四入口如实登记；没有独立work入口，快照显示not_registered和unknown，不把17号设计作战图当正式执行账。登记动作前后子仓Git状态与HEAD一致。

read_ref为refs/heads/main，快照每次在本机解析并固定commit；首次读回737bd3ad506ebba0a02c8097943e3f4f0edd688b，不证明远端最新。authority仍为legacy/local_candidate。research-integrator是研究整合责任角色，由本共创主会话承担本轮整合，不是凭据或已完成的团队成员认证。

研究仓与父仓已采用0.3.0；方法包、发现入口、本机既有hook复用及沙盒读取核验通过。新项目入场用合成仓完整验证，实际团队、其他客户端、Thoth关联和远端共享另验。详见[22号实施记录](../design/references/docs/topics/项目规范与PMP管家/22_主动纠偏闭环_实施与Thoth方案校准.md)。
