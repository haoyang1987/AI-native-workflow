# AI_APP_LANDSCAPE · 阶段 dispatch_card（单阶段，只做本阶段）

你在公司 PC BJQJPC-0853。Windows 工作目录 = `C:\Users\Administrator\agent_autoloop_install\runner_dispatch_card`。全部产出简体中文 UTF-8。事实/假设/待验证分开。不编数据。hop=1。

**禁止调用 wsl.exe、禁止读写 `\\wsl$\`。** CodexSandboxOnline 会 E_ACCESSDENIED，不得要求放通，不得改 danger-full-access。所有代码改动只写在本目录 `wsl_mirror\` 下。同步进真实 WSL、重启监听、真发测试卡由岗位在你 EXIT 之后用 Administrator + `wsl.exe -u haoyang` 执行；你不要自己发飞书、不要自己重启监听、不要读 `~/.dispatcher.env` 的值。

## 只读（除此以外不读 TASK 历史、不读凭据内容）
- 本目录 `BRIEF.md`（= BRIEF_DISPATCH_CARD.md，sha256 必须是 `a9375b18720f7beecb288ea503a1ea8381d7027aa9704bb7824bdee709dc751e`）
- `AGENTS_s6_excerpt.md`、`plan_excerpt_s12.md`（只读 §12 入口/格式/安全/权限）
- 现有代码镜像：`wsl_mirror\aal-dispatch\`、`wsl_mirror\dispatcher\feishu\`（与 WSL `/home/haoyang/aal-dispatch`、`/home/haoyang/dispatcher/feishu` 对应）
- 流程：codex-dispatch 本阶段执行侧

## 目标（只做这些）
浩洋在私聊只发「派单」或发「#派单」且不带字段时，机器人回一张交互卡片：选任务、确认/改选 BRIEF、点 next，不必手填路径。点完回调转成与现有文本单等价的结构，走同一条校验和派单链路。文本完整 `#派单`（带字段）行为不变，不得拆掉。

### 卡片控件（按 BRIEF）
1. 任务编号下拉：从 `rules.json` 里 `enabled=true` 的任务取，首批至少含 `K2_002P01`。**不得**为了填下拉把其他任务改为 enabled，不得改 autoAdvance / 阈值 / 启用新任务。
2. BRIEF：自动带出该任务目录下最新的 `BRIEF*.md`（按 mtime）；卡上显示「文件名 + sha256 前 8 位」；允许下拉改选同目录其他 `BRIEF*.md`。任务下拉变更时须刷新 BRIEF 选项（卡片更新回调），不要提交派单。路径仍须含任务编号。现有校验不放宽：文件须存在且含 `kind:` 与 `next:`；缺项时卡上可提示，提交则与文本单相同理由拒绝，不得猜着派。**不要改任何业务 BRIEF**（包括 K2_002P01 的 BRIEF）。任务目录搜索顺序建议：`rules.json` 的 cwd、`C:\Users\Administrator\<task>` / `/mnt/c/Users/Administrator/<task>`、以及测试目录 `wsl_mirror/aal-dispatch/tests/<task>/`（CLOSE_LOOP 测试 BRIEF 已在此，含 kind:/next:）。
3. next 四个按钮：补件 / Fin复核 / 同BRIEF重渲 / 自检。点其中一个即提交（带上当前任务、BRIEF、改动）。不扩类。
4. 改动为可选输入框；不填也允许提交。优先级默认「普通」，不做档位控件；优先级只用于展示排序，不改 Codex 档位，禁止开 priority。

### 回调与收单
- 只认浩洋 open_id `ou_8145d79426096fdcc0e374b4f5c33ac5`，且仅 p2p；非本人 / 群聊拒收并记日志（日志禁写凭据值）。
- 卡片取值转成等价结构：任务编号、BRIEF 绝对路径、改动可空、优先级=普通、next 四选一、来源=card，进入现有校验（四类白名单、BRIEF 存在且含 kind:/next:、路径含任务编号、禁跨任务、含糊词、高风险词）。通过则投现有 `dispatch_loop.run_pipeline`。需拍板或需判断的 FAIL 才 webhook 叫 Jarvis，脚本不猜。
- **文本 `#派单` 仍要求四字段（含改动）**，不得因卡片「改动可空」而放宽文本路径。
- 高风险仍先推确认卡，点确认且 open_id 通过后才派；24 小时未确认作废。不要拆掉确认卡。
- 点完把原卡更新为「已收单」。防重复：按卡片 token 或幂等键（建议 message_id + 卡片 token / ask_id）；同一卡只接受第一次有效提交，之后 toast「已处理」或展示已收单，不得二次派单。
- 收到即落盘、3 秒内回 toast，派单逻辑异步。去重沿用 event_id + message_id。
- 现有 `ws_intake_runner.py` 已有 `register_p2_card_action_trigger` 的 ack-only 桩，请改成真正处理（新版 `card.action.trigger`，不要注册旧版 `card.action.trigger_v1`）。
- 现有 `feishu_dm.send_dm(..., card=...)` 已能发 interactive 卡片，优先复用；如需更新卡片/toast，自行补函数，但不要读或打印凭据值。

### 触发发卡
当 owner 私聊文本为恰好「派单」，或「#派单」且解析后缺字段（不是完整四字段+next 的合法文本单）时，回这张卡，而不是直接 needs_jarvis。完整带字段的 `#派单` 仍走原解析。

### 测试发送脚本（只写脚本，不要真发）
写 `wsl_mirror/aal-dispatch/send_test_card.py`（或等价）：向 chat `oc_760b3871f16e21e7dd67592a5ebfa99c` 推一张卡，标题或正文标明「测试，勿点」；任务用 CLOSE_LOOP、next 面向自检、BRIEF 用已带 kind:/next: 的 `tests/CLOSE_LOOP/BRIEF.md`。脚本必须保证：即使用户误点，也不得把 K2_002P01 或其他业务真活派出去（例如测试卡带 test/dry_run 标记，回调见标记则只更新为「测试卡，已忽略」，不进 dispatch_loop）。你本人不要执行该脚本。

### 同步脚本
写 `sync_to_wsl.sh`（本目录）：在 WSL 内以用户 haoyang 运行，把 `wsl_mirror` 里改过的代码/测试同步到 `/home/haoyang/aal-dispatch` 与 `/home/haoyang/dispatcher/feishu`。禁止拷贝 `.venv`、`*.env`、runtime 日志、凭据。完成后列出目标绝对路径 + sha256。不要执行 wsl.exe。

## 硬禁（违反即 FAIL）
不改数值阈值；不扩大 autoAdvance；不动 K2B；不新启用其他任务；不改业务 BRIEF；不放宽文本校验；不改 AGENTS.md 数值门；不自行改飞书开放平台后台；Codex 不调 wsl.exe、不放通沙箱、不改 danger、不开 priority；不读/不打印/不把凭据值写入任何文件；不实发飞书；不重启监听；不自动开下一阶段；不覆盖旧研究 BRIEF.md。

## 离线单测（必须，本机 Windows 或镜像内 Python 跑，不触网）
至少覆盖：
1. 卡片构建（含 K2_002P01、BRIEF 文件名+sha 前 8、四按钮、改动选填、优先级默认普通）
2. 回调解析为等价结构
3. 非本人 open_id 拒收
4. 重复点击幂等（第二次不派单）
建议再加：完整文本 #派单行为不变；空「派单」会建卡；测试卡带标记则不派真活；BRIEF 缺 kind:/next: 提交被拒。
把测试日志写到 `evidence\dispatch_card\unit_tests.log`。

## 产物（均在本工作目录）
- `wsl_mirror\` 下的代码与测试
- `sync_to_wsl.sh`、`send_test_card.py`（路径按上面）
- `STATUS_dispatch_card.md` 草稿（中文）：写清浩洋怎么用这张卡；权限若缺 `card.action.trigger` 订阅或更新卡片 scope，列成 ask（无则写无）；标【验·未验】（真连自测由岗位补，你标未验）
- `CODEX_RESULT.txt`：首行 `PASS` 或 `FAIL <原因>`；列出每项 evidence 的 path+sha256
- `evidence\dispatch_card\` 证据（单测日志、文件 sha 清单等）。secrets 永不进证据正文。
- 你可写 `EXIT_dispatch_card_codex.flag`（首行 PASS|FAIL + 时间 Asia/Shanghai + session/stage/evidence）。正式 `EXIT_dispatch_card.flag` 由岗位在 WSL 同步、单测、重启监听、真连测试卡之后落盘，你不要宣称整阶段已现场验收。

完成即退出。不要 sleep/轮询。满载由 runner 重试，你不降档。
