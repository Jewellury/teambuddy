# 项目进入、有限修复与收口检查

`tools/project_check.py` 使用 Python 3.10+ 标准库和 Git。明确传入实际仓根与仓内 profile，不依赖父级登记，也不修改项目 ID、旧目录、CURRENT 正文、决定、权限或业务状态。`TASE-006` 等大写 ID 与 `docs/` 入口合法。

## 配置与调用

profile 是入口及校验约定，不是另一份工作账。所有路径为相对实际仓根的 POSIX 路径；必须存在 `rules`、`readme`、`current`，其它入口可按旧项目实际情况添加。

```json
{
  "schema": "team-project-check-profile/v1",
  "project_id": "TASE-006",
  "entries": {
    "rules": "AGENTS.md",
    "readme": "README.md",
    "current": "docs/00_state/CURRENT.md",
    "decisions": "docs/00_state/DECISIONS.md"
  },
  "related_paths": [],
  "methods": {
    "adoption": ".team-governance/adoption.json",
    "expected_version": "0.2.1"
  },
  "current_history_marker": "以下各节保留此前轮次原文，属于历史回查",
  "writer_checks": {
    "locks": ["work.json.lock"],
    "journals": []
  }
}
```

`related_paths`、`methods`、`current_history_marker`、`writer_checks` 均可省略。历史分界应引用 CURRENT 中已有准确文字，不要求为了工具改写正文。未配置方法采用时输出 `unknown_not_configured`；配置后核验 adoption、预期版本、release 清单、包内文件集合与每项摘要、生成发现入口。摘要只建立相对采用记录的完整性，不代替可信发布渠道、签名或客户端真实发现验证。配置不能提供命令、脚本或 shell；未知顶层字段直接拒绝。

```text
python TOOL_ROOT/tools/project_check.py enter --repo REPO --profile project-check.json --paths README.md docs/00_state/CURRENT.md
python TOOL_ROOT/tools/project_check.py repair --repo REPO --profile project-check.json
python TOOL_ROOT/tools/project_check.py repair --repo REPO --profile project-check.json --apply --plan PLAN_ID
python TOOL_ROOT/tools/project_check.py save --repo REPO --profile project-check.json --paths README.md docs/00_state/CURRENT.md --delivery index
python TOOL_ROOT/tools/project_check.py gate --repo REPO --profile project-check.json
python TOOL_ROOT/tools/project_check.py save --repo REPO --profile project-check.json --paths README.md docs/00_state/CURRENT.md --delivery commit --commit FULL_SHA
python TOOL_ROOT/tools/project_check.py enter --repo REPO --profile project-check.json --renew
```

所有命令默认输出一份 JSON。`--format text` 输出简短上下文、出处、问题及覆盖边界。退出码 `0` 表示机械检查无阻断，`2` 表示阻断或检查未完成。`checked_with_unknowns` 仍保留语义、人员验收和共享结果的未知。工具保持 Git 工作区、暂存和分支原样。显式启用远端观察时，Git 监测可以取得已配置来源的固定对象。

正常的 `enter/save` 输出 `collaboration`，包含采用版本、已注册 Git 门禁、本机监测、批注接收及主干复看覆盖。用 `--available-method-package PATH` 核验可用发布包并比较版本，由原维护者选择升级时机。

- `--observe-remote` 显式观测已获准的本机 Git 监测源，复用[监测配置](coordination.md)。未配置、访问失败和实际观测分别报告，检查有时间预算。
- `--thoth-context ID` 只读取本机显式配置的[Thoth 工作上下文](thoth-updates.md)。进程私密连接失效时，依赖它的事项保留待核对；已获准的独立工作可继续。
- 检查选项仅用于 `enter/save`。 `gate` 保持原本地门禁，无联网检查。Codex 定义的安装状态与实际触发分别验证。WorkBuddy 可显式调用当前采用版本的 Skill。

可选 `backbone_review` 连接[项目主干复看](backbone-review.md)。旧配置沿原行为运行。启用后，enter 检查工作区，保存与提交门禁核对各自 Git 对象中实际存在的结构、工作账与复看记录。需复看或延期显示提示；交付记录损坏、结构无效或仅写在工作区的复看记录会导致相应的交付检查失败。

## 进入和持续基线

`enter` 检查明确入口、相关文件、第一层本地链接、方法采用和已配置锁/journal。当前内容标为“入口声明，未做语义核验”，字段带 `文件:行号`。历史分界之后的内容不进入上下文；多个带“当前／本轮／本次”的标题、重复身份字段与缺失分界给出机械提示，仍由原整合者判断真实状态。工具不会把历史内容自动重写为当前内容。

首次成功进入在已被 Git 忽略的 `.local/project-check/<profile路径摘要>/` 保存 `receipt.json` 与 `context.json`。不自动改 `.gitignore`。receipt 绑定实际仓根、profile 内容、进入时 HEAD、index 对象，以及已声明读取域的正文摘要。正文域限 profile、entries、related_paths、已验证方法包与发现入口，以及可选 `enter --paths` 预先声明的本轮文件。域外仅观察 Git 对象 ID 与 `lstat` 元数据，不读取 tracked/untracked 业务文件正文，内容一致性明确未知。缓存保存生成标记与自校验，属于可丢弃的派生接续材料，不是权威工作记录。无需为每次检查新建报告。

再次 `enter` 复用原 receipt，不能悄悄覆盖未收口基线。`--renew` 仅在一次 index/commit 收口成功且 HEAD、index 和内容仍与该次收口一致时建立新轮次。若已提交，需要先用实际 HEAD 做 `save --delivery commit`，再 renew；HEAD 或内容漂移不能靠重新进入洗掉。profile 在同轮变化会拒绝，须由原整合者核对原轮记录与配置变更后处置。

## 收口验证实际交付

`save` 必须给出本轮 `--paths`，默认检查实际 index；`--delivery commit --commit FULL_SHA` 检查实际当前 HEAD 的提交树，并要求它承接进入 HEAD。`--delivery worktree` 只做预检，不关闭 receipt，不满足提交 gate。

- 在进入时已声明正文域内，按内容摘要识别进入后的变化，包括同一路径始终显示 `M` 但内容已被另一写端改动的情况；正文域内的未认领变化或 index 越界变化阻断该次收口。正文域外元数据变化只给出待协调提示，内容没有被读取，不能声称正文改变或未变。
- 进入前已有、且本轮不交付的未暂存修改可以保持原状，不要求整仓干净。已经存在的暂存修改若会进入本次交付，则必须纳入明确范围。
- 本轮路径包含进入前已有修改时先报告 `preexisting_scope`。整合者实际核对后可用 `--include-existing PATH...` 明示承接这些路径；工具不能判断某一行究竟是谁写的，也不会自行添加该参数。
- 到 `save --paths` 才首次认领、进入时已经存在但未读正文的文件，报告 `missing_content_baseline`，并要求整合者核对后明确 `--include-existing`；通过后仍保留“没有进入时正文指纹”的 unknown。工具不倒推该文件起点为干净。本轮新建且进入时确实不存在的文件有缺席基线，可以直接按明确路径交付。
- 检查 index 或提交中确有配置、入口、方法包及直接链接依赖；工作区中的未入库文件不能补交付对象的缺件。声明入口必须与检查的工作区内容相符；本轮路径逐一核对实际交付内容。只有 Git 实际属性与 `core.autocrlf` 允许文本归一时容忍 UTF-8 CRLF/LF 差异；`-text` 严格按字节比较，`.git/info/attributes` 参与规则判断，不运行 clean/smudge filter 或编码转换。Git 不支持提交属性查询时保守退回字节比较。
- 实际交付相对进入 HEAD 的变更不得混入未声明路径。明确删除的本轮文件可交付，但所有剩余入口与链接仍须成立。

成功的 index/commit 收口才在 receipt 写入工具生成的 `closed` 证据，包括交付对象、路径、实际正文读取域及快照摘要。发现坏链、未入交付、上下文过期、未知变化或异常锁只定位并阻断相应动作，不替人修改业务记录或擅自接管另一写端。

## 有限修复与本地提交 gate

首期唯一自动修复是重建工具自有的 `context.json`。修改 CURRENT 等来源后，先 `repair` 预演，再用输出的 `plan_id` 显式 `--apply --plan`。计划绑定 profile、原声明正文域的内容、HEAD/index 与域外元数据快照、receipt 和目标缓存摘要；应用前和写后重查，目标使用同目录临时文件、原子替换及读回验证。同计划重复应用没有新变化时返回 `unchanged`。

没有生成归属的同名文件、人工改过的缓存、计划后变化的来源／index／profile／receipt 均拒绝覆盖。工具不修 CURRENT 语义、不重写决定和身份、不执行项目自定义脚本、不删除未知文件。中断留下 `repair-journal.json`，既有锁与 journal 均保留；由原写端核对前后证据再恢复，本版没有自动抢锁或通用 recover。计划与 receipt 摘要用于防误操作和漂移检测，不是抵抗拥有本机写权限攻击者的密码学签名。

`gate` 完全只读，要求最近成功的 `save --delivery index`，并重新检查 profile、来源、缓存归属、HEAD、index、已声明正文域的摘要与域外元数据；收口依赖的 Git 换行归一规则也须仍有效。没有收口证据、收口后漂移或存在已知写锁/journal 都拒绝提交。可由项目明确授权的本地 Git `pre-commit` 调用；本工具不安装 hook，不覆盖未知 hook。这个门禁是防误操作的本地便利触发器，能被绕过，不是认证机制，不代表桌面启动自动触发、独占写入证明、用户认可或远端共享成功。

## 明确覆盖与未知

结果把 `structure`、`semantics`、`writers`、`delivery`、`methods`、`shared_acceptance` 分开。链接仅检查本次配置入口、相关路径及本轮路径中的直接 Markdown inline/reference 与 HTML `href/src` 本地目标；HTML只检查实际标签的href/src属性，数据属性、脚本和注释里的Markdown样式文本不作为链接。不递归遍历所有链接，不验证片段锚点、外网、全部 Markdown 方言或业务 JSON 语义。源码、目录链接与 Git 对象中的符号链接不会被当作可读取正文。

文件路径拒绝越界、Git 元数据、符号链接和 Windows junction/reparse point；不跟随目录链接读取仓外正文。Git 在 Windows 上枚举未跟踪名称时可能列出 junction 后的名称，工具随后将该路径标为 `unread`，不打开正文，不能据此声称 Git 本身从未遍历链接。Git 可见文件及明确读取域的快照最多 100000 项，单份正文或 receipt 最大 8 MiB；未声明正文域、忽略区业务文件、submodule 内容及外部依赖均没有正文一致性保证。Git 读取自身配置与属性是 Git 元数据解析，不是任意业务正文扫描。工具缓存必须在忽略区且未被 Git 跟踪。缺少检查、超限或错误会报告 `unknown`／阻断，不当作已通过。

没有锁只是没有发现这些锁；即使多次内容重查一致，也不能证明无其他写端或阻止非协作进程在检查后写入。共享验收、远端可见性、真实成员体验、模型能力与业务测试始终另行提供证据。
