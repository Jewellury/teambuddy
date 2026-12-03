# Thoth 跨机器部署与现场核对

接手者先确定要改变什么。四个项目的 Git 记录、浏览器加载的 Web、服务器运行的 daemon 各有自己的版本。接手一项工作后，先从共享仓取得发布目标，再读目标主机的实际状态。现场例子是 NTH-TD-083 更新正式站记录，随后在登录页核对 NTH-TD-080 的负责人和下一步。[工程接续入口](https://gitee.com/jewel-lu/thoth-dev/blob/main/source/thoth/.agent-os/project-index.md) · [原事项账](https://gitee.com/jewel-lu/thoth-dev/blob/main/source/thoth/.agent-os/todo.md)

| 需求 | 执行位置与结果 |
| --- | --- |
| 原台账已变，网站还显示旧安排 | 新工作机准备 Git 记录包，现有正式机更新对应仓的本地 main，再按下文核对登录页。 |
| 发布首屏、搜索等新界面 | 走下方[单一发布入口](#用同一条发布命令交接给下一台工作机)，按现场版本生成差异包，再核对成员页面。 |
| 新建站点，或升级服务端 | 在获准的 Linux 主机构建、配置持久卷、服务、HTTPS 和登录，核对运行版本与业务读链。 |
| 原主机退出或丢失 | 在隔离的替代主机从经验证的机外备份恢复，再核对记录、身份和撤权。 |

## 用同一条发布命令交接给下一台工作机

这一节用于已运行的正式站。接到前端部署后，从[工程索引](https://gitee.com/jewel-lu/thoth-dev/blob/main/source/thoth/.agent-os/project-index.md)进入本批原事项和交付回执，核对获准发布的 Web 完整提交、改动是否依赖新服务端能力或 Git 来源，以及页面要验收的行为。本批实际版本和结果回写 TD-083 及对应前端事项。

常规发布先用已验证的 SSH 入口。已有本批计划和制品时，直接用发布工具核对现场，发送缺失制品并切换。需要现场终端而工作机暂时没有 SSH 时，再用 OrcaTerm。成员验收仍在 Thoth 用自己的 Gitee 身份完成。

**先备好包，再进入发布窗口。** 工程新增的[发布工具入口](https://gitee.com/jewel-lu/thoth-dev/blob/main/source/thoth/deploy/team-pilot/release/README.md)将固定源码、Linux 编译产物、已验 Web 和来源证据组织成候选包；部署时沿原发布器核对现场、发送缺失包和切换。不要每轮复制历史脚本再修改其中的提交号。单改 Web、单改 Git 记录各走原有专门入口，不重复运行无关构建。

在工程 `source/thoth` 目录使用 `npm run release:team -- ...`。`prepare-pair` 提供原配对发布的只读清单、Linux 预检和候选制包；`ship` 可指定 `--ssh-bin`、`--ssh-config`、`--receipt`，将本轮固定计划和尝试记录保存在同一私有批次目录。若执行后回执丢失，再用同一回执接续，工具先只查状态；根据实际 `pending` 再明确执行原计划的检查、恢复或继续，不能盲目重发。

回执区分本机制包、状态查询、传输与远端执行总耗时，以及成功步骤的阶段耗时；不将 SSH 时间说成纯上传时间，也不由此推算备份或停机耗时。程序已发布、Git 记录已刷新、成员已实际读到分别验收。新鲜恢复点、服务账号读权限、必要的数据兼容检查和原锁仍保留；候选包检查通过不替代这些条件。工具的本机与 Linux 验证范围以工程原 TD-083 回执为准，工具存在不代表本批已生产采用或达到某个耗时目标。

交付证据前，用 `release:team verify-evidence` 检查暂存区，再检查实际提交。它核对回执引用的 Git 文件摘要，能发现被忽略的日志或遗漏的附件；不要把私有备份、密钥或原始业务数据作为共享证据。具体参数只在上述工程手册维护。

### 1. 工作机准备

已有工程仓可直接用，先核对 Git 状态、`origin` 和远端目标分支。可用 `git fetch origin main` 取得已共享的版本，再用 `git log -1 origin/main` 和 `git show <候选SHA>` 核对交付。保留当前工作区，发布工具会另建干净检出构建。首次换机按[新工作机](#新工作机从哪里开始)从官方仓克隆。选取带 `build-web` 的已共享工具版本，分别记录工具提交 `TOOL_SHA` 和回执授权的 Web 源码提交 `WEB_SHA`。两个值可以相同，也可以不同。

以下示例使用 Bash；Windows 工作机取得带 `--receipt` 的新发布工具后，也能用原生 Python 制包、查询和通过 SSH 发布，PowerShell 按自身语法设置参数即可。旧工具版本仍按下方 Linux 私有暂存区路径使用，不删除或替换锁实现。Linux 编译产物预检及主机切换仍在 Linux 完成，主机保留原 root 检查和文件锁。准备 Python 3.10+ 和项目锁定的 Node 24.14.0、npm 11.9.0，以及 Git 和锁文件依赖的网络访问。先实际运行版本命令。机器已保存锁定工具链时，将其 `bin` 放到 `PATH` 前面；必要时用 `THOTH_RELEASE_PYTHON` 指定 Python 可执行文件。使用绝对路径设置 `REPO` 为含候选提交的工程仓，`TOOLS` 为已选工具提交的干净检出。`BATCH` 按本批单独保存，接手时使用同一个目录和制品。

```bash
set -euo pipefail
umask 077
: "${REPO:?工程仓绝对路径}" "${TOOLS:?工具版本检出的绝对路径}" "${WEB_SHA:?已获准的 Web 完整提交}"
RELEASE="$TOOLS/source/thoth/deploy/team-pilot/release/release.py"
TOOL_SHA=$(git -C "$TOOLS" rev-parse HEAD)
BATCH=$(mktemp -d)
printf '工具 %s，批次目录 %s\n' "$TOOL_SHA" "$BATCH"
python3 --version
node --version
npm --version
git -C "$REPO" rev-parse --verify "$WEB_SHA^{commit}"
cd "$BATCH"
```

### 2. 从正式机取基线

任选一种已授权的[连接方式](#从另一台机器进入新加坡正式机)。记录切换前 daemon 提交、原始 Web 入口摘要、`pending` 和服务 PID。之前的回执可用来对照。以本次主机读回为切换依据。

- **SSH**。把工作机上已核验的本机别名设为 `THOTH_SSH_ALIAS`。工作机执行 `python3 "$RELEASE" status --ssh "$THOTH_SSH_ALIAS" --json --web-inventory > status.json`。只核对已有计划时可直接运行 `ship … --action check`，它会返回实际版本、挂起状态、剩余步骤和待传制品。
- **OrcaTerm**。在同一正式实例中开终端。需要登录时，由云账号持有人在浏览器操作并交还终端。部署 AI 要能控制同一个浏览器并访问工作机的制品目录。正式机终端为本批创建一个目录。

```bash
umask 077
HOST_BATCH=$(mktemp -d)
printf '正式机批次目录 %s\n' "$HOST_BATCH"
cd "$HOST_BATCH"
```

若主机已有经核验且支持 `--web-inventory` 的自包含 `status.pyz`，在此目录用其绝对路径执行 `sudo python3 -I <status.pyz绝对路径> status --json --web-inventory > status.json`。不要直接用 `-I release.py`：隔离模式会移除相邻模块的导入路径。首次使用时，在 Linux／macOS 的本批工具目录运行 `python3 "$RELEASE" prepare-status --output status.pyz > status-tool.json`；Windows 操作者可先传经摘要核验的固定版本 `release.py` 和 `web_only.py` 到正式机私有暂存区，以普通运维账号制成这个包。若包在工作机生成，通过 SCP 或文件管理把 `status.pyz` 上传到主机新目录；若已在主机暂存区生成，直接核对该包。正式机把 `EXPECTED_SHA` 设成工作机 `status-tool.json` 中的 `sha256`，运行以下两条。重连后先按已保存路径重新进入 `HOST_BATCH`。

```bash
printf '%s  status.pyz\n' "${EXPECTED_SHA:?工作机回执的 SHA-256}" | sha256sum -c - &&
  sudo python3 -I ./status.pyz status --json --web-inventory > status.json
```

通过文件管理下载完整的 `status.json` 到工作机 `$BATCH/status.json`。`prepare-status` 输出中的默认动作只读基本状态，因此这里显式带 `--web-inventory`。

`state.commit` 是 daemon 的完整提交。`state.web` 是磁盘原始首页的 SHA-256。`webAssets["index.html"]` 应与它一致。若有 `pending`，查明原批次并按下面的恢复步骤处理，再决定是否继续本批。先确认本批为 Web 独立改动且兼容线上 daemon；依赖新服务端的批次用下面的配套计划。

### 3. 工作机构建，正式机切换

**已有本批发布制品时。** 从交付回执取同一批计划、制品和独立摘要。核对 Web 源提交以及现场旧、新版本。SSH 操作者将 `PLAN`、`ARTIFACTS` 分别设为计划文件、制品目录，再运行：

```bash
python3 "$RELEASE" ship "$PLAN" --artifacts "$ARTIFACTS" \
  --ssh "$THOTH_SSH_ALIAS" --action check
```

`pending` 为空且 `wouldApply` 与本批预期一致时，仅剩 Web 切换时可直接移除 `--action check` 执行发布。若 `wouldApply` 中仍有 daemon 切换步骤，先做[运行文件权限预检](#daemon-运行文件权限预检)再应用。若 `alreadyComplete: true`，直接做第四步验收。已有 OrcaTerm 自包含包时，上传到本批私有目录，校验独立 SHA-256，执行 `sudo -n python3 -I ./release.pyz check`，满足同样的预检条件后再按工作机回执的 `hostCommand` 应用。两条路径都可复用原制品。

```bash
cd "$BATCH"
python3 "$RELEASE" build-web --repo "$REPO" --ref "$WEB_SHA" \
  --base-status status.json --output candidate > build.json 2> build.log
cat build.json
```

工具用锁文件安装，在独立检出以两个 Metro worker 导出，按线上清单打差异包。`unchanged: true` 说明此次导出与现场清单相同，按第四步的「相同版本」路径读回。有变化时，核对 `candidate/plan.json` 的 `base` 等于读回基线、`target.commit` 与基线相同、制品摘要和 `target.web` 匹配本次构建。保留构建日志。

不同机器导出的字节可能有差异。若与交付回执的摘要不同，记录实际工具链、构建 SHA 和新摘要，并在发出前复验实际待发页面。常规 `build-web` 保留差异包。在隔离机上以同一旧版 Web 和此包组装新页面，用 `target.web` 核对新入口后测试。也可在干净检出保留 `packages/app/dist`，使用[工程构建步骤](https://gitee.com/jewel-lu/thoth-dev/blob/main/source/thoth/deploy/team-pilot/README.md#build-on-the-target-architecture)，确认浏览器测试使用的导出首页 SHA-256 与计划 `target.web` 一致。需要运行产品的本地浏览器验收时，按项目入口先准备 daemon 依赖，再运行 `npm run test:team-identity-browser:prepared`，可复用原 Web 导出。

- **SSH**。在工作机执行 `python3 "$RELEASE" ship candidate/plan.json --artifacts candidate --ssh "$THOTH_SSH_ALIAS" | tee apply.jsonl`。命令会重查现场，只传缺失制品，在主机上核验、暂存并切换。
- **OrcaTerm**。在工作机执行 `python3 "$RELEASE" prepare candidate/plan.json --artifacts candidate --have status.json --output release.pyz > prepare.json`。上传 `release.pyz` 到 `HOST_BATCH`，在该目录执行 `prepare.json` 给出的 `hostCommand`。它先校验工作机独立提供的整包摘要，再应用计划。保留此输出。重连后已有同一已校验包时，复用该包。

纯 Web 路径保留已打开页面引用的旧散列资源，发布过程核查后台健康，切换静态目录。此批只涉及 Web 时，初装、服务重启、数据迁移、来源更新及模型配置均无所需步骤。

#### 复用已验导出：Windows SSH 实测路径

已有浏览器验收通过的静态导出时，不必仅为换部署机器重新构建。先固定 Web 源码完整提交、对应验收回执和导出目录；校对主入口资源与验收回执，再为**整个导出目录**生成文件路径及 SHA-256 清单（可另附大小）。新增清单只证明本次冻结、传输与制包一致，不能倒称历史测试已校验所有文件。只传普通文件，拒绝符号链接、重复和越界路径。

把导出目录、独立清单，以及固定工具提交的 `release.py`／`web_only.py` 通过 SCP 传到正式机新建的私有目录。逐项核对接收文件摘要，再按第二步取得现场 `status.json`。这里的 Linux 制包是读取已验导出，不在正式运行目录安装依赖或重建产品。以普通运维账号在暂存区运行原 `web_only.package(dist, WEB_SHA, status, output)`，与 `build-web` 共用制包逻辑；没有改变锁、权限或健康检查。示例在 Linux 中执行，变量是本批已核验的绝对路径和完整提交：

```bash
export THOTH_RELEASE_BATCH="$HOST_BATCH" THOTH_WEB_SOURCE="$WEB_SHA"
python3 -I - <<'PY'
import json, os, sys
from pathlib import Path
batch = Path(os.environ["THOTH_RELEASE_BATCH"]).resolve()
sys.path.insert(0, str(batch / "tools"))
import web_only
result = web_only.package(
    batch / "dist", os.environ["THOTH_WEB_SOURCE"],
    json.loads((batch / "status.json").read_text()), batch / "candidate")
print(json.dumps(result))
PY
```

仅在结果 `unchanged: false` 且计划符合本批目标后，使用同一工具生成自包含包：
`python3 "$HOST_BATCH/tools/release.py" prepare "$HOST_BATCH/candidate/plan.json" --artifacts "$HOST_BATCH/candidate" --have "$HOST_BATCH/status.json" --output "$HOST_BATCH/release.pyz"`。
独立核对包摘要，再执行原 `sudo -n python3 -I "$HOST_BATCH/release.pyz" check`、`apply`、`check`。若结果为 `unchanged: true`，按下一节相同版本路径核对，不执行不存在的计划。保留本批状态、清单、计划、制品与回执，权限限制在获准运维范围。

[工程 EV-132](https://gitee.com/jewel-lu/thoth-dev/blob/fcfa47d2e6bea4fb8523d4f305a7b7d1c68ba2c0/source/thoth/.agent-os/acceptance-report.md#nth-ev-132---dedicated-workstation-ssh-web-release)记录了这条路径的首次 SSH 发布：保持既有 daemon 和 PID，公网四个入口资源与制品完全一致。它不代表任意未来导出已通过验收。

### 4. 读回结果并交接

**相同版本。** 若构建返回 `unchanged: true`，保留 `build.json`。沿第二步重读现场，核对 `pending` 为空，daemon、PID、原始首页摘要及资产清单仍相符。核对公网入口及成员页后写回结果。本分支不生成计划或归档。

1. **主机**。应用回执的 `state` 应等于计划 `target`，`pending` 为 `null`。SSH 可用原 `ship` 命令加 `--action check`。OrcaTerm 执行 `sudo python3 -I ./release.pyz check`。检查应见 `alreadyComplete: true`、`wouldApply: []` 和 `wouldSend: []`。再按[主机核对命令](#从另一台机器进入新加坡正式机)对照服务状态、PID 和 daemon 版本。纯 Web 批次应保持原 PID。涉及 daemon 切换时核对计划的新版本和回环健康，按步骤记录重启后的 PID。发生过中断时先查现场，按下一节处理。
2. **公网**。读取[正式站](https://43.160.207.186/)首页和现有作战图网址，核对 HTTP 200、入口 JS/CSS 路径及下载内容的 SHA-256 与本批 Web 归档 `manifest.json` 中的 `resources`、`files` 相符。用现场状态核对原始 HTML 摘要。公网响应 HTML 可能由 daemon 注入连接信息。`/api/health` 的 200 检查在主机回环执行。
3. **先写原事项**。将已经发生的发布结果写回原项目，区分程序已发布、记录已共享和成员尚待验证。留下本批产品与工具提交、发布前后 Web 入口摘要、后台版本、主机回执、公开资源校验及确已完成的页面动作，正常提交并推送读回。把承载本次业务记录的完整提交设为 `SOURCE_TARGET`；它可以晚于 Web 构建提交。`status.json`、`candidate/plan.json`、对应归档、日志、`release.pyz`（如有）及独立摘要保存在允许跨机取回的私有位置，记录取件入口与保管角色。
4. **再更新记录源**。沿下文 TD-083 来源更新流程，以现场旧 ref 与 `SOURCE_TARGET` 准备、核验、应用原 Git 包；保持原绑定和获准文件范围。然后运行下方只读收尾检查。程序发布成功、来源包传输完成或页面刷新，都不能代替这一步。
5. **成员页回读**。获准成员刷新页面，核对本批指定事项的原文、下一步和来源版本，再做本批回执里的代表动作。例如密度改版检查四项目、独立展开、历史检索和窄屏切换后保留同一原文选点。程序收尾检查与真实成员观察分别记录；缺成员登录就保留该项待验。

<a id="source-closeout"></a>

#### 用程序核对本批记录源

从本批已验证工程版本取得配对的 `source_update.py` 与 `check_snapshot.mjs`，在正式机使用服务实际运行的已构建产品、原绑定文件和对应项目。[首个已共享检查版本](https://gitee.com/jewel-lu/thoth-dev/tree/be19403114dfeb1ec210a354235f3be30bd4fe57/source/thoth/deploy/team-pilot/git-sources)包含中文路径修正及真实 Reader 测试；本机测试不代替 Linux 现场的执行结果。以下参数中的绝对路径及事项号按本批填写；需要多条记录就重复 `--require-item`。`SOURCE_TARGET` 是上一步已共享且明确选择的完整提交，不拿产品版本代替。

```bash
python3 "$SOURCE_TOOLS/source_update.py" check \
  --bindings "$BINDINGS" --project "$PROJECT_ID" \
  --expected-source "$SOURCE_TARGET" \
  --require-item NTH-TD-080 --require-item NTH-TD-087 \
  --product "$LIVE_PRODUCT" --node "$LIVE_NODE" > source-closeout.json
```

只有退出码为 0 且 `state` 为 `matched` 才表示本机绑定的来源、获准文件覆盖和指定事项符合本批目标。版本或内容不符、缺事项、读取失败或期间来源变化都不能当成功；保留现有可用来源并沿原发布步骤核对。检查逐文件区分相同、不同和未知，不把“提交不同”一律说成“所有内容过期”。它是操作员触发的确定性检查，不负责拉取、更新、定时运行或证明成员已经读到。

收尾不无限追随审计回执自身的提交：本批核对选定的业务记录版本。后续若责任、状态或下一步再次变化，以新的明确目标完成下一次来源更新；仅追加验收证据不能倒推先前成员读到了那个后来版本。

### 未完成、重试和回退

| 现场 | 下一步 |
| --- | --- |
| 缺 SSH，且 OrcaTerm 登录未完成 | 先在干净检出构建并保留导出，核对源提交和首页摘要。请云账号持有人在当前 AI 可操作的浏览器完成登录，拿到主机状态后继续制包，或确认已准备的计划 `base` 完全相符。按原事项标明等谁、等什么。 |
| 状态工具或包的 SHA-256 不符 | 核对批次和文件，重传同一制品；用原工作机回执核对。 |
| 状态为原 `base`，`pending` 为空 | 原计划、制品和预检依据仍有效时可重用。 |
| 状态为 `target`，`pending` 为空 | 运行 `check` 和公网、成员页读回，沿用本批计划。 |
| 有属于本批的 `pending` | SSH 用原 `ship` 命令加 `--action recover`。OrcaTerm 用 `sudo python3 -I ./release.pyz recover`。重查后再决定是否重试。 |
| daemon 切换后健康检查失败，日志显示运行文件 `EACCES` | 查 `sudo -n journalctl -u thoth-team.service -n 80 --no-pager`，确认报错路径、现场版本、回环健康和 `pending`。如果发布器已自动还原，核对旧版本健康；仍有本批 `pending` 时，沿原计划执行 `recover`。修正制品的安装权限并重跑权限预检后，再以现场读回的旧版为基线发修正版。 |
| 另一个批次持有 `pending`，或现场出现计划外的版本 | 找该批次保管人取得原回执。先核对现场新版本与本批兼容性，再用更新后的状态决定是否重制。 |
| 本批已切换但需恢复旧 Web | SSH 用原 `ship` 命令加 `--action rollback`。OrcaTerm 用 `sudo python3 -I ./release.pyz rollback`。核对旧入口和资源恢复、原 daemon 健康、`pending` 为空。 |

**服务升级或配套发布。** 使用[发布工具手册](https://gitee.com/jewel-lu/thoth-dev/tree/main/source/thoth/deploy/team-pilot/release)和本批独立批准的配套计划。从指定提交取得同一批 `plan.json`、`artifacts/` 和恢复依据。跳过第三步的 `build-web`，把其中 `candidate/plan.json` 和 `--artifacts candidate` 分别替换为本批计划和制品目录。若本批计划尚未交付，先沿原事项补齐。计划逐步固定旧、新 daemon 与 Web 摘要。恢复沿用同一计划，有 `--through` 时使用相同范围。每次回退一个已完成步骤。参见[历史配套发布 EV-122](https://gitee.com/jewel-lu/thoth-dev/blob/main/source/thoth/.agent-os/acceptance-report.md#nth-ev-122--singapore-layered-reads-release-command-and-fofrelay)和下文的首次部署及服务端升级。实际启用模型或迁移数据按对应批次的授权和恢复条件执行。

#### daemon 运行文件权限预检

EV-129 中，Mac 构建产物的 `0600` 被原样用于替换正式机运行文件。文件摘要匹配，服务账号仍无法打开 `packages/protocol/dist/team-identity.js`。发布器在 Web 切换前还原了旧 daemon。修正版沿用正式机上被替换文件的属主、属组和权限位，并在隔离 Linux 用非 root 身份打开了全部 50 个变更文件。现场回执在工程本地提交 `c270565` 的 EV-129。原回执和私有制品由 TD-083 发布协调人提供。

在正式机停服务前，检查**本批制品实际安装后的文件**。配套计划的 `check` 只确认基线、健康和剩余发布步骤，权限证据来自以下检查。纯 Web 批次沿第三、四步核对静态制品，纯 Git 来源更新沿来源核对步骤。两者均可跳过本节。

1. 在正式机执行 `systemctl show thoth-team.service -p User -p Group -p SupplementaryGroups -p WorkingDirectory`，确认服务身份和安装位置。在隔离 Linux 用同一批制品和计划，从匹配的旧版运行目录演练安装，复现服务账号、组及目录访问权限。只验证权限也可以使用隔离暂存树，前提是按发布器的同一套安装规则生成最终路径、属主、属组和权限。既有文件沿用目标机元数据；新增文件按发布计划明确安装权限，核对服务账号可以穿过父目录并读取文件，需要执行的文件还应可执行。
2. 从本批程序制品清单取全部新增和替换的运行文件，去掉已删除项。将隔离环境中**安装后的绝对路径**逐行写入 `RUNTIME_FILES` 指向的文本文件。用与正式单元一致的非 root 身份实际打开它们。下列命令在隔离 Linux 的 Bash 执行，适用于单元沿用账号默认组的情形。若单元另设组或文件系统限制，在隔离环境按同样的单元配置执行检查。

```bash
set -euo pipefail
: "${SERVICE_USER:?正式单元的服务账号}" "${RUNTIME_FILES:?安装后绝对路径清单}"
test "$(id -u "$SERVICE_USER")" -ne 0
mapfile -t thoth_runtime_files < "$RUNTIME_FILES"
test "${#thoth_runtime_files[@]}" -gt 0
sudo -n -u "$SERVICE_USER" -- bash -euc '
  for path do
    if [[ "$path" != /* || ! -f "$path" ]] || ! head -c 1 -- "$path" >/dev/null; then
      printf "服务账号无法打开 %s\n" "$path" >&2
      exit 1
    fi
  done
' _ "${thoth_runtime_files[@]}"
```

对直接执行的文件，将 `EXECUTABLE` 设为隔离环境中的安装路径，再用 `sudo -n -u "$SERVICE_USER" -- test -x "$EXECUTABLE"` 检查执行权限。

3. 随发布回执保存制品摘要、服务身份、已检查文件数和结果。任一文件打不开，先在制品安装规则中修正并重制、复检。检查全部通过后，再跑正式机 `check` 并应用同一包。

**涉及登记来源的配套发布。** 以人类视角主干复看（CD-143）为例，先保留原绑定，部署并检查配套的 daemon 和 Web。再用新版读取器预检本批来源包，以拟启用的绑定核对项目、目标 Git 提交、路径覆盖和复核状态。预检通过后按本批来源工具的预期旧值保护更新 Git 来源和绑定，在成员页打开复核依据核对原文及版本。CD-143 验证了 Thoth 读取五份登记文件、复核状态为 `current`，回退顺序是恢复原来源绑定 → 回退 Web → 回退 daemon。Git 来源提交可按本批恢复说明保留。制品和原绑定恢复回执一起保存。[主干复看接入说明](https://gitee.com/jewel-lu/thoth-dev/blob/29d96d07ea50dfc713fd5634252d60f990525e1b/source/thoth/docs/backbone-review.md#activate-a-source-on-the-site)

**验证依据。** 同一路径从空依赖缓存重建过 `8773ce8`，断网 Linux 以真实发布工具执行过发布、重跑和回退。新加坡正式站 [EV-123](https://gitee.com/jewel-lu/thoth-dev/blob/ade7114573d9e588bd730a7a7cd19cfea9d6aed5/source/thoth/.agent-os/acceptance-report.md#nth-ev-123--first-two-project-goals-and-independent-expansion) 验证了静态发布、正式 HTTPS 资源与一位成员的页面。本轮的 `d41e127` 正式发布另验证了在已登录的 OrcaTerm 中复用完整发布包，从私有目录上传、校验并执行，上线后原 daemon PID 保持一致。每批按自己的授权和现场证据判定。

## 从另一台机器进入新加坡正式机

正式站由益明协调运维（NTH-TD-083）。优先检查本机 SSH 配置。项目成员查看 Thoth 时使用自己的 Gitee 账号。

**已有 SSH 别名的工作机。** 益明的部署 Mac 已实测别名 `thoth-singapore`。其他工作机使用本机已获准的别名，先核对目标和主机指纹。检查非交互登录和现有发布权限：

```bash
ssh -G "$THOTH_SSH_ALIAS" | awk '$1 == "hostname" || $1 == "user" || $1 == "port"'
ssh -T -o BatchMode=yes -o StrictHostKeyChecking=yes "$THOTH_SSH_ALIAS" \
  'id -un; test "$(id -u)" = 0 || sudo -n true'
```

**本 Windows 工作机已验证的专用入口。** 此入口由用户明确授权建立；别名没有写入全局 SSH 配置。使用 Git for Windows 自带客户端和显式配置文件：

```powershell
& 'C:/Program Files/Git/usr/bin/ssh.exe' -F 'C:/Users/metareco/.ssh/thoth_config' thoth-singapore 'id -un && sudo -n true'
```

本机 `thoth_config` 固定 `ubuntu@43.160.207.186:22`、专用 IdentityFile、独立 known_hosts、严格指纹校验、批处理和禁用转发。私钥留在本机 `.ssh`，受当前操作者和 SYSTEM 的文件权限保护；不复制进项目、制品或聊天。公钥在原账号 `authorized_keys` 以 `restrict` 登记，保留益明 Mac 原公钥；不支持交互 PTY，因此以非交互 SSH/SCP 部署。主机 ed25519 指纹已通过云终端与本机独立核对：`SHA256:/WAcl48LdBgEmGEK1RAleZsCHqA07wd+/et69Rvb3qM`。将来指纹变化仍须核实，不自动接受。

以上绝对路径只定位这台已授权工作机。其他同事配置各自密钥与可信主机条目；项目写权限不自动授予 SSH 运维。原 Mac 入口继续有效。Windows 不把此别名直接传给无法接收 `-F` 的工具包装器；先用显式 SSH/SCP 传包，再在 Linux 执行已校验的自包含发布器。

**首次配置 SSH。** 运维提供部署账号、端口和可信的主机指纹。可通过已验证的云终端独立读取主机指纹，再和工作机看到的指纹核对。本机生成专用密钥，由运维只登记本机公钥，使用该账号已有的发布权限。此次 Mac 使用加密的私钥和本机钥匙串，已验证无预载 SSH agent 也能连接。换机按同样方法配置自己的密钥。若主机指纹不符，先让运维核对实例。

**备用入口 OrcaTerm**

1. 在**实际操作部署的机器**打开实例详情，用有权访问该实例的腾讯云账号登录。核对地域 **新加坡**、实例名 **Ubuntu-FMGI**、实例 ID `lhins-rnwn9jv1`、公网 IPv4 `43.160.207.186`。也可从轻量应用服务器列表选「新加坡」，按实例 ID 定位。若账号看不到该实例，请益明核对账号和地域。[打开 Thoth 实例详情](https://console.cloud.tencent.com/lighthouse/instance/detail?searchParams=rid%3D9&rid=9&id=lhins-rnwn9jv1) · [打开腾讯云轻量应用服务器列表](https://console.cloud.tencent.com/lighthouse/instance/)
2. 在实例详情右上角点 **登录**，或在 **服务器登录** 中选 **免密登录**，打开 OrcaTerm。若出现连接对话框，核对实例 ID 和公网地址，使用已开放的「免密连接（TAT）」与该实例原有运维用户（当前 Ubuntu 实例为 `ubuntu`）。看到 Linux 提示符后再运行主机命令。遇到身份验证时，由云账号持有人在腾讯云页面完成，再返回终端。若接手的 AI 看不到浏览器，操作者可把该标签页交给**同一台机器**上的 AI，或亲自在终端执行后续命令。交接时回报实例 ID 和「已进入终端」即可。密码、密钥、验证码及带会话的链接留在各自的登录或保管渠道。[腾讯云网页登录说明](https://cloud.tencent.com/document/product/1207/44642)

**进入远程 Linux 终端后先核对现场。** 下列命令只读。保存服务状态、当前 daemon 的完整提交和健康响应。正常运行的试点应见 `ActiveState=active`、非零 `MainPID` 和 HTTP 200。若结果异常，先把实值交给运维负责人排查。Web 有独立版本，发布前的入口摘要用于后文的回退核对。

```bash
id -un
systemctl show thoth-team.service -p ActiveState -p MainPID
cat /opt/thoth/release.commit
sha256sum /opt/thoth/source/thoth/packages/app/dist/index.html
curl --max-time 5 -fsS -o /dev/null -w 'Thoth health HTTP %{http_code}\n' http://127.0.0.1:6688/api/health
```

需要传包时，从 **OrcaTerm 终端顶部 → 文件管理器** 进入本次私有暂存目录，选 **上传文件**。显示传输成功后，在主机执行 `sha256sum`，与构建机另行交付的 SHA-256 对上后再发布。[腾讯云文件管理说明](https://cloud.tencent.com/document/product/1665/84580)

**两种入口暂时都不可用时。** 开发者继续修复、复验和制包。制品通过校验后，在原 NTH 事项写明「候选已准备，待主机发布」，附产品完整提交、复验结果、制品的团队私有取件位置、独立 SHA-256 和现场验收动作。发布范围逐项注明本批涉及的 Web、daemon、反向代理或 Git 来源。益明或已获准的运维者可在自己的机器取包，按原事项确认本批获准的提交与范围，核对旧版本和回退点后发布。

以 TD-080 登录修复为例，EV-110 记录了被测提交和构建端复验。正式站先核对公网入口脚本的 SHA-256 与本批 Web 制品清单一致，再由已登录成员在**同一标签页刷新整个网页**，确认无需再次登录或授权，仍显示同一身份和原先获准的项目。把实发版本和成员实见结果一同写回原事项。页内「刷新记录」用于核对 Git 数据更新。[EV-110 登录修复的构建端验证](https://gitee.com/jewel-lu/thoth-dev/blob/4d61450ef3fdc5ca8041da5ac50cad70eceb9693/source/thoth/.agent-os/acceptance-report.md#nth-ev-110--session-continuity-and-desktop-connector-candidate)

## 新工作机从哪里开始

- **仓库和工具。** 使用自己获准的 Gitee 账号，安装 Git 和 Python 3。下列工作机示例用 Bash，适用于 macOS、Linux 或启用 WSL 的 Windows。初装和备份命令在目标 Linux 上执行。工作目录自由选择，分开存放产品源码、待传包和私有回执。
- **成员页面。** 现场验收用成员自己的 Gitee 身份登录。Gitee 成员登录、云主机运维、备份库解密分别由对应角色授权。[打开 Thoth 正式站](https://43.160.207.186/) · [站点与成员登录依据](https://gitee.com/jewel-lu/thoth-dev/blob/main/source/thoth/.agent-os/run-log.md#reply-to-site-entry-1)
- **新机要拿到什么。** 从共享 Git 取得工程索引、原事项、发布候选和工具。从有权运维者取得实例身份、主机访问方式及获准范围。从团队私有保管渠道取得此次确需的制品、校验值或恢复材料。普通来源更新只用 Git 读取、现有主机写入和成员自己的登录。密钥、验证码、带会话的 URL 和完整私有绑定留在原保管处。无需上一位的工作目录、浏览器会话或整个用户配置。

在[团队名册](../../MEMBERS.json)核对负责人的团队账号，通过已有团队联系方式向益明或原 NTH 事项指定的运维人取得实例角色、制品保管位置和联系人。共享回执写保管入口的非敏感名称及负责角色。私有库位置和解密材料由相应保管人分别交给获准操作者。正式恢复库或密钥保管人尚未指定时，将对应恢复步骤标为待办。

在工作机的新私有目录运行。Bash 的变量按本段所在机器分别设置。跨机传递下文明确的文件和校验值。

```bash
set -eu
umask 077
WORK=$(mktemp -d)
WORK=$(cd "$WORK" && pwd -P)
git clone https://gitee.com/jewel-lu/thoth-dev.git "$WORK/thoth"
git -C "$WORK/thoth" fetch origin main
TOOL_SHA=$(git -C "$WORK/thoth" rev-parse refs/remotes/origin/main)
git -C "$WORK/thoth" switch --detach "$TOOL_SHA"
PRODUCT="$WORK/thoth/source/thoth"
OPS="$PRODUCT/deploy/team-pilot/git-sources"
mkdir "$WORK/sources"
printf '工具提交 %s\n' "$TOOL_SHA"
```

从工程索引进入本次 TODO、最新 run-log 和验收记录。更新源时以实际绑定的 Gitee owner/repo 对照父仓 [PROJECTS 登记](../../PROJECTS.json)。父仓自身是 `zhixian-laboratory/teambuddy`。产品构建另选本次获准发布的完整提交，工具提交和产品提交分别记录。

## TD-083 日常更新 Git 记录

**1. 正式机取现状。** 在已授权的运维会话中运行，文件由当前登录用户私有保存。脚本只导出四个试点的标识、仓名、允许的路径和实际服务提交。把 `scope.json` 经既有私有传输通道送到工作机的 `$WORK/scope.json`。也可以只操作本次指定的项目，同步时保留其他绑定。

```bash
set -eu
umask 077
BATCH=$(mktemp -d)
sudo python3 - <<'PY' > "$BATCH/scope.json"
import json, subprocess
ids = {"team-governance", "TASE-006-agent-architecture", "thoth-dev", "fofrelay"}
rows = json.load(open("/var/lib/thoth/home/collaboration-bindings.json"))
scope = []
for b in rows:
    if b["projectId"] not in ids:
        continue
    assert b["ref"] == "refs/heads/main", b["projectId"]
    root = b["repoRoot"]
    old = subprocess.check_output(
        ["git", "-c", "safe.directory=" + root, "-C", root, "rev-parse", b["ref"]], text=True).strip()
    scope.append(dict(project=b["projectId"], repo=b["repository"]["owner"] + "/" + b["repository"]["repo"],
                      old=old, paths=b["allowedPaths"]))
assert len(scope) == len(ids) and {p["project"] for p in scope} == ids
print(json.dumps(scope, indent=2))
PY
printf '本机本批目录 %s\n' "$BATCH"
```

**2. 工作机制包。** 对照批准的项目后执行。例子覆盖四个试点。保留工程 checkout 供后续运行工具，其余仓完整克隆但不检出工作文件。工具重查远端公布的 main、旧到新的祖先关系及文件清单。每个实际发生变化的仓生成一个只含登记内容和必要 Git 对象的包。

```bash
SHIP=$(mktemp -d "$WORK/ship.XXXXXX")
python3 - "$WORK" "$SHIP" <<'PY'
import json, pathlib, subprocess, sys
w, ship = map(pathlib.Path, sys.argv[1:])
op = w / "thoth/source/thoth/deploy/team-pilot/git-sources/source_update.py"
plan = json.loads((w / "scope.json").read_text())
for p in plan:
    repo = w / "thoth" if p["project"] == "thoth-dev" else w / "sources" / p["project"]
    if not repo.exists():
        subprocess.run(["git", "clone", "--no-checkout", "--single-branch", "--branch", "main",
                        "https://gitee.com/" + p["repo"] + ".git", str(repo)], check=True)
    subprocess.run(["git", "-C", str(repo), "fetch", "origin"], check=True)
    p["new"] = subprocess.check_output(["git", "-C", str(repo), "rev-parse", "refs/remotes/origin/main"],
                                       text=True).strip()
    if p["old"] == p["new"]:
        continue
    p["file"] = p["project"] + "-" + p["new"] + ".zip"
    cmd = [sys.executable, str(op), "prepare", "--checkout", str(repo), "--repository", p["repo"],
           "--expected-old", p["old"], "--new", p["new"], "--output", str(ship / p["file"])]
    for path in p["paths"]:
        cmd.extend(["--path", path])
    p["sha256"] = json.loads(subprocess.check_output(cmd, text=True))["sha256"]
(ship / "plan.json").write_text(json.dumps(plan, indent=2))
PY
cp "$OPS/source_update.py" "$OPS/check_snapshot.mjs" "$SHIP/"
ARCHIVE="$SHIP.tar.gz"
tar -czf "$ARCHIVE" -C "$SHIP" .
python3 - "$ARCHIVE" <<'PY'
import hashlib, pathlib, sys
print(hashlib.sha256(pathlib.Path(sys.argv[1]).read_bytes()).hexdigest())
PY
```

将本次 `$ARCHIVE` 通过获准的 SFTP/OrcaTerm 上传到正式机私有目录，命名为 `records.tar.gz`。完整制品摘要从工作机可信输出另行核对。制包中断时保留既有包，重制时用新的 `SHIP` 目录。工作机源码目录、个人 Git 配置和浏览器数据留在工作机。

**3. 正式机先校验，再更新。** 下例沿用上面创建的 `$BATCH`，重连后按已保存路径重新设置。写入用既有获准的 root 运维身份，或登记 checkout 的属主和读取组。身份或组不匹配时，按原权限找对应运维人处理。将上传文件放在 `$BATCH/records.tar.gz`，并将 `TRUSTED_SHA256` 设为工作机提供的 64 位摘要。

```bash
set -eu
: "${TRUSTED_SHA256:?填入工作机独立提供的 SHA-256}"
(cd "$BATCH" && printf '%s  records.tar.gz\n' "$TRUSTED_SHA256" | sha256sum --check --strict)
FILES=$(mktemp -d "$BATCH/files.XXXXXX")
tar -xzf "$BATCH/records.tar.gz" -C "$FILES"
set -o pipefail
sudo python3 - "$FILES" <<'PY' 2>&1 | tee "$FILES.receipt.log"
import json, pathlib, subprocess, sys
base = pathlib.Path(sys.argv[1])
plan = json.loads((base / "plan.json").read_text())
bindings = "/var/lib/thoth/home/collaboration-bindings.json"
product = "/opt/thoth/source/thoth"
node = "/opt/thoth/node/bin/node"
for phase in ("verify", "apply"):
    current = json.load(open(bindings))
    for p in plan:
        rows = [b for b in current if b["projectId"] == p["project"]]
        assert len(rows) == 1, p["project"]
        b = rows[0]
        assert b["ref"] == "refs/heads/main" and sorted(b["allowedPaths"]) == sorted(p["paths"])
        assert b["repository"]["owner"] + "/" + b["repository"]["repo"] == p["repo"]
        root = b["repoRoot"]
        tip = subprocess.check_output(["git", "-c", "safe.directory=" + root, "-C", root,
                                      "rev-parse", b["ref"]], text=True).strip()
        if tip == p["new"]:
            subprocess.run([node, str(base / "check_snapshot.mjs"), product, root, tip],
                           input=json.dumps(b), text=True, check=True)
            print(p["project"], "已在目标版本", tip, flush=True)
            continue
        assert tip == p["old"], (p["project"], "服务版本已被推进", tip)
        subprocess.run([sys.executable, str(base / "source_update.py"), phase, "--bindings", bindings,
                        "--project", p["project"], "--expected-old", tip, "--input", str(base / p["file"]),
                        "--sha256", p["sha256"], "--product", product, "--node", node], check=True)
PY
```

所有目标先通过正式机上已安装的读取器。第二轮按项目逐个更新，有并发时 Git 以预期旧值保护服务分支。记录每仓的 `observedMain`、`readFiles`、`items`、`snapshotId`。某仓失败时重新读真实版本，已到目标的仓只读回，仍在旧值的仓可重试，有第三个版本的仓重新制包。发现源记录本身写错，应先在原仓修正并推送，以新提交推进。[工程更新工具与恢复语义](https://gitee.com/jewel-lu/thoth-dev/tree/abe89c73648fc0eb4957d536fb96ba694fb92f78/source/thoth/deploy/team-pilot/git-sources)

每次重试用新的解包目录和回执文件。中断交接时把本批制品、工具提交、独立摘要、源范围和 `*.receipt.log` 放到项目已授权的持久私有保管位置，在原事项注明保管人和进度。工作机的 `$WORK`、主机的 `$BATCH` 都是临时目录，换机或重启后从保管人处重新取得相同材料。

**4. 登录页验收。** 成员用自己的 Gitee 身份进入正式站，打开获准的工作区。旧界面从「协作作战图 → teambuddy 平台建设 → Thoth → 刷新记录」定位 `NTH-TD-080`，点「责任角色」和「已有的下一步安排」。若部署的 Web 已显示「团队进展」，可在工作事项搜索框搜索原 ID，再点负责人或下一步。打开字段依据核对完整文本、台账路径、行号和来源提交。旧选点可能保留旧值，刷新并重新打开选点后再读。在工作机对照 `git -C "$WORK/thoth" show "<现场来源提交>:source/thoth/.agent-os/todo.md"`。

本次登录页实见的工程提交为 `abe89c73648fc0eb4957d536fb96ba694fb92f78`。TD-080 第 1037 行的负责人为 `zgq456`，第 1040 行安排益明沿 TD-083 核对候选、四项目页面和实读来源。下一批以其实际提交与行号复核。[现场对应的原始行](https://gitee.com/jewel-lu/thoth-dev/blob/abe89c73648fc0eb4957d536fb96ba694fb92f78/source/thoth/.agent-os/todo.md#L1037) · [交接上下文](https://gitee.com/jewel-lu/thoth-dev/blob/main/source/thoth/.agent-os/run-log.md#td080-frontend-takeover-1)

## 发布 Web、服务端或新站

现有站点的 Web 更新沿[单一发布入口](#用同一条发布命令交接给下一台工作机)。曾使用手工流程的旧批次沿[原回执格式及回退命令](https://gitee.com/zhixian-laboratory/teambuddy/blob/69f1590e15c5e43c125e9d3269990dc72be4b488/docs/adoption/Thoth跨机部署SOP.md#发布-web服务端或新站)核对。

**首次部署或服务端升级。** 初装从工程手册的完整命令逐项执行。确认受控 Linux 实例和持久盘、正确架构的 Node，固定目标 SHA。无 Gitee 访问的主机使用从该提交制作的私有源码包，核对独立 SHA-256、Git PAX 提交以及归档内允许的文件。构建 daemon/Web，设置 `/var/lib/thoth`、`/srv/thoth/repos` 和各自卷标，服务用户只读获准仓、可写自己的状态。安装并验证 systemd 单元及 Caddy 配置，使公网 HTTPS/WSS、同源 Gitee 回调到达回环 daemon。测本机 `curl -fsS http://127.0.0.1:6688/api/health`、公网证书与真实浏览器。已有主机先核对挂载与原卷标，隔离构建，保留旧版本、Web 制品和经恢复验证的备份。发布窗口停写，依目标版本升级，健康、成员权限和原始字段验证通过后恢复使用。若有数据迁移，按已验证恢复点回退并对账其后写入。[Linux 建站及升级依据](https://gitee.com/jewel-lu/thoth-dev/blob/abe89c73648fc0eb4957d536fb96ba694fb92f78/source/thoth/deploy/team-pilot/README.md)

**新加坡 EV-112 配套升级实例。** 换机后，运维从上文的 OrcaTerm 或已获准的 SSH 入口进入正式机，在 root 私有目录 `/opt/thoth/releases/ev112-kit.*` 找到本批 `product/`、四仓来源包 `ev112-sources.tgz` 与切换工具包 `ev112-cutover.tgz`，按工程回执逐一核对 SHA-256。读取 `/opt/thoth/.ev112-cutover/window.json` 可定位此次切换的阶段与已验证的同机恢复点。需要回退时，以 root 身份从已核验的切换工具包解出整套脚本，先运行 `python3 -B cutover.py status`。确认其他写入已暂停后，运行 `python3 -B cutover.py rollback --fence caddy --writers-paused`，恢复旧程序、Web、来源引用和绑定，保留切换后写入的数据库记录。[EV-114 独立摘要与正式站验证](https://gitee.com/jewel-lu/thoth-dev/blob/main/source/thoth/.agent-os/acceptance-report.md#nth-ev-114--td-083-singapore-release-of-ev-112)

Gitee 应用管理员设置当前站点精确的 `/api/team/gitee/callback`。OAuth 应用配置、稳定的团队令牌加密密钥、父仓数字 ID 经私有管理渠道交给目标主机，用受限文件持久保存。新站首次发布四仓，按登记规程核对 Gitee 数字身份、允许文件、原工作区与候选后执行 `enroll prepare`、`enroll publish`。改地址时同时核对证书、公开 origin、Gitee 回调。已在运行的项目日常更新走上面的 TD-083 流程。[成员登录配置](https://gitee.com/jewel-lu/thoth-dev/blob/abe89c73648fc0eb4957d536fb96ba694fb92f78/source/thoth/deploy/team-pilot/README.md#enable-real-gitee-and-existing-project-records) · [新站登记与撤回](https://gitee.com/jewel-lu/thoth-dev/blob/abe89c73648fc0eb4957d536fb96ba694fb92f78/source/thoth/deploy/team-pilot/registration/README.md)

### TD-063 与 TD-087 配对发布

益明已在新加坡切换配对服务 `231b4bdb851892f5a8eb773f8228197c290e3c38`，成员页已核对四个项目。EV-115、EV-116 保留发布前的宽窄屏与批注联验；EV-119 记录正式服务切换、恢复点和实际对外路由。网页和本机 Codex 已读回同一处的两条批注，异机 WorkBuddy 由张国旗继续核对。[正式站回执 EV-119](https://gitee.com/jewel-lu/thoth-dev/blob/265b4ec765dd25e105b6ed1ebc48a12c72a36bb9/source/thoth/.agent-os/acceptance-report.md#nth-ev-119--singapore-field-release-and-member-lookup) · [EV-115 首页验收](https://gitee.com/jewel-lu/thoth-dev/blob/345e9bf71d2412c0e91f644045af47215290bff7/source/thoth/.agent-os/acceptance-report.md#nth-ev-115--dense-work-view-and-bounded-web-question-service) · [EV-116 批注验收](https://gitee.com/jewel-lu/thoth-dev/blob/1ea5d21db8075c630c66316b14584225576e1ff7/source/thoth/.agent-os/acceptance-report.md#nth-ev-116--member-page-and-installed-codex-source-annotations)

接班人先从正式机现役 Web 目录取入口 SHA-256 和资源清单。本次验过的运维包保存在主机私有目录 `/var/backups/thoth-ev118-operator-kit`，从获准的运维入口取用，逐项核对完整摘要。只换网页时保留旧入口和旧资源，校验新入口实际请求的 Brotli、gzip 解压后与原始文件一致，再打开新旧链接。只更新工程原账时，按已登记的单仓流程对实际旧提交和共享目标提交依次执行 `verify`、`apply`、`status`。跨机批注保留原选点、引文和 Git 完整提交，供双方刷新后核对。

1. **停写并验证恢复点。** 在本批维护窗口封住公网写入，暂停来源同步、计划任务和其他写端，停止 Thoth。记下截止点、旧 daemon 提交、实发 Web 和 Caddy 配置摘要、四个 Workspace 的 ID 与 Git 引用。按 TD-084 冷备完整数据卷、仓库卷和旧制品。用快照 ID 在隔离空目录运行 `pilot_backup.py verify-restore`，核对 SQLite、绑定和一条已知记录。在恢复副本上用配对版演练 Workspace 从 v14 升到 v15，再用原 v14 副本与旧程序验证回退。[冷备与隔离试恢复](https://gitee.com/jewel-lu/thoth-dev/blob/231b4bdb851892f5a8eb773f8228197c290e3c38/source/thoth/deploy/team-pilot/backup/README.md#prove-a-recovery-point-and-switch-hosts)
2. **切换服务、网页和桌面连接入口。** 从同一候选切换 daemon 与 Web，核对回环健康和公网实际加载的资源。在现网 Caddy 配置中只合入 `@collaboration_mcp` 及对应 `handle`，精确匹配 `/mcp/collaboration` 的 POST、GET、DELETE，转发到回环 daemon。保留原配置，执行 `caddy validate` 再重载。从外网验证有效 HTTPS，无凭据 POST 一个小 JSON 应得 **401**，GET 应得 **405**。若仍是 404，先核对实际站点、匹配路径、已加载配置和运行版本，再测试成员连接。[精确路由与验证](https://gitee.com/jewel-lu/thoth-dev/blob/231b4bdb851892f5a8eb773f8228197c290e3c38/source/thoth/deploy/team-pilot/README.md#enable-the-desktop-collaboration-connector)
3. **在两台机器验同一条原文。** 成员用自己的 Gitee 登录，核对可见项目与实际仓库权限。益明在「Thoth → NTH-TD-063 → 标题」选字写第一条批注。本机 Codex 用自己的 `collaboration.annotate` 授权读第一条、写第二条。把站址、项目、事项、字段、原话和 Git 提交交给 zgq。zgq 在自己的 WorkBuddy 用单独授权读前两条、写第三条并回报 ID，益明在原选点刷新核对三条的原话、署名与来源版本，再让 Codex 回读确认第三条 ID。只读成员应可读、写入应被拒绝。撤销测试连接后用原连接复读应被拒绝。沿 TD-063／083 保存两端客户端版本、实发提交、可见范围和验收结果，凭据由各成员自行保管。[双机核对步骤](https://gitee.com/jewel-lu/thoth-dev/blob/231b4bdb851892f5a8eb773f8228197c290e3c38/source/thoth/docs/desktop-connectors.md#check-the-same-annotation-from-two-machines)
4. **需要回退时保护新批注。** EV-112 上述命令适用于当时的程序和来源切换。如果本批已将 Workspace 升至 v15，旧 daemon 应与本批经过验证的 v14 恢复点一同还原。若切换后已接受写入，先再次封住写端，保全完整 v15 副本并核验新批注的 ID、署名、原文版本与数量。记录两个截止点间的写入和撤权，交由益明确认补回安排，核对旧版 Web、代理、成员权限及已撤连接后再恢复使用。[批注存储升级与回退](https://gitee.com/jewel-lu/thoth-dev/blob/231b4bdb851892f5a8eb773f8228197c290e3c38/source/thoth/deploy/team-pilot/README.md#upgrading-the-workspace-for-source-annotations)

## 换主机、失败恢复和交接

换工作机只需重新取得访问与工具。更换正式主机还需恢复服务状态。备份使用独立于原实例且获准的加密存储。团队指定保管人分别交接备份访问、恢复口令、稳定令牌密钥、OAuth 配置、独立发布制品与校验清单。Git 只保有已提交的记录，成员权限数据库、已撤销凭据、工作区、绑定及保留的旧选点需从相应恢复点取得。当前坚果云归档用于演练，正式数据的恢复截止点以独立机器实际还原并核对的快照为准。[恢复规程与演练区别](https://gitee.com/jewel-lu/thoth-dev/blob/abe89c73648fc0eb4957d536fb96ba694fb92f78/source/thoth/deploy/team-pilot/backup/README.md)

正式迁移时封住旧机入口和写入端，做停写后的最终备份。在隔离替代机验证 restic 数据和 `pilot_backup.py verify-restore` 的确切快照，核对卷标、SQLite、四仓版本及绑定、Web/daemon 制品，按规程装入空目标卷。先验已知原始字段及合法成员可见范围，并用已撤权身份验证拒绝。若备份早于撤权，按恢复规程处理恢复出的旧会话，重新登录核验。通过后切入口，切换时始终只保留一个写端。[目标机还原与切换](https://gitee.com/jewel-lu/thoth-dev/blob/abe89c73648fc0eb4957d536fb96ba694fb92f78/source/thoth/deploy/team-pilot/backup/README.md#prove-a-recovery-point-and-switch-hosts)

把本次结果写回工程原 NTH 事项、验收记录和 run-log。另一台机器接手时，应能从其中找到原事项、操作范围和发布提交，也能核对各仓的旧值、目标、实读版本，以及 Web 与 daemon 各自的版本或制品指纹。保留登录页字段及出处，写明已通过的验收、待验证事项、下一动作与责任人。私有包、恢复密钥及带登录态的链接各自保留在获准渠道，公共记录只指明取得入口和负责角色。
