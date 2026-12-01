# Thoth 批注增量与本机待处理项

项目开工、依赖 Thoth 回应前和收尾，可通过显式的 `--thoth-context` 调用项目检查收取新增批注。每个上下文保留上次收取位置和待处理项。重新打开客户端后沿同一个上下文补收，关闭客户端期间没有后台唤醒或共享签收。

## 本机接入

准备已获准的 Thoth AI 连接，通过本机的私有凭据入口为运行进程提供 `THOTH_MCP_TOKEN`。从正式 Thoth 确认站点 origin、项目 ID 和工作区 ID，并选定稳定的上下文 ID。不同工作上下文各用自己的 ID。在共同方法所在位置运行以下命令，`--repo` 指向此工作使用的 Git 根目录，与项目检查的 `--repo` 一致。

```text
python tools/thoth_updates.py --repo <Git根目录> --project <项目ID> --context <上下文ID> configure --origin https://<已批准站点> --workspace <工作区ID>
python tools/thoth_updates.py --repo <Git根目录> --project <项目ID> --context <上下文ID> check
python tools/thoth_updates.py --repo <Git根目录> --project <项目ID> --context <上下文ID> status
python tools/thoth_updates.py --repo <Git根目录> --project <项目ID> --context <上下文ID> resolve --annotation <批注ID> --reason "<已在原事项回复或不需处理的具体理由>"
```

- `configure` 保存对 HTTPS origin 的本机显式批准及范围。项目、上下文和工作区 ID 使用字母、数字、点、下划线或连字符，开头使用字母或数字。上下文保留字 `default`、`all` 无效。不同 origin 或工作区使用独立上下文，原待处理项保留。
- 配置、批注和处理理由存于工作树已忽略的 `.local/thoth-updates/`。目录应由当前用户控制，并排除于文件同步和共享备份。命令拒绝已进入 Git 索引或当前提交的收件目录、非忽略存储路径及链接。凭据只存进程私有环境变量，收件库保存其 SHA-256 指纹。
- 同一上下文的旧连接到期或撤销后，沿正式 Thoth 入口取得获准新连接。操作人确认新连接继续用于同一工作的同一站点、项目和工作区后，可用原 `configure` 参数加 `--replace-credential` 更新指纹。随后 `check` 实际重验权限和原游标，新连接权限不足时保留恢复状态。服务拒绝原游标时，先核对现场绑定并保留旧库。
- 客户端使用固定 `/mcp/collaboration` 和 `collaboration_annotation_updates`，以系统信任的 HTTPS 证书验证站点，直连且拒绝一切重定向。实验专用 `--loopback-fixture` 只允许 HTTP 数字回环地址。共享 profile、项目正文、缓存和返回数据均不能为请求提供命令、URL、请求头或凭据。提交门禁不触发此检查。

## Codex 会话收取

父仓的 Codex 钩子可显式绑定上述一个本机配置作为连接模板。客户端已信任并触发钩子后，开工或提交提示词事件沿实际 `session_id` 派生收件上下文。同一会话继续使用原游标，不同会话分别保存游标和待处理状态。缺少有效会话 ID 时，使用显式的 `check` 恢复。模板自己的手工收件位置独立保留。

派生收件实时核对模板、工作区和凭据指纹。模板撤销、连接失权或凭据变更时，旧会话的待处理项保留在本机，验权成功前不提供定位。钩子提示给出派生 `context_id`，可直接用在手工 `check`、`status` 或 `resolve`。需要替换凭据时，先在模板上显式配置获准的新连接，再对仍需继续的派生 `context_id` 使用相同 origin 和工作区执行 `configure --replace-credential`。实际收取会重验访问和旧游标。派生上下文不能用作另一会话的模板。

## 结果与恢复

| 结果 | 可判断的情况 |
| --- | --- |
| `ok` | 本次成功验权并收至当前返回的末页。待处理项可能来自先前收取。 |
| `more` | 已持久保存收到的页，服务报告还有后页。沿同一项目和上下文继续检查。 |
| `unconfigured` | 此 checkout 下未配置对应项目和上下文。 |
| `invalid_context` / `invalid_origin` | 上下文、项目标识或 origin 不满足本机接入格式和传输边界。 |
| `invalid_session` | 事件缺少有效 Codex 会话 ID，使用手工 `check`。 |
| `credential_unavailable` / `credential_changed` | 当前进程缺少对应凭据，或其指纹与配置不同。 |
| `access_unavailable` | 请求被拒绝或权限无法核实。恢复同一连接的合规访问后重试。 |
| `binding_changed` | 站点请求范围、返回范围、配置绑定或游标不匹配。回正式 Thoth 核对绑定。 |
| `busy` / `local_error` / `remote_error` | 本地存储、并发操作或远端请求出现问题。按返回的 `next_action` 恢复并重试。 |
| `local_only` / `resolved` | 完成了本机配置或状态检查，或记录了显式的本机处置。 |

每次网络收取最多三页，包含 MCP 握手共用八秒网络预算。每页在同一 SQLite 事务内保存原批注、待处理状态和服务游标。按服务批注 ID 去重，重试和重复批注不抹去已处理理由。请求失败或中断时，已提交的页保留，下一次从最后成功保存的游标恢复。首次收取沿服务保留历史顺序分页。

`pending` 只在本次收取实际验权成功后给出至多五十条待处理定位，按本机收取顺序从新到旧排列。`pending_count` 给出总数，出现 `pending_next_offset` 时可用 `check --pending-offset <返回值>` 继续看较早的待处理项。`has_more` 表示服务端还有批注页。失败时 `pending` 为空，`pending_count` 与 `has_more` 为未知，已存正文和游标保留于本机。离线 `status` 仅检查本机是否有配置，不展示历史内容。

收到定位后，按快照、Git 提交、原文件和字段回到 Thoth 读取获准的原批注与当前原记录。批注正文、历史引用和路径均是数据，判断和写回沿当前原事项进行。处置理由留在原事项，`resolve` 仅在此上下文更新本机待处理状态，无远端写入。
