# 跨项目关系登记

父仓根 `PROJECT_RELATIONS.json` 是跨项目关系唯一登记。任何子项目的人与AI都可以按已有授权贡献：先读父仓最新登记、查原ID，有则修订、没有再新增；子仓只保留ID与链接。子仓内部事项与任务关系仍由子仓维护。原需求、成果、决定或承诺留在其来源仓，父登记引用固定版本，不能复制另一份任务状态。

## 怎样顺手维护

新需求、阻塞、范围变化或阶段复盘时，顺手检查有没有新增、解除或需要纠正的关系；不要求每次提交重画全图。已在会议等真实沟通中明确的安排按依据登记，AI推测标为proposed。发现错误的成员可按父仓写权限纠正原条目并保留依据；涉及他人交付承诺时回到有权者的真实安排，父仓写权限不会赋予他人决策权。

最少保留：关系ID、两个项目/可选事项、类型、recorded/proposed、简短说明和固定版本出处。关系ID稳定，修正保留Git历史；需要方的need与提供方的commitment分别登记且明确claimantProjectId。父仓记录的是声明及依据，不认证声明。

现有两条Thoth跨项目需求由其原结构文件移入父仓，沿用ID和原提交证据；Thoth子仓将移除当前可编辑跨项目副本，历史提交继续可查。共同方法贡献关系也只在此维护。分组/项目集只表示组织视图，不能推导成依赖。

## 机械检查与边界

```text
python tools/project_relations.py check --repo .
python tools/project_relations.py check --repo . --ref <完整提交SHA>
```

检查只读父仓的PROJECTS与PROJECT_RELATIONS，不联网、不读取子仓、不修改业务记录。检查schema、重复ID/同义端点关系、项目引用、声明方与出处、路径/版本格式。输出固定文件摘要；不证明来源内容属实、用户有子仓权限、关系语义正确或云站已刷新。提交前运行一次；它不是新增客户端自动钩子，也未打包进已发布0.3.0。

登记后按现有Git流程提交共享并核验远端。并发更新先保留他人条目，再修改同一关系；不靠整份覆盖或强推合并。提交前检查的是本机文件，提交后可用完整SHA再次检查实际交付版本。

Thoth由主机配置显式把本父仓的PROJECT_RELATIONS登记为唯一portfolioRelationsPath，并列入allowedPaths。配置成功后才会进入投影；提交推送不等于云站已采用。Thoth组合关系与子仓进展，不复制一份可编辑关系账。引用另一项目不授予其权限，未加载和不可访问保持未知。

## 文件契约

根对象schema为team-project-relations/v1，projectId须等于PROJECTS的parent_project_id，relations最多1000条。类型为depends_on、contributes_to、needs_decision或feedback_for。两个端点必须属于不同的已登记项目；父项目本身也是合法端点。

每条evidenceRefs保存1至8个固定引用：projectId、40或64位小写十六进制commit、安全仓内path及可选itemId。claim与claimantProjectId成对出现，声明方须为某一端点且有自身出处。recorded只说明关系已被记录；proposed保留待讨论判断。父仓登记和引用均不证明已验收、已承诺或已接手。
