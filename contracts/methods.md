# 方法包发布、安装与回退

主要工具使用Python 3.10+标准库；远端记录监测另需Node 20+，详见[监测接入](coordination.md)。程序根是包含tools/norms/skills/contracts/VERSION的TOOL_ROOT；业务目标路径必须明确传入。以下命令会写对应路径，不会push或改全局安装。

```text
python tools/methods.py build --root TOOL_ROOT --output NEW_PACKAGE_DIR
python tools/methods.py verify --package PACKAGE_DIR
python tools/methods.py install --package PACKAGE_DIR --target PROJECT_ROOT
python tools/methods.py rollback --target PROJECT_ROOT --version 0.1.0
python tools/methods.py recover --target PROJECT_ROOT
```

build按release-spec.json显式目录取文件，输出必须不存在；包自含规范、Skill、契约与工具，release.json绑定每个文件SHA-256。verify拒绝缺文件、未知文件、内容改动、缺失本地链接和作者电脑file URI。版本内容不可变，变更必须增版本；SHA验证完整性，不代替可信发布渠道或签名。

install完整方法包进入目标`.team-governance/versions/<version>`，在`.agents/skills/<name>/SKILL.md`生成薄发现入口，转读完整方法；adoption.json记录版本、历史、项目例外和生成入口校验值。未知同名入口或被修改的受管入口均拒绝覆盖。升级仅删除已登记且校验未变的退役入口，回退保留历史和例外。当前固定初期十项；以后删减Skill须同步版本包完整性规则和验收，不能仅删文件。

新发布及安装的临时包目录以唯一名称新建，沿用所在项目目录的权限继承，再校验并原子改名；不使用会在Windows留下私有目录ACL的0700临时目录。不修改任何已有目录ACL、不指定Codex账户、不突破上层权限。目标原本不可读时仍需明确处理，安装后须以实际运行账户验证读取。

安装失败保留install-journal.json。确认写入端已停止后使用recover，核对前/后SHA恢复上次采用，遇到独立修改停止处理。异常留下`.local/method-install.lock`时先核实写入端，再仅清理该已确认的锁；不能按时间自动抢占。

Codex在当前仓库根以内扫描`.agents/skills`，因此独立子仓应安装自己的入口，不能假设继承父Git根之外的Skill。依据：[官方本地Skill发现说明](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills)。这里安装的只是方法入口；各产品实际发现/调用需要另验。未验证的WorkBuddy/Claude可先显式引用完整Skill路径，不宣称自动发现已接通。

## 26号阅读副本

```text
python tools/sync_design.py sync --source-root RESEARCH_ROOT --target-root PARENT_ROOT
python tools/sync_design.py check --source-root RESEARCH_ROOT --target-root PARENT_ROOT
python tools/sync_design.py resume --source-root RESEARCH_ROOT --target-root PARENT_ROOT
```

维护源是研究项目26号；父仓`docs/design`保存生成阅读副本与SOURCE.json。26号及直接解释材料可离线读；这些材料的更深历史链接固定到来源提交，不复制整个研究仓。源中必要文件须先提交。父副本若有人工改动，停止并先合并回源；不双向自动合并。check比较源内容及目标生成SHA，源变更而未同步返回失败。

sync不是后台定时任务。更新26号的AI在同一交付流程中先保存研究源版本，再sync、check并保存父仓版本；父仓不在本机时记录源提交和待同步负责人/入口，不能宣称已同步。安装/发布方法前也检查核心目标副本。中断保留SYNC_PENDING.json，源与部分目标仍符合原操作时resume可接续；出现独立变化则停止。当前约定一个整合写端，不能同时启动两个同步写端。
