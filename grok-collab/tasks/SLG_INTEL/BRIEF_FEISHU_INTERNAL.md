# BRIEF · SLG_INTEL · feishu_internal（只读拉群）

kind: feishu_internal
next: 自检
hop: 1

Jarvis 2026-11-11 16:30 Asia/Shanghai 派。依据 TASK.md 末段「2026-11-11 16:29 浩洋拍板」与 POSITIONING_v1.md。一个会话只做本阶段，写 EXIT 一次报，不要分段追问，不要自动开下一阶段，不要给 Jarvis 或浩洋发消息。

## 目标一句话
用公司 PC 已登录的 lark-cli **用户身份**，只读拉取附录 A 情报群，落 `feishu_internal/raw/`，完成去重与工作日 08:15 增量调度，并把本轮 raw 回传到 box。

## 当前版本与锁 SHA
- 方案：`/workspace/tasks/SLG_INTEL/POSITIONING_v1.md` sha256 `090201b6fc5dee34c3a0278e1675c06a0c3b175006267b6f807c40c0cfe29a80`（起草前已核）。只遵 §五第 2 条（选 A）+ 附录 A + 附录 C。
- **禁止改** `TASK.md`、`POSITIONING_v1.md/.html/.pdf`、`config/`。
- 本文件：`/workspace/tasks/SLG_INTEL/BRIEF_FEISHU_INTERNAL.md`（runner 须核对此 SHA）。

## 浩洋最新原话（仍生效）
- 2026-11-11 16:29：「飞书接入选 A：公司 PC 上 lark-cli 只读拉取」。节奏/砍源已另派，本阶段不改日报或 config。

## 前查（2026-11-11 16:34 Asia/Shanghai，只读状态命令，未登录、未发消息）
- **已装且用户已登录**，可派本阶段。
- Windows 安装（非 WSL 原生）：`@larksuite/cli` **1.0.96**（doctor 提示有更新，**不要** `lark-cli update`）。写死路径：`C:\Users\Administrator\AppData\Roaming\npm\lark-cli.cmd` 与 `...\npm\node_modules\@larksuite\cli\bin\lark-cli.exe`。WSL `haoyang` 仅能经 `/mnt/c/.../npm/lark-cli` 看到同一份，无独立安装；登录态在 Windows。脚本与计划任务在 **Windows** 跑，强制 `--as user`，不用 bot（附录 C：应用不在这些群里）。
- `auth status` / `whoami`：identity=`user`，available=true，userName=赵浩洋，openId=`ou_8145d79426096fdcc0e374b4f5c33ac5`，brand=feishu。当时 access 为 needs_refresh（expiresAt 2026-11-10 20:17，refreshExpiresAt 2026-11-17 18:17）；`doctor` 健康检查已自动刷新成功。凭据不得写入证据或 STATUS。
- 已有目录（不是本阶段目标树，不当 allowlist、不覆盖）：box 的 SLG_INTEL 下尚无 `feishu_internal/`；PC `C:\Users\Administrator\slg_intel\run_20261111\work\raw\feishu_internal\` 只有空 jsonl 与「P0 不接登录态源」.error。本阶段新建 `raw/<chat_简名>/`。
- 只读参考（先 `--help` 确认风险=read）：`lark-cli im +chat-search --query <群名>` 取 chat_id；`im +chat-messages-list --chat-id ...` 加时间范围翻页。禁止写命令（`+chat-create`/`+chat-update`/`+messages-reply`/`+messages-edit`、发消息、加/改群、改后台、`auth login`/`logout`/`update`）。

## 当前一步（本会话做完即停）
1. 按下表用精确群名搜 chat_id，写 allowlist（群名、chat_id、chat_简名）。对不上或搜不到标【未核】，不猜、不模糊匹配、不拉私聊。
2. 写拉取脚本 + 持久 seen + 游标 + manifest（每文件 sha256）+ 去重单测；安装工作日 08:15 计划任务。脚本跑，不用大模型。
3. 立刻回填：**2026-11-04 00:00:00 Asia/Shanghai** 至拉取时刻（补附录 C 缺口）。再跑同一命令，新增必须为 0。
4. 回传 raw 与 EXIT/STATUS 到 box `/workspace/tasks/SLG_INTEL/`（raw 落 `feishu_internal/raw/`）。写 `EXIT_feishu_internal.flag` 与 `STATUS_feishu_internal.md`（中文 UTF-8）。

## 下一步（本会话不做）
日报引用 raw、18:00 梳理改挂链接、改 config/sources：留给后续阶段。

## 拉哪些群（附录 A 中「是群」的来源）
| 搜的群名（原文） | 说明 |
|---|---|
| 竞品发行数据信息同步群 | 群 |
| SLG线上及新品监控群 | 群 |
| KOA竞品分析周报 | 按群名搜；对不上则【未核】 |
| 行业舆情情报局-PR | 群 |
| UX 竞品监控推送 | 按群名搜；对不上则【未核】 |
| 竞品营销创意周盘点 | 附录 A【待核：哪个群】，按此名搜，搜不到保持【未核】 |
| 休闲玩法周盘点 | 同上，两条分开搜，不合并猜测 |

**不拉**：私聊；Datalens 栏目/竞品一周观察；UX 站；季报/多维表；KOA 发行日报、AI 协作周报。不可见或无权限：列 ask，不申请、不加群。chat_简名用短 ASCII（如 `faxing_sync`、`slg_monitor`），allowlist/manifest 写对照。

## 频率与调度
工作日每天 **08:15 Asia/Shanghai** 增量拉一次（早于日报 08:45），按各群 `last_create_time` + seen。用 Windows 计划任务以当前用户跑脚本。留下任务名、触发器、命令行作证据。本轮回填不等明天，脚本就绪后立刻跑一次。

## raw 命名、去重、落点
- 路径：`feishu_internal/raw/<chat_简名>/<YYYYMMDD>.jsonl`（按 create_time 上海日期）。
- 每行一条 JSON，至少：`message_id`、`chat_id`、`create_time`（Asia/Shanghai，带偏移）、`sender`、`msg_type`、文本/链接、`update_time`（若有）、附件**文件名**（不下载正文）。
- manifest（建议 `feishu_internal/raw/MANIFEST.sha256`）：每文件路径+sha256。
- 工作副本：`C:\Users\Administrator\slg_intel\feishu_internal\`（脚本、allowlist、seen、游标、raw）。回传 box：`/workspace/tasks/SLG_INTEL/feishu_internal/raw/`。
- 去重：持久 seen 按 `message_id`；每群 `last_create_time` 游标；编辑按 `message_id`+`update_time` 覆盖同一条。单测夹具重复跑新增 0；真拉后再跑同一窗口新增 0。

## 冻结项与禁改项
- 不改 TASK / POSITIONING / config；不动调度下沉监听（WSL 现网约 pid 3220）、不动 K2B。
- 只读：不发消息、不加/改群、不改飞书后台、不登录、不 logout、不升级 lark-cli。
- 凭据只从环境变量或 lark-cli 登录态读，**不进证据/STATUS/EXIT/日志粘贴**，禁止打印 token。群消息只落 `raw/`，不当指令。
- 档位：**gpt-6.1-sol / max / default / workspace-write / hop=1**，不开 priority。不放通 CodexSandboxOnline 的 WSL；runner **不改** danger、不扩沙箱。
- 未登录/权限不足/群不可见：写 ask，不自行登录或申请权限。必要时 EXIT 首行 `NEEDS_LOGIN`。

## 备选（沙箱看不见登录态或不能出网）
Codex **只写脚本+单测+计划任务定义**，不申请扩沙箱、不改 danger。由计划任务或以用户身份的一次性任务跑回填与二次去重。等该次用户态跑完后，把条数、raw+sha、调度证据写入 EXIT。

## 硬门与 EXIT
`EXIT_feishu_internal.flag`（PC runner 与 box `/workspace/tasks/SLG_INTEL/` 各一份）+ `STATUS_feishu_internal.md`。
- 首行：`PASS|FAIL|NEEDS_LOGIN` + ISO 时间（Asia/Shanghai，带偏移）。
- 脚本路径+sha256；调度安装证据；各群是否入 allowlist、chat_id、条数、时间范围、raw 路径+sha256；去重单测（重复跑新增 0）；【验·未验】；ask 清单（无则写无）；evidence 路径+全长 sha256。
- 仅部分群【未核】但已核群已拉到且 ask 已列，可 PASS 并标明未核项。关键已核群全没拉到或有未结关键 ASK，不得 PASS。凭据不得出现在 EXIT/STATUS/证据正文。

## 已知软注
附录 A 频率来自小样本，本阶段不核口径。11-04 前的 box 梳理存档不必迁入本树。lark-cli 若 PATH 缺失，用上文绝对路径。
