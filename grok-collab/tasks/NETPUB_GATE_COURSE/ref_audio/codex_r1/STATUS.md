# 内容把关课程 · 参考音频重新转写对比 R1

## HEADER_OK

| 会话字段 | 本次执行 |
|---|---|
| 实际模型标识 | `gpt-6.2-astra` |
| 推理档 | `max` |
| 速度档 | `default`（阶段启动锁记录，实际 exec 参数未启用 priority，服务端逐请求档位未回传） |
| 会话 ID | `01a1f4fd-945d-76a3-812a-750b06d40056` |
| 执行方式 | Mac 后台 Codex exec，PID 29777，hop=1 |
| 会话开始时间（Asia/Shanghai） | 2026-11-20T02:07:02+08:00 |
| HEADER_OK 时间（Asia/Shanghai） | 2026-11-20T02:08:20+08:00 |
| 90 分钟截止时间（Asia/Shanghai） | 2026-11-20T03:38:20+08:00 |
| BRIEF SHA256 | `8dd06a6042e4c4a1306f47e0877317eaf86dc09d14acf50e23dedd8fa41ae295` |

会话身份、实际模型及推理档取自本会话的 session_meta、turn_context，并核对本次启动参数。阶段锁属于同一 exec 进程。

## 收口

- result: PASS
- session: 01a1f4fd-945d-76a3-812a-750b06d40056
- stage: AUDIO_R1
- hop: 1
- 完成时间（Asia/Shanghai）　2026-11-20T02:42:29+08:00

A、B 均已从原始 m4a 完成全段识别。原音和随件旧稿的八项 SHA256 已复核。
本会话通过本地 ASR 和同时间段的独立识别输出做文本校核。A、B 均先试开头一分钟。Apple zh_CN 出现较多碎片，Whisper large-v3 Q5_0 能连续识出 B 的“人民币挂钩”，选其为主底稿。
初次连续解码在 A 约 03:58 后反复续写同一句，已从原音按停顿逐窗独立推理。主模型试样仍将一处关键术语识为“国际日期”。易读版保留判断条件，术语、法规引语、易混数字及残句已在各段列出待核，供人工据原音复听。

| 录音 | 原稿条目 | 新识别条目 | 对照段 | 待核项 |
|---|---:|---:|---:|---:|
| A | 58 | 262 | 13 | 20 |
| B | 73 | 361 | 18 | 31 |

B 的主识别在 09:40.57–09:52.69 有 12.12 秒语句空档，Apple 同段含每日次数的碎句。B 旧稿末条至 26:43，比原音容器时长 26:22.835 多约 20.17 秒。两个位置均已标明。

HTML 已在断网 Chrome 中检查两份正文切换、目录、待核定位、两份原音的分段回听、窄屏宽度及禁用 JavaScript 时的正文。主会话另用 afinfo 与 shasum 抽查了 B 尾段。外部派单方可据回执独立核验。

## 输入证据

| 原始文件 | SHA256 |
|---|---|
| `../raw/ref_audio_A_17m10s_20250605_voicememo.m4a` | `a3c66daa3a410cd19b2bfef7ae559467b4e24094bc8a176a003d536f2bbf53f5` |
| `../raw/ref_audio_B_26m22s_20261119.m4a` | `dc24f6a1fddf26bc3dbfa201f8c6916adea5a17c8cc21036f643fd407c7de2d1` |
| `../raw/TRANSCRIPT_A_verbatim.md` | `36b9ddadf9dc415dfa5242e5d398f9d4358c4b13c3bacd8a34916a25ad968ee0` |
| `../raw/TRANSCRIPT_B_verbatim.md` | `477f81d966fe2af5615975800b6e831c489d5e26d4cea06fb01e503da55a1165` |
| `../raw/TRANSCRIPT_A_paragraphs.md` | `1a685f7cdbdeff84de87c834108405841064d69ac975074c0471d026d2a010f9` |
| `../raw/TRANSCRIPT_B_paragraphs.md` | `3249835a00994f49cc93e9a02e9422c301d81d2f116878902b4cccb9990f43b7` |
| `../raw/LECTURE_REF.md` | `3293ef2f6c4b659f0594432a1e9a6011ed1a9eb105f9a7504782c877ad66b6b9` |
| `../raw/META.md` | `d8b3695280fdf012b0627733aefca1c3dffbca7b702aba4787d13c127d4227cd` |

## 交付与运行证据

路径相对本 STATUS，每项列出完整 SHA256。阶段回执为 `EXIT_AUDIO_R1.json`，回执写出后的复核为 `VERIFY_AUDIO_R1.json`。

| 证据 | 路径 | SHA256 |
|---|---|---|
| 离线中文对比 | `COMPARE_AUDIO_R1.html` | `302be9ea5f95cd32068369bbc74c978de58ac18ce0b464c76f828fe5a81d684f` |
| A 时间戳底稿 | `TRANSCRIPT_A_R1.md` | `99ed74fdd3ccf14731614627afd0b24612c5cab44c31f39068862f4bd71dbc1b` |
| A 易读版 | `READABLE_A_R1.md` | `a1cd30dbf9674cef5104c8b2f8b80ca5fe52aaac3b54162d5679c85f2541efd3` |
| B 时间戳底稿 | `TRANSCRIPT_B_R1.md` | `4072c5aae51328e07e3b686303c7fa31b12e8cbd66eab02e710b25c9e3e0e252` |
| B 易读版 | `READABLE_B_R1.md` | `da6ef620a4399c62801fc1d78d65a0045e5e6edd1d2b82120a2205a521a2f364` |
| 源音频与解码时长 | `evidence/audio_inputs.json` | `23e80d4b19ec2abed4265de56a0440d9a6ddf8c3078848ecf4d5b3b63d6159bb` |
| Apple 本地识别程序 | `evidence/transcribe.swift` | `187f3968606bcc39d66fb6714fc3fec1d9024a5e93a49a13c3454795fbdf7f2a` |
| Whisper 本地识别程序 | `evidence/transcribe_whisper.py` | `49882f9114e3e10caf62d99e82383ea51fb9e05efbcf7a9ca1aa50196bf3aad3` |
| Apple 运行记录 | `evidence/apple_run.json` | `96da69001eda1ea66be3510f5fae9b6add0c8e09d1a5466aac4ebed727486a10` |
| Whisper 公开权重身份与全 SHA | `evidence/whisper_model.json` | `5fb3c8d021335c54f35d727ba8ccf44ea02e5cb2d734f2d8e0239757122bcafc` |
| 试转比较与选择 | `evidence/minute_review.json` | `42735291e57af014df5aead5e6226fc34209c39c3576d982b0c3c34f0bef08bf` |
| Whisper 一分钟试转引擎日志 | `evidence/whisper_minute.log` | `8fbfa19da8e17a6c79d52b7caccc2c6086d8545cad17b256d827395ea78906b9` |
| Whisper 初次连续解码诊断日志 | `evidence/whisper_full.log` | `43656b983d527a7f8684aac6385cb2f7b6b16ce0a46a92fcea297b8f1ae18c99` |
| Whisper 正式分窗引擎日志 | `evidence/whisper_window_full.log` | `eb2f3ef6d4472749280e96eaa415ad4517b994650efa19a9f878f4276e87bc0f` |
| 分窗复测日志 | `evidence/whisper_window_probe.log` | `c5055cfceee1d7e7d42a19df7058cbd24374c552468906cfa0beb48bf8ae0c2b` |
| 正式分窗转写程序 | `evidence/transcribe_windows.py` | `b5a9f5b59afb8299557564942cf9fe7e85392fa96499ac5e29a4954158bc9ba0` |
| 连续解码异常与分窗复测 | `evidence/window_review.json` | `0e3928144d4e31d4718c85014513191c38b96d4f1d5a5fbd41922347bb3cf3bb` |
| 模型时标空档与 Apple 词级旁证 | `evidence/gap_check.json` | `086eafa99eb1f453432adfd485502f4f444ed812eb1ded306b74599478a780a7` |
| 时段与待核索引 | `evidence/alignment_index.json` | `a703c18011374c4a72bc4da3be536734b3137a1db85f8d45a5762258238b9c48` |
| 主会话独立抽查 | `evidence/parent_spotcheck.json` | `37eb7a77f48b91d1c4061484d24a327bb1822d93df1bf10d2685b866003911df` |
| 输入、覆盖与中文校验 | `evidence/quality.json` | `e709580982308609589345c8e10b3d77202a52e3fd7fbc7f27b63e94dc34103b` |
| 离线浏览器验收 | `evidence/browser_offline.json` | `a7b068772fe2f6253a3705fc49bef5c77728b4228aa15ee4c43ffe5866457683` |
| 路径、全 SHA 与新鲜度校验器 | `evidence/verify_r1.py` | `8826ff0ca89bcf3a825a6daa4af9dabdf82e7510edceae245e5d442f5956b353` |
| 离线页面操作检查程序 | `evidence/verify_browser.cjs` | `2ee903c4640fed7a36fe3c1e9868f0fcf9eb4342eb862a35ffed1447668f66f0` |
| 主会话尾段独立核对程序 | `evidence/check_tail.py` | `a056e7b9067b2d1040c481e3d02d6e9e3f423bc53073b57026334d9c754226eb` |
| 桌面宽度检查截图 | `evidence/offline_desktop.png` | `fae64c82129c93fd50eb7a1ee14710ace5f0f3549fa0cb819ea769aa3bd523f4` |
| 窄屏宽度检查截图 | `evidence/offline_mobile.png` | `56669b2ad02fca1f093595ebdf2ce24a4b3937daa9e2af9694e5fb2931055795` |
| A Apple 一分钟输出 | `evidence/A_minute.jsonl` | `508887f1f1b87b748ee2a5d9a1480a765045767a42dab1f1b28a97ca8126c769` |
| A Apple 全段输出 | `evidence/A_apple_full.jsonl` | `92aadc0f70c95f5dbb2157bc52b772fcf98c6cc41d71073e13b4ce8a0d5d0441` |
| A Whisper 一分钟输出 | `evidence/A_whisper_minute.json` | `9e203b6e400a63294489b414888132fbd45536347fd6155984ed7b5ef7cd21b5` |
| A Whisper 初次连续解码诊断输出 | `evidence/A_whisper_full.json` | `5d9d825be971bd1d74c1dd9ec2504a371f258a1f56745579ad6172c9e1241649` |
| A Whisper 独立分窗复测 | `evidence/A_whisper_window_probe.json` | `2b5e7b173b280cb6807fb1537259e7ea605263835343afc3a5a52e6ce6c3c3e9` |
| A Whisper 正式分窗全段原始输出 | `evidence/A_whisper_window_full.json` | `b07fcc6267acae7f0a4fc74841de6feadfb4984c31cedd7a849149dba2d1488c` |
| B Apple 一分钟输出 | `evidence/B_minute.jsonl` | `44095d09ad6251f82851cf95c517f0bfb62efc72e4d67d6e465baa242c6baa0f` |
| B Apple 全段输出 | `evidence/B_apple_full.jsonl` | `994a473b8b80ba4ee09e528aabc8d9bc9118ab406540765ac19d78ca2179177d` |
| B Whisper 一分钟输出 | `evidence/B_whisper_minute.json` | `40239ca531135e7109c4ffcb3331acdb5b2cb4e6040d3b5ad012884914ff1d84` |
| B Whisper 初次连续解码诊断输出 | `evidence/B_whisper_full.json` | `bafc2d03464251c5991d22c271517c4723aa190aa4e155032f0467bc8055a355` |
| B Whisper 独立分窗复测 | `evidence/B_whisper_window_probe.json` | `a7ac0bfa788a97b62a3f64d499426ff16d5c8f30bb2181d3545bf3af7fc96dd0` |
| B Whisper 正式分窗全段原始输出 | `evidence/B_whisper_window_full.json` | `cb04128f34079228726dd98e08033a58b5703ac7600b672ebfa95f27ddaa0aa6` |
