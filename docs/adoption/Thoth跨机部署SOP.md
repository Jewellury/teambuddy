# Thoth 跨机器部署与现场核对

接手者先确定要改变什么。四个项目的 Git 记录、浏览器加载的 Web、服务器运行的 daemon 各有自己的版本。接手一项工作后，先从共享仓取得发布目标，再读目标主机的实际状态。现场例子是 NTH-TD-083 更新正式站记录，随后在登录页核对 NTH-TD-080 的负责人和下一步。[工程接续入口](https://gitee.com/jewel-lu/thoth-dev/blob/main/source/thoth/.agent-os/project-index.md) · [原事项账](https://gitee.com/jewel-lu/thoth-dev/blob/main/source/thoth/.agent-os/todo.md)

| 需求 | 执行位置与结果 |
| --- | --- |
| 原台账已变，网站还显示旧安排 | 新工作机准备 Git 记录包，现有正式机更新对应仓的本地 main，再按下文核对登录页。 |
| 发布首屏、搜索等新界面 | 在独立构建目录生成 Web，在正式机切换静态入口并核对浏览器实际下载的资源。 |
| 新建站点，或升级服务端 | 在获准的 Linux 主机构建、配置持久卷、服务、HTTPS 和登录，核对运行版本与业务读链。 |
| 原主机退出或丢失 | 在隔离的替代主机从经验证的机外备份恢复，再核对记录、身份和撤权。 |

## 从另一台机器进入新加坡正式机

正式站由益明协调运维（NTH-TD-083）。换机后可以从浏览器新标签页开始。云账号须有这台实例的访问权限，项目成员查看 Thoth 时使用自己的 Gitee 账号。

**用浏览器打开 OrcaTerm**

1. 在**实际操作部署的机器**打开实例详情，用有权访问该实例的腾讯云账号登录。核对地域 **新加坡**、实例名 **Ubuntu-FMGI**、实例 ID `lhins-rnwn9jv1`、公网 IPv4 `43.160.207.186`。也可从轻量应用服务器列表选「新加坡」，按实例 ID 定位。若账号看不到该实例，请益明核对账号和地域。[打开 Thoth 实例详情](https://console.cloud.tencent.com/lighthouse/instance/detail?searchParams=rid%3D9&rid=9&id=lhins-rnwn9jv1) · [打开腾讯云轻量应用服务器列表](https://console.cloud.tencent.com/lighthouse/instance/)
2. 在实例详情右上角点 **登录**，或在 **服务器登录** 中选 **免密登录**，打开 OrcaTerm。遇到身份验证时，由云账号持有人在腾讯云页面完成，再返回终端。若接手的 AI 看不到浏览器，操作者可把该标签页交给**同一台机器**上的 AI，或亲自在终端执行后续命令。交接时回报实例 ID 和「已进入终端」即可。密码、密钥、验证码及带会话的链接留在各自的登录或保管渠道。[腾讯云网页登录说明](https://cloud.tencent.com/document/product/1207/44642)

**已有 SSH 别名的工作机。** 把实际获准的别名赋给 `THOTH_SSH_ALIAS`，用 `ssh -G "$THOTH_SSH_ALIAS" | awk '$1 == "hostname" || $1 == "user" || $1 == "port"'` 核对连接目标，再用 `ssh "$THOTH_SSH_ALIAS"` 登录。别名由各工作机配置，缺少别名时直接走上面的控制台入口。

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

## 用同一条发布命令交接给下一台工作机

日常发布从工程仓的 [release.py](https://gitee.com/jewel-lu/thoth-dev/tree/main/source/thoth/deploy/team-pilot/release) 进入。益明协调新加坡实例，操作者在自己的机器取得团队授权的 Git 版本和云主机角色。团队成员的 Gitee 登录用于页面验收。个人 SSH 私钥、云账号二次验证和服务凭据各自由保管人使用。

**准备工作机。** 从 NTH-TD-083 本批发布回执取得工具完整提交，在获准的 Gitee 仓检出该版本，装 Git、Python 3。构建新 Web 时另外需要 Node 24.14.0、npm 11.9.0 和访问锁定 npm 包的网络。准备目录由当前操作者保管，换机时可重新克隆。

```bash
set -eu
umask 077
git clone https://gitee.com/jewel-lu/thoth-dev.git thoth-release
cd thoth-release
git switch --detach "${TOOL_SHA:?填本次交付的部署工具完整提交}"
REPO=$(pwd -P)
RELEASE="$REPO/source/thoth/deploy/team-pilot/release/release.py"
WORK=$(mktemp -d)
cd "$WORK"
```

**仅更新网页，有已授权 SSH。** 先在本机核实 SSH 主机指纹、别名和实例身份。脚本使用严格的已知主机校验，远端以已有的 root 或可非交互 sudo 的运维身份运行。把本批批准的网页源码完整提交设为 `WEB_SHA`，已有 SSH 别名设为 `THOTH_SSH_ALIAS`。

```bash
python3 "$RELEASE" status --ssh "$THOTH_SSH_ALIAS" --json --web-inventory > status.json
python3 "$RELEASE" build-web --repo "$REPO" --ref "$WEB_SHA" --base-status status.json --output candidate
if test -f candidate/plan.json; then
  python3 "$RELEASE" ship candidate/plan.json --artifacts candidate --ssh "$THOTH_SSH_ALIAS"
fi
```

`build-web` 在一次性检出中按锁文件安装依赖，固定两个 Metro worker，从目标提交导出网页。它按线上静态文件的 SHA-256 复用相同资产。首页和资产全部相同会返回 `unchanged: true`。有变化时只携带所缺的新文件和清单。主机先检查当前后台版本和旧首页，再准备静态目录及 Brotli、gzip 副本，原子切换静态目录。后台进程继续运行，已打开的旧标签页仍能加载原先的散列文件。多端功能如果要求新增服务能力，请选用包含后端步骤的计划。

**仅有 OrcaTerm。** 沿上文进入同一实例。若主机已保留一份经过校验的含 Web 工具的发布包，直接用它执行 `status --json --web-inventory`。首次从准备机生成只读状态工具。

```bash
python3 "$RELEASE" prepare-status --output status.pyz
```

把 `status.pyz` 经 OrcaTerm 文件管理上传到本批私有目录，在该目录核对构建机单独给出的 SHA-256，随后执行 `sudo python3 -I ./status.pyz status --json --web-inventory > status.json`。将 `status.json` 取回准备机，执行上面的 `build-web`。仅在产生计划时制包。

```bash
python3 "$RELEASE" prepare candidate/plan.json --artifacts candidate --have status.json --output release.pyz
```

上传 `release.pyz`，在远端同一目录执行输出中的 `hostCommand`。该命令先核验整个包的独立摘要，再运行安装。回看当前结果用 `sudo python3 -I ./release.pyz status --json`。若云账号要求本人扫码，在腾讯云页面完成；另一工作机用自己的运维入口。

**服务升级、回退和中断。** 已验的分层读取及 TD-091 程序有[固定计划、真实制品和重建入口](https://gitee.com/jewel-lu/thoth-dev/tree/main/source/thoth/deploy/team-pilot/release/recipes/td083-td091)。从同一个已核实的工程提交取得 `plan.json` 和 `artifacts/`，替换上例的两个输入即可。计划逐项固定旧／新后台版本与网页入口 SHA、制品 SHA；下一批有新提交时要生成相应计划和制品。已有 SSH 的 `ship` 先读取主机状态，只发送缺少的步骤；OrcaTerm 的 `prepare --have status.json` 使用同样的判断。机密运行环境、成员数据与恢复口令留在既有私有渠道。

- 部署后先核对 `status`、公网 HTTPS 与实际页面字段，再沿原 NTH 事项记录实际版本和结果。
- 有 SSH 时对同一计划使用 `ship … --action rollback`；网页单步计划会回到原入口，多步计划每次回退一个已完成步骤。OrcaTerm 可在原上传目录执行 `sudo python3 -I ./release.pyz rollback`。两代页面的资源都保留。
- 中断时先查 `status`。若有 `pending`，有 SSH 时对原计划执行 `ship … --action recover`，OrcaTerm 执行 `sudo python3 -I ./release.pyz recover`。看到其他版本时先核对当前发布者。保留原计划、制品和校验摘要；换机后可从对应工程 Git 版本或本批获准的私有制品保管处重新取得。

这套入口用两处隔离环境实测过。准备机从空依赖缓存重建 `8773ce8` 的 Web，52 个文件的入口摘要复现为 `2b73762c…7574b4`。对照上一版 `d1a73eb` 的资产目录，制品包含 10 份新内容，共 2,877,967 字节。断网 Linux 接手端从原 Web 和原服务的静态中间件出发，真实执行发布、重复发布和回退，后台进程一直存活，旧入口恢复到 `fced29aa…bf2463`。真实团队登录和公网入口仍按本批现场验收核对。

## 发布 Web、服务端或新站

**只更新 Web。** 在独立于在线目录的 Linux 构建目录切到指定产品提交。安装依赖前核对跟踪文件与该提交一致，记录 SHA。源码归档直接从该提交导出。用 Node 24.14.0、npm 11.9.0，按工程手册执行 `npm ci --ignore-scripts` 和 `npm run build:web`。4 GiB 主机按手册把 Metro 限到两个 worker。确认导出目录 `packages/app/dist` 和它引用的脚本、样式齐全。在授权成员身份或隔离测试环境核对与当前 daemon 的协议兼容性。[正式构建步骤](https://gitee.com/jewel-lu/thoth-dev/blob/abe89c73648fc0eb4957d536fb96ba694fb92f78/source/thoth/deploy/team-pilot/README.md#build-on-the-target-architecture)

1. 正式机确认 `systemctl show thoth-team.service -p MainPID -p ActiveState` 和 `/opt/thoth/release.commit`。为现有的 `/opt/thoth/source/thoth/packages/app/dist` 输出全树 SHA-256 清单（含旧散列资源及入口），在独立私有位置保留完整旧导出、版本和清单。新导出同样制包并独立校验摘要，在站外目录解开。
2. 对于仅新增内容寻址资产、替换 `index.html` 的更新，先安装并核验新资产，保留旧资产供已打开的标签页使用。同名非入口文件要逐字节一致。再将验证过的新入口放在目标目录同一文件系统内，通过原子改名替换 `index.html`。若同名固定资源也发生变化，使用完整、已验证的新 Web 目录和维护窗口统一切换，预留整目录回退。同一时间只有一个发布者写静态目录。
3. 在正式 HTTPS 首页和作战图检查 HTML 返回 200，浏览器按新入口下载相应 JS/CSS。对照静态文件 SHA-256、打开实际项目、核对上述字段。daemon 可能向响应 HTML 注入站点地址，应以磁盘原始 HTML 和公网资产分别校验。切换失败时恢复上一步保留的入口或完整目录，确认旧引用可访问、服务 PID 与回环健康正常。从干净仓可取得构建流程和以下清单做法，历史工作机缓存不属于交接物。[Web 制品清单](https://gitee.com/jewel-lu/thoth-dev/blob/abe89c73648fc0eb4957d536fb96ba694fb92f78/source/thoth/deploy/team-pilot/backup/README.md#preserve-the-web-release-served-at-this-cutoff) · [正式站切换实例 EV-103](https://gitee.com/jewel-lu/thoth-dev/blob/abe89c73648fc0eb4957d536fb96ba694fb92f78/source/thoth/.agent-os/acceptance-report.md#nth-ev-103--td-083-web-loading-feedback)

**单入口发布命令。** 前两段用于发布，在目标 Linux 同一 Bash 会话执行。第三段供需要回退的运维人使用，可从新会话执行。使用获准发布者的账号，先指定经核实的绝对路径。试点的 `WEB_LIVE` 是 `/opt/thoth/source/thoth/packages/app/dist`，`WEB_STAGE` 是本次已校验解包的全新静态目录。`PRIVATE_RELEASE_STORE` 是获准且可持久取回的私有制品目录。这三个目录应彼此独立。`WEB_MANIFEST` 是发布方在构建端用下方 `inventory` 规则生成的完整资产清单，单独核对其 SHA-256。`EXPECTED_OLD_INDEX` 取自切换前已确认的旧入口摘要。

```bash
set -euo pipefail
: "${WEB_LIVE:?}" "${WEB_STAGE:?}" "${WEB_MANIFEST:?}" "${PRIVATE_RELEASE_STORE:?}" "${EXPECTED_OLD_INDEX:?}"
umask 077
python3 - "$WEB_LIVE" "$WEB_STAGE" "$PRIVATE_RELEASE_STORE" <<'PY'
import sys
from itertools import combinations
from pathlib import Path
roots = [Path(p).resolve(strict=True) for p in sys.argv[1:]]
assert all(p.is_dir() for p in roots)
assert all(a != b and a not in b.parents and b not in a.parents for a, b in combinations(roots, 2))
PY
WEB_RECEIPT=$(mktemp -d "$PRIVATE_RELEASE_STORE/web.XXXXXX")
inventory() { (cd "$1"; find . -type f -exec sha256sum -- {} + | LC_ALL=C sort); }
hash_file() { sha256sum < "$1" | cut -d' ' -f1; }
test -z "$(find "$WEB_STAGE" "$WEB_LIVE" ! -type d ! -type f -print -quit)"
inventory "$WEB_STAGE" > "$WEB_RECEIPT/received.sha256"
cmp -- "$WEB_MANIFEST" "$WEB_RECEIPT/received.sha256"
test "$(hash_file "$WEB_LIVE/index.html")" = "$EXPECTED_OLD_INDEX"
NEW_INDEX=$(hash_file "$WEB_STAGE/index.html")
printf '%s\n' "$EXPECTED_OLD_INDEX" > "$WEB_RECEIPT/old-index.sha256"
printf '%s\n' "$NEW_INDEX" > "$WEB_RECEIPT/new-index.sha256"
inventory "$WEB_LIVE" > "$WEB_RECEIPT/previous.sha256"
tar -czf "$WEB_RECEIPT/previous-dist.tar.gz" -C "$WEB_LIVE" .
cp -- "$WEB_LIVE/index.html" "$WEB_RECEIPT/index.before"
printf '切换回执 %s\n' "$WEB_RECEIPT"
```

切换时保留已有文件。新资源先在目标目录生成完整临时文件，校验后通过硬链接发布。同名固定文件内容有变化，命令会在替换入口前停止，沿上文的完整目录发布处理。

```bash
(
  set -eu
  umask 022
  cd "$WEB_STAGE"
  while IFS= read -r -d '' f; do
    dst="$WEB_LIVE/${f#./}"
    if test -e "$dst"; then cmp -- "$f" "$dst"; continue; fi
    [[ "${f##*/}" =~ [0-9a-f]{32,64} ]]
    mkdir -p -- "$(dirname "$dst")"
    tmp=$(mktemp "$(dirname "$dst")/.thoth-asset.XXXXXX")
    install -m 0644 -- "$f" "$tmp"
    cmp -- "$f" "$tmp"
    ln -- "$tmp" "$dst"
    rm -- "$tmp"
  done < <(find . -type f ! -path './index.html' -print0)
)
test "$(hash_file "$WEB_LIVE/index.html")" = "$EXPECTED_OLD_INDEX"
tmp=$(mktemp "$WEB_LIVE/.thoth-index.XXXXXX")
install -m 0644 -- "$WEB_STAGE/index.html" "$tmp"
test "$(hash_file "$tmp")" = "$NEW_INDEX"
mv -T -- "$tmp" "$WEB_LIVE/index.html"
test "$(hash_file "$WEB_LIVE/index.html")" = "$NEW_INDEX"
```

从正式 HTTPS 入口按上文第 3 步核对。若操作途中换人，先从私有回执取两份入口摘要。线上仍是旧值时，可重新检查候选并续传剩余资产。线上已是新值时，直接做页面验收。遇到第三个值时，找当前发布者核对。若本批需要回退，将原私有回执目录设为 `WEB_RECEIPT` 并设置静态根 `WEB_LIVE`。以下命令核对新旧摘要，再原子恢复。已发布的散列资产继续保留给正在访问的标签页。

```bash
set -euo pipefail
: "${WEB_LIVE:?}" "${WEB_RECEIPT:?}"
hash_file() { sha256sum < "$1" | cut -d' ' -f1; }
NEW_INDEX=$(cat "$WEB_RECEIPT/new-index.sha256")
EXPECTED_OLD_INDEX=$(cat "$WEB_RECEIPT/old-index.sha256")
test "$(hash_file "$WEB_LIVE/index.html")" = "$NEW_INDEX"
test "$(hash_file "$WEB_RECEIPT/index.before")" = "$EXPECTED_OLD_INDEX"
tmp=$(mktemp "$WEB_LIVE/.thoth-revert.XXXXXX")
install -m 0644 -- "$WEB_RECEIPT/index.before" "$tmp"
mv -T -- "$tmp" "$WEB_LIVE/index.html"
(cd "$WEB_LIVE"; sha256sum --check --strict --quiet "$WEB_RECEIPT/previous.sha256")
```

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
