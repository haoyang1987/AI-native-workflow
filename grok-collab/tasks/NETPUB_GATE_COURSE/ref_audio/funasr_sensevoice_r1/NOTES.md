# FunASR + SenseVoice 试转说明（与课件 PPT 还原分开）

整理时间：2026-11-23 22:04 Asia/Shanghai。本目录是新交付，未覆盖旧转写或任何 pptx。

## 为什么在 box 上用 CPU

按批准优先使用家里电脑 Haoyang（machineId `bf0da956-5960-4ecc-9262-e5ad29506691`，RTX 5090）。2026-11-23 21:49 Asia/Shanghai 调用 ListMachines 时该机 `connected: false`。未改去公司 PC BJQJPC-0853（当时应在跑 K2_007A01 Blender）。改在本机 box 做 CPU 推理，速度仍可接受。

## 项目、模型、版本、设备

| 项 | 值 |
| --- | --- |
| 工具包 | FunASR 1.4.29（`funasr.AutoModel`） |
| 模型仓库 | ModelScope `iic/SenseVoiceSmall`；权重与 Hugging Face `FunAudioLLM/SenseVoiceSmall` 的 `model.pt` 相同 |
| 识别模型 SHA256 | `833ca2dcfdf8ec91bd4f31cfac36d6124e0c459074d5e909aec9cabe6204a3ea`（官方 LFS oid） |
| VAD | `fsmn-vad` / `iic/speech_fsmn_vad_zh-cn-16k-common-pytorch`，SHA256 `b3be75be477f0780277f3bae0fe489f48718f585f3a6e45d7dd1fbb1a4255fc5` |
| 标点 | SenseVoice `use_itn=True`（未再单独跑 ct-punc：本批段内已有标点） |
| Python | 3.13.5，venv 在 `/workspace/tools/funasr-venv` |
| PyTorch | 2.15.0+cpu，torchaudio 2.11.1+cpu，onnxruntime 1.32.0，modelscope 1.40.3 |
| 设备 | box CPU，Intel Xeon 8 核，无 GPU（`nvidia-smi` 不可用，`torch.cuda.is_available()=False`） |
| 语言 | 简体中文，`language=zh` |

ModelScope 首次拉 SenseVoice 权重偏慢，改从 `https://hf-mirror.com/FunAudioLLM/SenseVoiceSmall/resolve/main/model.pt` 下载同一 LFS 对象，放入 ModelScope 缓存后再由 FunASR 加载。

## 源文件（只读复制，未改原件）

| 代号 | 原件 | 时长 | SHA256 |
| --- | --- | --- | --- |
| A | `ref_audio/ref_audio_A_17m10s_20250605_voicememo.m4a` | 00:17:10.38 | `a3c66daa3a410cd19b2bfef7ae559467b4e24094bc8a176a003d536f2bbf53f5` |
| B | `ref_audio/ref_audio_B_26m22s_20261119.m4a` | 00:26:22.83 | `dc24f6a1fddf26bc3dbfa201f8c6916adea5a17c8cc21036f643fd407c7de2d1` |

词表来源：`/workspace/tasks/NETPUB_GATE_COURSE/raw/网络出版物内容把关要点_2025-06_source.pptx`（SHA256 `172ddf9d39b13e15d4e68cd494a564bd282c9564323d8aa6a2155a6615a93fdf`），71 页，抽 209 条。照录源课件用字（含「博机率」「锦褰」「居龙」「花赛」「免赛」等原文异体），不回改课件。转写正文按课件主体用字校正（「博几率」「锦囊」「洗炼」「屠龙」「公通字[2007]3号」等），每处可回溯到 ASR 原句。

## 实际命令

```bash
# 1) 复制后转 16 kHz 单声道 WAV（不改 m4a 原件）
ffmpeg -y -i ref_audio_A_17m10s_20250605_voicememo.m4a -ac 1 -ar 16000 -sample_fmt s16 work/ref_audio_A_16k.wav
ffmpeg -y -i ref_audio_B_26m22s_20261119.m4a -ac 1 -ar 16000 -sample_fmt s16 work/ref_audio_B_16k.wav

# 2) 安装（CPU 版 PyTorch，后装 FunASR）
uv venv /workspace/tools/funasr-venv --python /usr/bin/python3.13
uv pip install --python .../funasr-venv/bin/python torch torchaudio --index-url https://download.pytorch.org/whl/cpu
uv pip install --python .../funasr-venv/bin/python funasr modelscope soundfile onnxruntime sentencepiece

# 3) 识别（脚本：work/transcribe_funasr.py）
export MODELSCOPE_CACHE=/workspace/tools/modelscope-cache
python work/transcribe_funasr.py --audio-id A --wav work/ref_audio_A_16k.wav --outdir asr_raw --hotwords lexicon/hotwords.txt --device cpu
python work/transcribe_funasr.py --audio-id B --wav work/ref_audio_B_16k.wav --outdir asr_raw --hotwords lexicon/hotwords.txt --device cpu

# 4) 词表后处理与出稿（脚本：work/render_transcripts.py）
python work/render_transcripts.py
```

识别流程：先 `fsmn-vad` 切段（A 80 段，B 113 段），再逐段 SenseVoiceSmall。正文只采用 ASR 输出，不用 LLM 听写代替。LLM/规则只做词表内明显同音、近音校正和标点保留；`asr_raw/asr_raw_*.json`、`corrections_*.jsonl`、`corrections_pass2_*.jsonl` 保存原句与替换记录。

耗时（含模型加载，Asia/Shanghai）：A 21:59:40–22:00:22（约 42 秒）；B 22:00:24–22:01:20（约 56 秒）。CPU 上单段实时率约 0.03–0.06。

## 与旧转写的【待核实】对照（未改旧文件）

旧稿标记写法是「【待核】」等，统计时一并计入；本版统一为「【待核实：具体片段】」，只标对不上的词或短句，不整段标。

| 文本 | 标记次数 | 说明 |
| --- | ---: | --- |
| 旧近字稿 A `TRANSCRIPT_A_verbatim.md` | 44 | 43 处【待核】+ 1 处【把握偏低】 |
| 旧近字稿 B `TRANSCRIPT_B_verbatim.md` | 60 | 53 处【待核】+ 3 处【待核：置信偏低】+ 2 处【把握偏低】+ 2 处模型幻觉说明 |
| Codex R1 A `codex_r1/TRANSCRIPT_A_R1.md` | 131 | 全部为【待核】 |
| Codex R1 B `codex_r1/TRANSCRIPT_B_R1.md` | 227 | 全部为【待核】 |
| **本版 A `TRANSCRIPT_A.md`** | **23** | 相对旧近字稿减少 21 处；相对 Codex 减少 108 处 |
| **本版 B `TRANSCRIPT_B.md`** | **11** | 相对旧近字稿减少 49 处；相对 Codex 减少 216 处 |

合计：本版 34 处，旧近字稿 104 处，Codex R1 358 处。SenseVoice 对「博几率、棋牌、系统抽水、公通字、洗炼、开宝箱、拼图抽奖」等课程用词明显稳于旧 whisper 听写；开场、个别口误和数字仍有 residual 错误，已单独标出，未整页打待核实。

## 本版仍待核实（请对照原声）

**A（23 处）：** 开场「这个是不对人的事啊，做大家。」「不管不好判断」「想心办法到我」；「实现这个服」「抽奖天呢」「你好好听听」；法规句残留「为民事拘规得而」「显示器规定了」「买辖权」「这个海是」「不能成熟」「不能支付的概念」；「1001B」；「限下至次」；「评股是次」「这股次」「国库消费和不续消费」「金济数」；「双轨制破明器」「说定」；「限制40次」（课件与后文多为每天 50 次，此处 ASR 作 40，未改数字）；「宝箱隐费」；「一键31次和一键那5止次」。

**B（11 处）：** 「失败今日」；「随机销售不同的手候」；「策定标准」；短音「到成」；「随续性」；「合接」；「4镯」；1 秒「睡觉」；「国际这个这这个是不好大致」；「国金格法」；「游C」。

典型已校正、可在 `asr_raw` 回溯的例子：「国际律/国际日/搏击率/合辑率」→「博几率」；「公公字2007第3号」→「公通字[2007]3号」；「原新闻处管政组」→「原新闻出版总署」；「能规反第十条」→「《移动游戏内容规范》第十条」；「洗脸石」→「洗炼石」；「探堡」→「探宝」；「出洲抽奖」→「拼图抽奖」；「托卡玩法」→「抽卡玩法」；「泵造」→「锻造」；「白日机」→「白天鹅」（后文有「丑小鸭」）。

## 交付文件

均在 `/workspace/tasks/NETPUB_GATE_COURSE/ref_audio/funasr_sensevoice_r1/`：

- `TRANSCRIPT_A.md` / `TRANSCRIPT_B.md`：带粗时间范围的完整转写
- `TRANSCRIPT_A.txt` / `TRANSCRIPT_B.txt`：同内容纯文本
- `NOTES.md`：本说明
- `SHA256SUMS.txt`：本目录主要交付与中间件校验和
- `lexicon/hotwords.txt`、`lexicon/source_pptx_text.txt`、`lexicon/lexicon_meta.json`
- `asr_raw/`：ASR 原结果、校正日志、运行日志（可回溯）
- `work/`：16 kHz WAV 副本、转写与出稿脚本（源 m4a 仍在上一级目录，未改）

未上传外发，未修改课件或 `/workspace/slides/netpub-restore-dBFg8g`，也未改旧转写。
