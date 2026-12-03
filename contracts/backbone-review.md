# 项目目标与主干复看

项目原结构保存明确目标或当前焦点、主干和关系。原工作账保存任务与阶段事实。复看记录保存上一次判断的依据、理由、登记及责任声明。批准目标、业务验收和正式交接继续按原工作流程办理。

## 粒度与阶段线索（0.6.1）

共享判定增加三类可处置的复看提示：登记主干超过五条；活跃主干的全部已登记后代都有明确关闭状态；已明确关闭的主干仍有活跃后代。超过五条不是硬上限，阶段差异也不自动改变任务或主干状态。检查只覆盖原记录与 recorded contains 路径；未知状态不当成关闭，原生适配已标记为 active 的技术完成仍视作待验证。依赖或贡献关系不参与包含图的后代或环判断。

提示由规则、受影响事项及有关阶段事实形成稳定身份，无关提交不会制造新任务。维持、调整或暂缓时，原复看记录可用可选 `reviewedAdvisoryIds` 保存这次实际处置的提示；旧记录缺省为空，初始 baseline 不能确认任何提示。相关事实改变会生成新的提示；延期到期继续触发原有的复看条件。写入令牌同时绑定当前提示依据，拒绝用阶段事实变化前的判断覆盖新情况。

Thoth 继续消费已核验方法包正式导出的同一运行时；App 仅显示 Reader 返回的 findings 与来源，不重复判定。原开工／恢复／收尾入口继续调用检查；没有新增定时器、自动模型调用或后台处置。客户端实际触发、AI 收到并处理，以及生产采用须分别验证。

## 接入项目

新建项目使用 `projects.py init` 时，可用 `--goal` 提供已经明确的目标。生成的结构处于 `exploring`，等团队有了明确主干再按原结构登记。目标未明确时可以省略。不预填里程碑、负责人或验收事实。

父仓内外的 `projects.py init` 均生成结构和检查配置，并在父仓登记结构。新建传入锁定发布包与 `--baseline-backbone` 时，运行原工具记录初始采用基线，同次登记实际复看文件。缺包的本地候选只登记已生成的结构。已有项目若已登记结构，直接复用其路径。明确接入时可按下例补齐原结构和 `project-check.json` 配置，原工作路径沿 `entries.work` 读取。

```json
{
  "schema": "thoth-collaboration-structure/v1",
  "projectId": "example",
  "backbone": {"mode": "exploring", "itemIds": []},
  "relations": []
}
```

```json
{
  "backbone_review": {
    "structure": "ai-workplace/map-structure.json",
    "record": "ai-workplace/backbone-review.json"
  }
}
```

本地工具需要 Python 3.10+、Git 和从项目与当前目录之外的绝对 PATH 可找到的 Node 20+。复看记录遵循源文件的 512 KiB 上限。结构与复看记录分别使用仓内相对路径。旧项目沿原格式和权威继续运行，可保持未接入。父工具当前只适配 `team-work/v1`。Thoth 工程使用自己的正式仓库读取器取得既有记录，阶段无法从原格式确定时明确显示未知。根登记和既有结构 v1 无须加字段。

首次采用先核对原结构，显式建立基线。基线表达采用起点，不能用来宣称此前已经复看或完成验收。原结构中有失效关系或环路时，先修复源记录。

## 开工、阶段收尾和提交

已配置项目使用原来的 `project_check enter` 与 `save`，输出包含主干复看状态。暂存或提交收口只认实际 Git 对象中的复看记录和原来源。复看记录在工作区更新后，沿原检查流程更新派生缓存，再暂存本轮路径。Git gate 检查到合法的待复看或延期仍可保存工作，提示随后在实际需要时处理。源损坏、项目归属不符、无效关系和交付版本缺口须修正。复看结果随原仓的版本保留，线上读回另验。

```text
python TOOL_ROOT/tools/backbone_review.py check --repo REPO --profile PROFILE
python TOOL_ROOT/tools/backbone_review.py check --repo REPO --profile PROFILE --index
python TOOL_ROOT/tools/backbone_review.py check --repo REPO --profile PROFILE --commit FULL_SHA
python TOOL_ROOT/tools/backbone_review.py baseline --repo REPO --profile PROFILE --expected FINGERPRINT --reason REASON --evidence LOCATOR --recorded-by ACTOR --responsible-human MEMBER
python TOOL_ROOT/tools/backbone_review.py request --repo REPO --profile PROFILE --expected FINGERPRINT --id STABLE_ID --kind stage --evidence LOCATOR
python TOOL_ROOT/tools/backbone_review.py record --repo REPO --profile PROFILE --expected FINGERPRINT --resolution unchanged --reason REASON --evidence LOCATOR --recorded-by ACTOR --responsible-human MEMBER
```

`check` 只读。请使用当前返回的指纹：它同时绑定本次输入与当前复看结论，避免迟到的确认覆盖另一人刚记录的延期。内部 `basis.fingerprint` 仅比较原记录语义，不因复看登记反复触发。在授权内调整原结构后再检查，`updated` 会核验主干或结构关系与复看前有实际差异。若经复看现有结构可以继续使用，记录 `unchanged` 及理由。暂不能处理时，`deferred` 要有 `--follow-up`，可用 `--revisit-after` 声明真实的 UTC 复查时间。责任人尚未确定时明确传入 `--responsibility-unassigned`，实际登记者照实填写。可以多次使用 `--evidence` 指向已有决定、原任务或现场记录。登记工具只更新配置指定的复看记录。

程序对齐目标、主干及登记关系、活跃事项范围和明确阶段信号。新增活跃事项已沿本项目的正式包含关系落到主干时，不另产生未归属提示。目标与图结构之外，`team-work/v1` 当前可识别要求修订、业务接受、失败复核、暂停、确认停止、交接邀约、接受和退回。开始处理、常规状态进展、提交成果、通过技术检查或普通代码变更本身不触发。部分记录只有实际工作信号，AI 可在目标调整、阶段交付、受阻或交接时按有效依据用 `request` 显式发起，使用稳定的请求 ID。重复检查和重复提交同一请求不会创建工作事项。历史请求 ID 留在复看文件，便于识别重试。

程序仍会显示未处理的变化和延期。新输入产生新的指纹，延期到期在下次检查时显现。AI 复看解释后写入对应原结构、任务、决定和本次复看结论。需要人的实质取舍时由有权者确认，其余维护沿当前工作完成。程序不从提交时间、标题词语或页面请求推断业务状态。远端未取得、旧格式没有适配、新事实没有进入原记录，以及客户端未运行时，均按实际覆盖说明。

## 原生读取方

`tools/backbone-review/review.mjs` 是共享语义源，`review.d.mts` 声明输入、结果及复看命令。原生读取方固定运行时版本、摘要和许可证，从已获准的固定 Git 对象读取。平台按自己的权限核验、读写边界和并发控制执行，运行时只对传入的已知输入运算。原生适配器可提供明确的 `active` 判断，沿该项目已有状态语义区分待验证与已完成；保留原 `status`，不能把技术完成改写成业务接受。

通过已核验发布包生成工程副本，并按项目实际采用版本保存：

```text
python TOOL_ROOT/tools/backbone_review_export.py --package VERIFIED_PACKAGE --output NEW_RUNTIME_DIR
```

导出读取工具、类型声明和许可证，结果附来源包及各文件摘要。升级时核对摘要和工程读取行为。
