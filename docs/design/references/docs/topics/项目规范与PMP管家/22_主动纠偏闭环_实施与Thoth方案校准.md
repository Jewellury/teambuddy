> 本文是26号阅读副本的来源摘存，维护与进一步引用回到[研究源](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/584894f1185d8f2f4e9f4e0e3130303d4612c769/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/22_%E4%B8%BB%E5%8A%A8%E7%BA%A0%E5%81%8F%E9%97%AD%E7%8E%AF_%E5%AE%9E%E6%96%BD%E4%B8%8EThoth%E6%96%B9%E6%A1%88%E6%A0%A1%E5%87%86.md)；不在此副本独立修订。

# 主动纠偏闭环：实施与Thoth方案校准

状态：本地闭环已实现并验证；远端共享、真实团队和Thoth接入仍待验。用户授权先把进入检查、有限修复、收口复验接到现有方法，再复核Thoth前后端方案；本轮不启动Thoth业务源码改造。

## 边界与分工

研究基线为e6c792aaa02b16451485a29c6a912d079a1ca1d4。另一个AI已提交此前视角索引、会议与更新包，用户明确确认其结束写入，由本主会话继续整合；不回退那些提交。父仓基线为a89473f066a24eb8fc9edc55ae49491fa1a93064。

主会话负责方案、规范与Skill、版本采用及最终验收；closure_tools_impl在独立工作树实现工具／契约／测试；closure_hook在另一独立工作树实现本地提交触发；closure_audit独立审查行为和反例；thoth_closure_review只读复核Thoth方案和源码。独立工作树避免共享index与文件写入冲突。

父级工具必须保留旧ID与布局，不要求研究仓先正式登记；检查结果为派生证据，不能成为第二份Task、要求或决定。自动修复限工具自身明确生成的缓存等可重建内容，不执行项目配置中的任意命令，不改未知文件／身份／业务状态。语义正确、写端独占、团队共享及模型可靠性另行判断。

## 实施与验证记录

采用同一工具的四个动作，不新增工作账：

```text
python TOOL_ROOT/tools/project_check.py enter --repo ROOT --profile PROFILE --paths OWNED_PATHS
python TOOL_ROOT/tools/project_check.py repair --repo ROOT --profile PROFILE
python TOOL_ROOT/tools/project_check.py repair --repo ROOT --profile PROFILE --apply --plan PLAN_ID
python TOOL_ROOT/tools/project_check.py save --repo ROOT --profile PROFILE --paths OWNED_PATHS --delivery index
```

本仓配置为 `docs/00_state/project-check.json`，父仓为 `ai-workplace/project-check.json`。进入时未取得正文指纹的既有文件，保存时不能倒推干净；核对归属后显式承接仍保留起点内容未知。实际 index／commit 必须自含必要依赖，不拿工作区文件补缺。CURRENT抽取结果明确标为“入口声明，未做语义核验”。

work-resume负责进入，work-save负责收口，portfolio-review汇总有范围的检查，coach-review只把反复问题转为方法候选。自动修复首期只重建工具自有context缓存；不自动改语义、搬目录或清理未知文件。

独立审查已发现并推动修正三个具体问题：最初快照扫描了未声明文件正文；换行等价未尊重Git的`-text`属性；hook幂等安装路径可能忽略另一个安装写锁。修订后须分别用私有哨兵、字节差异和已存在锁的反例复核。receipt摘要用于检测意外修改，不是本机攻击者无法伪造的签名；本地hook可绕过，不替代服务端权限。

### 实际结果与验证边界

| 检查 | 实际结果 | 不能据此推断 |
|---|---|---|
| 父工具整合回归 | 119项完成，117通过、2项因Windows symlink权限跳过；真实junction反例通过。长路径用例已消除检出目录长度假设，hook测试兼容Windows错误输出编码 | 未覆盖操作系统不允许创建的真实symlink |
| HTML修正版 | 随后29项checker测试完成，28通过、1项上述权限跳过；独立反例验证搜索属性／注释／script文字不产生伪链接，实际href/src缺件仍拒绝 | 没有重跑未受影响的全套，不宣称涵盖所有Markdown方言 |
| 独立审查 | 全文读取范围、-text字节比较、域内同大小同mtime漂移、迟认领、实际交付缺件、profile漂移、repair计划过期、缓存篡改、未知锁及junction均有实际反例 | receipt/hash只防误操作，不是认证机制；无锁不证明无其他写端 |
| 本机采用 | 父仓与研究仓采用0.2.1完整包，各有十个Skill发现入口；0.2.0试用版保留不覆盖 | 文件安装不等于所有客户端自动发现、触发与真实成员采用 |
| 真实接续 | 两仓已运行进入检查；研究仓实际执行修复预演／应用、暂存交付检查与本机hook，交付按最终Git树复核 | 工具在本轮中途才安装，不能倒推本轮此前操作均已被监测 |
| 方案与页面 | 17生成器、依赖／ID校验通过；浏览器展开D-03看到前后端、版本范围、只读接入与依赖；26蓝图版面已目视核对 | 18仍为合成草图，没有运行Thoth前后端业务测试 |

整合中，真实暂存又发现两项问题：HTML中的搜索索引文字被早期检查器误当链接，已在0.2.1以HTML标签解析修正；研究仓Git文本归一会改变包中清单记录的原始字节，已补`/.team-governance/versions/** -text`。父仓已有该规则。两处跨仓SEELE背景引用改为保留出处、固定提交及外部取得缺口，不复制外部全文，也不假装团队已可访问。

0.2.0未完成收口的回执和失败报告已在各仓忽略区归档。更换检查版本前核对所有Git变更均属于本轮明确写域；0.2.1重新进入，不删回执来掩盖未知变化。最终save逐项显式承接进入前已经存在的本轮修改。

本机安装器的私有临时目录ACL曾阻止Codex沙盒读取包。经用户对0.2.0及0.2.1目录分别明确授权，仅给两仓这两个本轮版本增加本机`CodexSandboxUsers`读取和执行权限；实际沙盒读Skill及运行`--help`通过，保留版可读也避免Git把不可读文件误报为删除。没有开放写权限或改变包内容，父仓更早的0.1.0未动。通用安装器的跨账户目录权限处理尚未改造，其他机器安装仍需验证实际读取；Git克隆和本地安装不是同一种验证。

Skill创建器的quick_validate因运行时缺少PyYAML未能执行；没有安装全局依赖。现有methods验证器已核对十项frontmatter、包内直接链接、文件集合与摘要，且已安装工具实际运行，不能把这些结果冒称quick_validate通过。

核验结果保留两个提示：研究仓多个当前主题标题由整合者确认都属于当前有效说明；父仓历史分界后的“当前接续”标题被排除出上下文。未为追求零警告改写有效正文。旧DEC-011的历史schema例外保留，未把新工具结构检查当成旧决策全语义校验。

### 下次怎样自然继续

AI先读AGENTS／README／CURRENT，再由work-resume按profile进入；明确本轮正文写域。工作中照常完成任务；来源变更后只对自有缓存做有指纹的修复。收口更新原入口，明确暂存本轮文件并运行save(index)，普通commit由本机hook复核；随后核对真实commit。下一轮在已核验提交上save(commit)后renew。

本机hook可被绕过，克隆不会自动带走`.git`配置。桌面会话启动自动触发、WorkBuddy／Claude原生发现、弱模型效果、真实多人协作、远端共享均未验证。研究仓仍未自动登记为第三个子项目，Thoth／ETL未被接管。

## Thoth方案校准

三条推进链及首轮D-01—05仍合理。19号已补检查结论、信息可用性与正式动作的区别，重点修订D-01／03／04／05／13／14，完整写链不再成为检查结果只读接入的前置。前端在原项目区／字段／来源侧栏显示范围与差异，不新建审计主导航；AI上下文与所见快照同时绑定来源版本和检查覆盖。

Thoth仍为100593a7563c78c05d1d96c2f15eeba589effa84且只读检查时工作区干净。旧project-index记录6afe44c，Wiki outbox旧待办与静态代码有差异，需原整合端分别核对历史表述和实际行为。getTaskContext(old revision)仍返回当前内容，不能用作历史快照。没有运行Thoth测试、接模型或修改业务仓。

本轮结论与实际结果最后回填[17号](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/584894f1185d8f2f4e9f4e0e3130303d4612c769/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/17_teambuddy%E5%85%B1%E5%88%9B%E4%B8%8E%E5%BB%BA%E8%AE%BE%E5%8F%B0%E8%B4%A6.md)、[19号](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/584894f1185d8f2f4e9f4e0e3130303d4612c769/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/19_Thoth%E5%BC%80%E5%8F%91%E5%8F%B0%E8%B4%A6%E4%B8%8E%E5%88%86%E6%B4%BE%E6%96%B9%E6%A1%88.md)及[20号](https://gitee.com/jewel-lu/tase-006-agent-architecture/blob/584894f1185d8f2f4e9f4e0e3130303d4612c769/docs/topics/%E9%A1%B9%E7%9B%AE%E8%A7%84%E8%8C%83%E4%B8%8EPMP%E7%AE%A1%E5%AE%B6/20_Thoth%E5%BC%80%E5%8F%91%E6%96%B9%E6%A1%88%E5%AE%A1%E8%AE%A1.md)；26保持总纲，CURRENT保持唯一实时入口。

研究仓已完成一次真实index收口、普通commit触发、实际commit树复验及renew接续；父仓按已保存研究提交同步11份阅读文件并核验来源。最终提交号以本轮交付回复和Git历史为准，不为回填本文自身SHA再改本文。
