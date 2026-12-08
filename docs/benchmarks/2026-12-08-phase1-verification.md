# Phase 1 游影合一工程验证 · 2026-12-08

两份自包含试玩和两条 30 秒成片已在 Apple M1 Pro 上生成。两例均通过 0-Port 仿真门，成片两种画幅各独立重跑一次，逐帧解码和离线 PCM 一致。硬件测试覆盖本机 Chromium/ANGLE Metal。§12 的独立真人实拖与正常玩家的团灭比例尚待实玩，广告宿主真实商店落地也未验收。本次保留工程分支供交接。

| 本机实测 | 006 Rift Alley Rescue | K2_007P01 Bone March |
|---|---:|---:|
| 单 HTML 原始字节 | 367,682 | 48,117 |
| 专属源码 + JSON，含空行 | 456 行 | 295 行 |
| 再计入靶点专项验收源码 | 548 行 | 439 行 |
| 0-Port CLI 启动至进程退出 | 739.93 ms | 355.44 ms |
| 首个可辨操作 / 首个正反馈 | 1 / 3 tick | 1 / 1 tick |
| 首次破墙或有效命中 | 0.050 s | 0.0167 s |
| 首圈球心扫过 2π | 1.583 s | 无链球 |
| 结算 CTA | 78.117 s | 35.017 s |
| 全局最高 Draw Calls | 16 | 14 |
| 1080×1920 完成一帧 p99 | 1.70 ms | 1.90 ms |
| 同步帧耗时样本数 | 4,747 | 2,161 |

## 试玩、内核与资产

006 历史交包实测 6,339,129 B，完整 SHA-256 见下方 JSON。新 HTML 含双角色、场景、音效、HUD、CTA 桥与完整运行时代码，字节数下降 **94.20%**。旧包的 1.20–6.63 s 是特定站位的首圈时间。新例将出生 Z 从 4.40 m 移到 1.18 m，首墙在 −0.48 m，测得原地持按和默认路线均在第 3 tick 首破。这个改动与 Tier-0 的扫掠和链球驱动共同影响开场。模拟走完 12 段墙、6 只敌人、3 名获救者、四次升级，仓存 16 砖，余 14 金。封墙绕行用例受阻。该版本以弹簧、扫掠与折线绕角替代八节刚体，记录到 106 个绕角 tick。球穿固体和链段穿固体均为零。仓库按足额扣砖，握点 IK 和历史异形破口保留为复刻差异。

| K2 原角色 | 原字节 | 编译后字节 | 三角面 | 骨骼与动画 |
|---|---:|---:|---:|---|
| hero | 1,246,672 | 145,604 | 2973 | 原 56 骨，idle/run |
| survivor | 4,347,124 | 89,776 | 1999 | 原件无骨架，补 7 骨，idle/run |

合计由 5,593,796 B（5,462.7 KiB）降至 **235,380 B**。旧 v0.2 两个 GLB 另行实读取共 710,796 B。编译器去 morph、归一脚底/朝向、裁剪动画轨道并写入 256×256 JPEG。Blender 导回后，两者采样顶点的最大实际形变为 0.13148 m 与 0.02155 m。场景代码与九件可独立导出的 GLB 共用几何构造。输入目录按实盘使用 `~/Documents/Codex/2026-11-29/006_workflow_v2_impl_v1_3_effect_3`；原始 v0.2 与两个历史工程均只读。

固定步为 1/60 s，使用 xorshift32 和整数输入行。纯 JS Tier-0 物理源文件 2,888 B，Foley 源文件 5,892 B。通用浏览器入口经 esbuild 树摇、压缩后 38,817 B，gzip -9 后 17,681 B，该数排除示例、角色和 HTML 外壳。ISimPhysics 提供可挂载的 Tier-1 Rapier 契约；本轮实际运行的是 Tier-0。共享 WebGL2 实例批次负责角色、碎屑、金币与场景。环境反射使用程序化粗糙度预滤贴图，HUD 字形首次生成后上传纹理。常规手玩关闭 preserveDrawingBuffer，逐帧 WebGL → Canvas2D 回拷数为 0。普通 rAF 路径实测左侧画圆、右键、W + Space 后音频为 running，顿帧 4 帧，震屏 18 帧。

TTFA 取有输入与中立输入首次出现不同位置的仿真 tick。TTFR 取首次正反馈事件。端到端输入设备、显示器和扬声器延迟没有仪器测量。帧耗时覆盖固定步、场景生成、渲染提交及单像素同步栅栏；这一次诊断读回只存在于基准脚本。独立 GPU 查询的 p99 为 006 4.059 ms（42 个有效样本）、007 1.939 ms（50 个有效样本）。

## 007 冻结设计与 §12 证据

| 条目 | 本机观察 |
|---|---|
| 1–2 手玩与接管 | CDP 向页面真实指针处理器发送按下、移动、松开。初期直行在第 180 tick 从 1 人增至 2 人，横移漏门仍为 1 人。第 1520 tick 的 Boss 在场接管保留原局，同一状态步按下前后摘要一致。 |
| 3–4 重播与换肤 | 两种操作轨迹及 Boss 接管轨迹均用原皮重播两次、替换皮肤一次，逐局复核浏览器终态和事件序列。默认路线在四个独立模拟中逐 tick 对照。仅改 spec 的 Frost Watch 单页在 15.79 ms 编译，含两次浏览器对照共 1638.72 ms。同 tick 主角、骨怪、Boss 与街景样式及画面哈希变化，stateSha 完全相同。单改横移速度后，相同输入产生不同位置和 stateSha。 |
| 5–6 画幅与六类物件 | 正交 52°、街宽 9 m、两侧各 2.5 m，领队脚底距底 32%。角色中立网格实测 1.75 / 1.6625 / 6.30 m，Boss 展宽 4.86 m。实片关键帧可见持枪小队、数字门、独立武器标记、白骨群、多臂 Boss 和失败 CTA。Boss 入场时血条移至下沿，避免遮住眼部。四画幅按原生相机构图。 |
| 7 教学与全循环 | 7 站含 2 个武器节点，上限 30 人。Boss 第 1500 tick 进场，第 1849 tick 从 3010 HP 打到阈值 3000，第 1885 tick 回至 8200 并变异，第 2029 tick 团灭，第 2101 tick 出 CTA，间隔 72 tick。默认局 35.017 s，较 38 s 校准参考短 2.983 s，落在 30–45 s 范围。 |
| 8 前排散架与后排补位 | 第 721 tick 前排 28 号倒地，至 733 tick 后排 37 号沿世界 +Z 进 0.78 m，距原倒地点 0.665 m。默认轨迹压境可见普通活骷髅峰值 48。 |
| 9–10 防线、围攻与追击 | 默认及贴边路线实测最大越线量 0 m。贴边路线记录到正面与斜侧扣血。在同一状态左右分叉，左翼、中路、右翼的存活 ID 均随领队横移而转向，并继续前进。 |

默认及两条轻微走位的合成路线均团灭。独立真人实玩样本数为 0，实际玩家的团灭率、主观手感与审美签收待验。广告桥已测静态单页契约和宿主替身的 ready、viewability、音量与 CTA 分支；本轮未配置正式商店 URL，MRAID 跳转地址由上线配置注入。直投 SDK 容器和手机触控尚未取得独立验收。

## 同源成片与吞吐

| 原生画幅 | 首次 / 重跑渲染 | 解码帧一致 | 视频 bps | LUFS | 双片 QA / 完整命令 |
|---|---:|---:|---:|---:|---:|
| 1080×1350 | 7.767 / 7.746 s | 1800 / 1800 | 10,822,862 | -16.15 | 14.652 / 30.188 s |
| 1080×1920 | 10.008 / 10.155 s | 1800 / 1800 | 10,822,862 | -16.15 | 20.480 / 40.666 s |

两条片分别从同一 HTML、seed 7001 和全新 Chromium profile 生成。源局走到 2161 tick。按同一剪辑表从 4 个区间选出 1800 帧，每输出帧对应一个原速模拟步，音频每帧对应 800 个立体声采样。被剪去的成长间隙仍执行模拟。两条片均含七个节点、回血变异、团灭和 CTA。视频、音频及容器时长均为 30.000 s。

渲染时间包括浏览器、虚拟时钟抓帧、硬编、离线音轨合成、AAC、封装和清理。QA 分别解码两个独立文件，另计耗时。主耗时是原生分辨率的抓帧和传输：9:16 首轮画面流水线约 9.535 s，其中 GPU 读回累计 3.246 s，帧打包累计 2.922 s。并发阶段会重叠，各项不能简单相加。旧串行 9:16 实测 19.249 s，超过 15 s 门槛；最终版本使用 GPU NV12、PBO 批读、无损差分传输及受限预取，让硬编和声音处理重叠。H.264 使用 h264_videotoolbox 并禁用软件回退，AAC 使用 aac_at。两次解码无黑帧及连续 ≥0.5 s 冻结，色彩/画幅/连续 PTS 和 60 fps 均已核对。

## 自检与复现

离线运行同时验证 ffmpeg/ffprobe 文件 SHA、真实 VideoToolbox 编码与三个实际数据包、Ignis 版本、agy 能力、工具路径与路由器监听状态。另一路 1080×1920@60 硬编持续运行时，安装后连续 5 次离线外墙为 **234.03, 233.42, 216.93, 215.47, 217.44 ms**。3 次在线外墙为 **885.31, 921.7, 2147.51 ms**，其中实时 limits 为 **831, 863, 2089 ms**。8 次退出码均为 0。首次激活安装候选用了 440.02 ms，校验同一 inode 后原子安装。先前直接替换新可执行文件出现过首调超限，安装开销单列。为覆盖新可执行文件首次启动和并行负载，自检改动超过最初估计的约 10 行，增加了安装时验证和按工具并行的硬编探针。运行时全部重新探测。此处的稳定性结论限于实测样本。

从仓库根目录运行。两份生成的 HTML 在 `examples/<示例>/dist/index.html`，成片与全部机检收据在 `renders/`，GitHub 同步源码、示例配置及本报告。资产编译所需本机源文件位于上文历史目录的 `assets/k2/`。

~~~sh
npm ci
python3 packages/preflight/install.py
python3 packages/preflight/measure.py
k2-asset-pack "$K2_SOURCE/hero.glb" packages/asset-pack/dist/hero.glb
k2-asset-pack "$K2_SOURCE/survivor.glb" packages/asset-pack/dist/survivor.glb --tris 2000
node packages/asset-pack/scene-kit.mjs
npm run build
node packages/playable-verify/measure.mjs examples/006-rift-alley-rescue examples/k2-007p01
node packages/playable-verify/006-cross-runtime.mjs
node packages/playable-verify/006-acceptance.mjs
node packages/playable-verify/007-acceptance.mjs
node packages/playable-verify/takeover.mjs
node packages/playable-verify/variant.mjs
video-studio render examples/k2-007p01/dist/index.html renders/k2-007p01-4x5.mp4 --seed 7001 --rig 4:5 --edl packages/video-studio/edits/k2-007p01-30s.json --repeat
video-studio render examples/k2-007p01/dist/index.html renders/k2-007p01-9x16.mp4 --seed 7001 --rig 9:16 --edl packages/video-studio/edits/k2-007p01-30s.json --repeat
~~~

## 验收 JSON 摘要

纯 Node 验证器直接运行规则，浏览器端经 file URL 和继承的 CDP 管道通信，全程使用本地文件。改造基线为 `3a7b37834106bb18a09746fd7ea0bb0b2f48249b`。下列哈希可反查本地收据与成片。

~~~json
{
  "historical006ZipSha256": "08b70208d289247554ce55e853dffff2a9a376c4b0db187bffea5f8f806760f9",
  "sizes": {
    "runtimeMinifiedBytes": 38817,
    "runtimeGzipBytes": 17681,
    "physicsSourceBytes": 2888,
    "foleySourceBytes": 5892
  },
  "preflight": [
    {
      "mode": "offline",
      "local_ms": 220.5,
      "live_ms": null,
      "wall_ms": 234.03,
      "exit": 0
    },
    {
      "mode": "offline",
      "local_ms": 222.1,
      "live_ms": null,
      "wall_ms": 233.42,
      "exit": 0
    },
    {
      "mode": "offline",
      "local_ms": 206.8,
      "live_ms": null,
      "wall_ms": 216.93,
      "exit": 0
    },
    {
      "mode": "offline",
      "local_ms": 205.8,
      "live_ms": null,
      "wall_ms": 215.47,
      "exit": 0
    },
    {
      "mode": "offline",
      "local_ms": 207.7,
      "live_ms": null,
      "wall_ms": 217.44,
      "exit": 0
    },
    {
      "mode": "online",
      "local_ms": 206.0,
      "live_ms": 831,
      "wall_ms": 885.31,
      "exit": 0
    },
    {
      "mode": "online",
      "local_ms": 217.7,
      "live_ms": 863,
      "wall_ms": 921.7,
      "exit": 0
    },
    {
      "mode": "online",
      "local_ms": 215.4,
      "live_ms": 2089,
      "wall_ms": 2147.51,
      "exit": 0
    }
  ],
  "assets": {
    "hero": {
      "source": "hero.glb",
      "source_sha256": "997a6027266ba1fc5ec71d61007cc9e08473a3a4535d264e8fded1927561472f",
      "source_bytes": 1246672,
      "source_tris": 2973,
      "bytes": 145604,
      "sha256": "b7978d247df993baee77a109b0e4fd0b866c4acc9a5a24abb3b4c2c05b042e58",
      "max_bytes": 149999,
      "max_tris": 3000,
      "tris": 2973,
      "joints": 56,
      "clips": [
        "idle",
        "run"
      ],
      "height_m": 1.75,
      "yaw_degrees": 0,
      "facing_method": "toe/shin PCA",
      "source_foot": [
        0.0,
        0.011960780248045921,
        -2.1159648895263672e-05
      ],
      "origin": "feet",
      "material_images": 1,
      "ok": true
    },
    "survivor": {
      "source": "survivor.glb",
      "source_sha256": "99d852d24a8520440306b5563520cf43a55f7067d7d26548ee0a460a3d6a09f6",
      "source_bytes": 4347124,
      "source_tris": 14854,
      "bytes": 89776,
      "sha256": "d6028b208201aaffdf8a14acdfa62e00f1236c7f8d082c0fcf053d91460be92c",
      "max_bytes": 149999,
      "max_tris": 2000,
      "tris": 1999,
      "joints": 7,
      "clips": [
        "idle",
        "run"
      ],
      "height_m": 1.75,
      "yaw_degrees": 0,
      "facing_method": "toe/shin PCA",
      "source_foot": [
        0.0,
        -0.003534233197569847,
        0.0419730469584465
      ],
      "origin": "feet",
      "material_images": 1,
      "ok": true
    }
  },
  "games": [
    {
      "ok": true,
      "project": "006-rift-alley-rescue",
      "seed": 6006,
      "gates": {
        "replay": true,
        "frustum": true,
        "fuzzAndEdges": true,
        "gameplay": true,
        "bundle": true,
        "offlineBudget": true
      },
      "metrics": {
        "TTFA": 0.016666666666666666,
        "TTFR": 0.05,
        "first_hit_s": 0.05,
        "full_arc_s": 1.5833333333333333,
        "cta_s": 78.11666666666666
      },
      "bundle": {
        "bytes": 367682,
        "localOnly": true,
        "singlePage": true,
        "sdk": true
      },
      "rigSamples": [
        {
          "w": 1080,
          "h": 1920,
          "samples": 157,
          "outside": 0,
          "occluded": 0,
          "hudOverlaps": 0,
          "first": null
        },
        {
          "w": 1080,
          "h": 1350,
          "samples": 157,
          "outside": 0,
          "occluded": 0,
          "hudOverlaps": 0,
          "first": null
        },
        {
          "w": 1080,
          "h": 1080,
          "samples": 157,
          "outside": 0,
          "occluded": 0,
          "hudOverlaps": 0,
          "first": null
        },
        {
          "w": 1920,
          "h": 1080,
          "samples": 157,
          "outside": 0,
          "occluded": 0,
          "hudOverlaps": 0,
          "first": null
        }
      ],
      "replay": {
        "inputSha": "3c5f56d60a52343a1ef9ac4278a83bd9e8e4357d5bedf3e14484b6775d7c6623",
        "ticks": 4687,
        "anchors": 60,
        "checkpointsSha": "a77696e23a50a1163ba9f7ef325835bcbf652842e4d4dc0ac9e2bd5cd1ba8cc0",
        "stateSha": [
          "0904d009087d64ca2a47d88781088ec97db508e8ebe890892d34be412b794fa6",
          "0904d009087d64ca2a47d88781088ec97db508e8ebe890892d34be412b794fa6",
          "0904d009087d64ca2a47d88781088ec97db508e8ebe890892d34be412b794fa6",
          "0904d009087d64ca2a47d88781088ec97db508e8ebe890892d34be412b794fa6"
        ],
        "eventsSha": "8e5bdf93142d1e668752fb33f619b8887de598d0d8ce7576ce2e3d0ebeb017db",
        "fullTraceSha": "650d1a2c397e2ae56f3382b81d43c709eb023c2abd83cd2240ebe0779a4d06a1"
      },
      "eventCounts": {
        "swing": 1,
        "wall-hit": 20,
        "wall-break": 12,
        "pickup": 72,
        "full-arc": 1,
        "enemy-down": 6,
        "escort": 3,
        "upgrade": 4,
        "deposit": 3,
        "rescue": 3,
        "cta": 1
      },
      "elapsed_ms": 699.5,
      "external_ms": 739.93,
      "exit": 0,
      "htmlSHA256": "4004a9e1ebe941e4031a33b0de0378d7acf27f2b46dbfff9666ed81235272664",
      "browserGpu": "ANGLE (Apple, ANGLE Metal Renderer: Apple M1 Pro, Unspecified Version)",
      "browserFrame": {
        "samples": 4747,
        "p50_ms": 0.7999999970197678,
        "p99_ms": 1.7000000029802322,
        "max_ms": 3.5999999940395355,
        "method": "Metal WebGL2 stepFixed + synchronous 1-pixel fence, 1080x1920, includes simulation, GPU completion and diagnostic readback"
      },
      "maxDrawCalls": 16,
      "nodeMatchesBrowser": true
    },
    {
      "ok": true,
      "project": "k2-007p01",
      "seed": 7001,
      "gates": {
        "replay": true,
        "frustum": true,
        "fuzzAndEdges": true,
        "gameplay": true,
        "bundle": true,
        "offlineBudget": true
      },
      "metrics": {
        "TTFA": 0.016666666666666666,
        "TTFR": 0.016666666666666666,
        "first_hit_s": 0.016666666666666666,
        "full_arc_s": null,
        "cta_s": 35.016666666666666
      },
      "bundle": {
        "bytes": 48117,
        "localOnly": true,
        "singlePage": true,
        "sdk": true
      },
      "rigSamples": [
        {
          "w": 1080,
          "h": 1920,
          "samples": 1045,
          "outside": 0,
          "occluded": 0,
          "hudOverlaps": 0,
          "first": null
        },
        {
          "w": 1080,
          "h": 1350,
          "samples": 1045,
          "outside": 0,
          "occluded": 0,
          "hudOverlaps": 0,
          "first": null
        },
        {
          "w": 1080,
          "h": 1080,
          "samples": 1045,
          "outside": 0,
          "occluded": 0,
          "hudOverlaps": 0,
          "first": null
        },
        {
          "w": 1920,
          "h": 1080,
          "samples": 1045,
          "outside": 0,
          "occluded": 0,
          "hudOverlaps": 0,
          "first": null
        }
      ],
      "replay": {
        "inputSha": "ecb5deb1e1ebeaa7c123d109af019c09aa8ee6e8ad1bd482461bdbd8b24ee393",
        "ticks": 2101,
        "anchors": 26,
        "checkpointsSha": "400e46c755da1c49f9624601f29760642e50540d1ac3b394055a41bf96ac5ec8",
        "stateSha": [
          "8e79affc0e78909eb16bf6503aa0dc438449c34858e3712efe1f5864fb878e34",
          "8e79affc0e78909eb16bf6503aa0dc438449c34858e3712efe1f5864fb878e34",
          "8e79affc0e78909eb16bf6503aa0dc438449c34858e3712efe1f5864fb878e34",
          "8e79affc0e78909eb16bf6503aa0dc438449c34858e3712efe1f5864fb878e34"
        ],
        "eventsSha": "6762664a56aacde9f6fb7a8c3b76a0ce5f322fabf6218c14e7ec4dc16a4fd19c",
        "fullTraceSha": "bacfb93715058463a30c81f29d38ec0431798cd7f98e8abd0f7d19dec8c8ce66"
      },
      "eventCounts": {
        "shot": 1837,
        "hit": 1880,
        "enemy-down": 262,
        "node": 7,
        "boss-enter": 1,
        "boss-recover": 1,
        "boss-mutated": 1,
        "boss-swing": 3,
        "hurt": 30,
        "hero-down": 30,
        "wipe": 1,
        "cta": 1
      },
      "elapsed_ms": 317.48,
      "external_ms": 355.44,
      "exit": 0,
      "htmlSHA256": "3282ed5766cdf6bfec24aa7505ce0ca0c11ca7b072b51dc3884a0b3da73cc16b",
      "browserGpu": "ANGLE (Apple, ANGLE Metal Renderer: Apple M1 Pro, Unspecified Version)",
      "browserFrame": {
        "samples": 2161,
        "p50_ms": 0.8999999910593033,
        "p99_ms": 1.8999999910593033,
        "max_ms": 4.600000008940697,
        "method": "Metal WebGL2 stepFixed + synchronous 1-pixel fence, 1080x1920, includes simulation, GPU completion and diagnostic readback"
      },
      "maxDrawCalls": 14,
      "nodeMatchesBrowser": true
    }
  ],
  "crossRuntime006": {
    "ok": true,
    "seed": 6006,
    "checkedTicks": 4747,
    "firstMismatch": null,
    "ctaAt": 4687,
    "inputSha": "adefe3f546a2962b1ac346e1905ba0e2e526b3f00dda5dd29693365fd41b90bb",
    "nodeSha": "dafb85cd9f82ea1dfa9a791623b13c9cd75b713019a53fc1b24c8a8d7ed52da4",
    "browserSha": "dafb85cd9f82ea1dfa9a791623b13c9cd75b713019a53fc1b24c8a8d7ed52da4"
  },
  "acceptance006": {
    "opening": true,
    "sealed": true,
    "neutral": true,
    "chain": true,
    "economy": true
  },
  "acceptance007": {
    "opening": true,
    "models": true,
    "camera": true,
    "horde": true,
    "pressure": true,
    "containment": true,
    "pursuit": true,
    "ending": true
  },
  "specOnlyVariant": {
    "bytes": 48131,
    "buildMs": 15.79,
    "withBrowserCheckMs": 1638.72,
    "appearanceOnly": {
      "sameState": true,
      "stateSha": [
        "3d573b8b9a40b1add9d329d307c24317c2bcbd9122103d0518e320e162da6fb0",
        "3d573b8b9a40b1add9d329d307c24317c2bcbd9122103d0518e320e162da6fb0"
      ],
      "differentFrames": true,
      "pngSha": [
        "5defdb09d79f7245b2e4cf26776200aa9b3ac9de2f5ddebd997e5fe6ccf662ae",
        "31b4363dafbe696dc8535b61455ec2a53e12f1d3cfe4b5b01c49805ef6f72cbf"
      ]
    },
    "tuning": {
      "changed": "rules.strafe",
      "endX": [
        1.0236220472440938,
        0.7677165354330706
      ],
      "differentState": true
    }
  },
  "fullSourceWav": {
    "hashes": [
      {
        "ms": 295,
        "bytes": 6915244,
        "sha256": "beb4007d1fb22854c9d76e63d158c6d79ebd71f240c1012558f63e09ecd0855e"
      },
      {
        "ms": 299,
        "bytes": 6915244,
        "sha256": "beb4007d1fb22854c9d76e63d158c6d79ebd71f240c1012558f63e09ecd0855e"
      }
    ],
    "identical": true
  },
  "video": {
    "4x5": {
      "inputHTML": "3282ed5766cdf6bfec24aa7505ce0ca0c11ca7b072b51dc3884a0b3da73cc16b",
      "masterSHA": "7b1f2eef8b2bac476ef23d8947ce0913404831298bff3123d81c9fefe4d291d9",
      "seconds": [
        7.767,
        7.746
      ],
      "checks": {
        "format": {
          "pass": true,
          "codec": "h264",
          "width": 1080,
          "height": 1350,
          "sar": "1:1",
          "rotation": 0
        },
        "cadence": {
          "pass": true,
          "rate": "60/1",
          "duration_s": 30,
          "decoded": 1800,
          "consecutive_pts": true
        },
        "bitrate": {
          "pass": true,
          "video_bps": 10822862
        },
        "picture": {
          "pass": true,
          "black_intervals": [],
          "freeze_events": [],
          "black_min_frames": 1,
          "freeze_min_s": 0.5
        },
        "audio": {
          "pass": true,
          "codec": "aac",
          "rate": 48000,
          "channels": 2,
          "lufs": -16.15,
          "duration_s": 30
        }
      },
      "decodedReplay": {
        "pass": true,
        "frames": 1800,
        "equal": 1800,
        "first_different_frame": null,
        "frames_sha256": [
          "4c2f4ed04bf34ed933537ac9961311b7bb81d2ae74ae5466488504db77e660d2",
          "4c2f4ed04bf34ed933537ac9961311b7bb81d2ae74ae5466488504db77e660d2"
        ]
      },
      "pcmSHA": "a434113a0deb719be1c935e08b5e52933a7f4497b62809900a545b5ea2238706",
      "pcmReplayEqual": true,
      "qaSeconds": 14.652,
      "twoRunsWithQASeconds": 30.188,
      "profileFirstRun": {
        "gpuReadMs": 2566,
        "packMs": 2048,
        "cdpBatchLatencySumMs": 14820,
        "decodeMs": 454,
        "ffmpegPipeMs": 4451,
        "simMs": 247,
        "transportBytes": 260842108,
        "startupMs": 311,
        "pictureMs": 7322,
        "offlineAudioLaneMs": 3656,
        "finalMuxAndJoinMs": 88
      }
    },
    "9x16": {
      "inputHTML": "3282ed5766cdf6bfec24aa7505ce0ca0c11ca7b072b51dc3884a0b3da73cc16b",
      "masterSHA": "2c428638d58ae50103cec2afa6d761c82a29f049b0d0bf9bdca66580485fe346",
      "seconds": [
        10.008,
        10.155
      ],
      "checks": {
        "format": {
          "pass": true,
          "codec": "h264",
          "width": 1080,
          "height": 1920,
          "sar": "1:1",
          "rotation": 0
        },
        "cadence": {
          "pass": true,
          "rate": "60/1",
          "duration_s": 30,
          "decoded": 1800,
          "consecutive_pts": true
        },
        "bitrate": {
          "pass": true,
          "video_bps": 10822862
        },
        "picture": {
          "pass": true,
          "black_intervals": [],
          "freeze_events": [],
          "black_min_frames": 1,
          "freeze_min_s": 0.5
        },
        "audio": {
          "pass": true,
          "codec": "aac",
          "rate": 48000,
          "channels": 2,
          "lufs": -16.15,
          "duration_s": 30
        }
      },
      "decodedReplay": {
        "pass": true,
        "frames": 1800,
        "equal": 1800,
        "first_different_frame": null,
        "frames_sha256": [
          "4f097c1dcb280b1ea3c7775a571b0da710a3a8ce038239aa46456d42c2fc44bd",
          "4f097c1dcb280b1ea3c7775a571b0da710a3a8ce038239aa46456d42c2fc44bd"
        ]
      },
      "pcmSHA": "a434113a0deb719be1c935e08b5e52933a7f4497b62809900a545b5ea2238706",
      "pcmReplayEqual": true,
      "qaSeconds": 20.48,
      "twoRunsWithQASeconds": 40.666,
      "profileFirstRun": {
        "gpuReadMs": 3246,
        "packMs": 2922,
        "cdpBatchLatencySumMs": 18982,
        "decodeMs": 569,
        "ffmpegPipeMs": 5760,
        "simMs": 246,
        "transportBytes": 337804628,
        "startupMs": 333,
        "pictureMs": 9535,
        "offlineAudioLaneMs": 3756,
        "finalMuxAndJoinMs": 82
      }
    }
  }
}
~~~
