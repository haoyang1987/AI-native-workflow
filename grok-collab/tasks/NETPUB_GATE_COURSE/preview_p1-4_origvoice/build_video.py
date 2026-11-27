#!/usr/bin/env python3
"""Build original-voice preview video for NETPUB first 4 slides."""
from __future__ import annotations

import subprocess
from pathlib import Path

ROOT = Path("/workspace/tasks/NETPUB_GATE_COURSE/preview_p1-4_origvoice")
FONTDIR = Path("/home/box/.local/share/fonts/netpub-tencent")
OUT_DIR = ROOT / "output"
WORK = ROOT / "build"
OUT_DIR.mkdir(exist_ok=True)
WORK.mkdir(exist_ok=True)

# Exact source audio durations from ffprobe
DUR = {
    1: 92.736000,
    2: 128.661333,
    3: 98.112000,
    4: 71.402667,
}

# Global offset for each page in the concatenated timeline
OFFSET = {
    1: 0.0,
    2: DUR[1],
    3: DUR[1] + DUR[2],
    4: DUR[1] + DUR[2] + DUR[3],
}

# Cues are local to each audio file: (start, end, text_with_optional_\N)
# Times snapped to silencedetect pauses; wording follows the recording
# with light punctuation and stutter cleanup for on-screen readability.

CUES = {
    1: [
        (0.901, 6.195, "今天这节课我们来聊一个\n网络出版内容审核中的重点和难点。"),
        (6.571, 10.861, "游戏研发运营最关心的商业化问题之一，"),
        (11.188, 12.642, "抽卡概率与涉赌的边界，"),
        (13.052, 17.303, "也就是我们在审核游戏内容中\n常提到的博几率问题。"),
        (18.145, 23.852, "这个问题之所以难，是因为它不像\n暴力、色情那样有直观的判断标准。"),
        (24.585, 28.386, "抽卡概率多少算正常，到什么程度就构成涉赌。"),
        (28.980, 31.621, "法律法规规定的红线在哪里？"),
        (32.056, 34.686, "实际审核中的尺度又该如何把握。"),
        (35.199, 38.542, "这些都是我们在游戏审查出版中\n最容易遇到，也最容易产生争议的环节。"),
        (38.892, 47.051, "接下来我会结合棋牌游戏、宝箱玩法、\n道具强化等常见场景，"),
        (47.469, 49.434, "通过实际案例逐一拆解。"),
        (50.300, 51.462, "那先来看一下背景。"),
        (52.280, 57.697, "当前各类免费网络游戏中，通过形式多样的\n抽奖机制引导玩家消费，已成为一种普遍的营销模式。"),
        (58.015, 62.397, "而我国的游戏审查政策，\n对随机抽取奖励的情形，"),
        (62.731, 66.731, "有非常明确的规定。"),
        (67.382, 71.306, "根据《移动游戏内容规范》2016年版第十条："),
        (71.908, 78.184, "移动游戏不得在未明示具体规则的情况下，"),
        (78.525, 83.726, "以随机抽取等偶然方式诱导用户直接或间接\n投入法定货币获取游戏产品或服务。"),
        (84.387, 92.048, "那这也意味着，在网络游戏中，任何具有收费\n抽奖性质的功能，原则上都是不被允许的。"),
    ],
    2: [
        (1.613, 4.472, "那接下来，为什么我们先讲棋牌类呢？"),
        (5.033, 8.987, "因为我们对赌博的定义\n正是从棋牌游戏开始的。"),
        (9.690, 11.421, "那到底什么是赌博？"),
        (11.946, 17.417, "这个定义源于2007年1月公安部、信息产业部、\n文化部、原新闻出版总署联合发布的"),
        (17.878, 22.831, "《关于规范网络游戏经营秩序\n查禁利用网络游戏赌博的通知》。"),
        (23.188, 25.496, "公通字〔2007〕3号。"),
        (25.981, 33.375, "这份通知明确给出了判断赌博的三条基本标准。"),
        (34.207, 35.510, "第一，不能回流。"),
        (36.153, 40.584, "第二，禁止利用抽头、抽水等方式盈利，"),
        (40.929, 46.169, "不得收取或以虚拟货币等方式\n变相收取与游戏输赢相关的佣金。"),
        (46.727, 48.032, "第三，必须设有上限。"),
        (48.596, 55.814, "所以，棋牌类游戏首先不能违反有关赌博的法律法规，\n其次要遵守这几条标准。"),
        (56.137, 58.457, "我们重点看第一条：不能回流。"),
        (58.942, 62.362, "它的核心就是一句话：回流资产不能转移。"),
        (62.874, 68.990, "也就是说，除了人民币充值进来是可以的，\n其余资产只能进不能出。"),
        (69.471, 75.325, "玩家可以用人民币换游戏币、买道具，\n但游戏里的东西一旦变成奖励，"),
        (75.690, 78.342, "就不能再以任何方式换回人民币。"),
        (79.079, 80.487, "这里要特别注意，"),
        (80.908, 84.175, "“不能出”不只是指直接退现金，"),
        (84.590, 86.817, "任何以人民币方式变相回流都是不允许的。"),
        (87.202, 90.216, "比如通过实物搞活动，把游戏内的资产、\n积分换成实物奖励，"),
        (90.778, 93.714, "本质上也是变相兑现，这同样在禁止之列。"),
        (94.231, 96.223, "还有第二种更隐蔽的情况。"),
        (96.629, 100.680, "有的游戏公司本身并没有在游戏里设置回流，"),
        (101.289, 108.874, "但却通过第三方在自己的游戏大厅里完成了回流。"),
        (109.336, 111.620, "比如玩家之间私下交易，由第三方收购变现。"),
        (112.196, 113.890, "那请大家记住，"),
        (114.609, 118.761, "不要以为不是我在游戏里设的，就没有责任。"),
        (119.203, 122.255, "出现这类问题，游戏厂商同样有责任。"),
    ],
    3: [
        (0.477, 3.162, "前面我们讲了游戏币不能回流。"),
        (3.645, 6.620, "接下来看第二条，禁止抽头、抽水。"),
        (7.335, 10.962, "先要明确一点，棋牌游戏是可以收取服务费的，\n关键在怎么收。"),
        (11.435, 16.383, "举个例子，咱们四个人组成一个房间打麻将，\n怎么收服务费呢？"),
        (16.814, 20.838, "可以是谁进房间都交100金币，\n也可以是开房间的人交400金币。"),
        (21.330, 24.574, "那这里收100金币和收1万金币都是可以的。"),
        (25.273, 29.194, "多少金额不重要，但有一条硬性要求：必须是固定值。"),
        (29.825, 31.348, "什么是绝对不行的呢？"),
        (31.784, 33.358, "有两种情况。"),
        (33.759, 39.774, "第一种，根据打麻将的输赢结果，\n向赢钱的人收取一定比例的服务费。"),
        (40.488, 45.474, "这种是抽水，这种是绝对不可以的。"),
        (46.822, 49.451, "第二种，根据每个人持有资产的数量，"),
        (50.150, 53.081, "按一定比例来收取服务费。"),
        (53.415, 55.230, "这种是抽头，同样是不可以的。"),
        (55.775, 58.415, "一个抽水，一个抽头，两种都不允许。"),
        (59.183, 62.437, "我们只认一条：只能收取固定服务费。"),
        (63.045, 66.297, "那这个道理其实和社会上的棋牌室是一样的。"),
        (67.115, 70.618, "我们去棋牌室打麻将，每个房间都是固定租金，按房间收，"),
        (71.184, 75.252, "而不可能根据玩牌这些人的输赢来收服务费。"),
        (75.742, 80.405, "那线上的棋牌游戏同样如此。"),
        (80.989, 83.426, "那回到我们PPT上这个例子。"),
        (84.309, 87.404, "那上面这张图其实收的就是固定服务费。"),
        (87.823, 90.981, "那这种情况是可以的。"),
        (91.278, 97.144, "下面这张图我们能看到，这个就是系统抽水，\n是属于违规的。"),
    ],
    4: [
        (0.759, 3.393, "关于棋牌游戏中的投入上限，"),
        (4.110, 8.911, "跟棋牌游戏密切相关的一个规定，\n就是有封顶、投入上限。"),
        (9.629, 14.104, "就是每局不管打什么牌，投入金额必须有一个上限。"),
        (14.847, 18.877, "呃，包括炸金花，上限多少都是可以的，"),
        (19.229, 21.947, "但必须要有一个可以计算出的上限。"),
        (22.426, 26.192, "换句话说，下注金额或下注总额有上限。"),
        (26.624, 31.093, "这也就是后来为什么游戏博几率玩法限制50次的原因。"),
        (31.630, 36.231, "至于为什么是50次，我们可能会认为这个限制是比较高的。"),
        (36.672, 40.874, "那这里呢，其实是根据总局审查专家反馈的一个标准尺度。"),
        (41.337, 43.737, "那他们认定是根据市场反馈，"),
        (44.051, 47.691, "50次基本可以达到既限制过度消费，"),
        (48.036, 51.722, "又能保证基本娱乐、厂商基本收益的需求。"),
        (52.222, 56.071, "呃，屏幕上的图是以斗牛为例，"),
        (56.362, 62.140, "每一局游戏对于玩家的下注次数以及每次下注额\n做出了明确的数量限制。"),
        (62.457, 68.070, "所以每场游戏带入的金币数以及总的输赢额度都是有上限的，"),
        (68.493, 70.341, "那这个呢就是符合规定的。"),
    ],
}


def srt_ts(t: float) -> str:
    t = max(0.0, t)
    h = int(t // 3600)
    m = int((t % 3600) // 60)
    s = int(t % 60)
    ms = int(round((t - int(t)) * 1000))
    if ms == 1000:
        s += 1
        ms = 0
        if s == 60:
            m += 1
            s = 0
            if m == 60:
                h += 1
                m = 0
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def vtt_ts(t: float) -> str:
    return srt_ts(t).replace(",", ".")


def ass_ts(t: float) -> str:
    t = max(0.0, t)
    h = int(t // 3600)
    m = int((t % 3600) // 60)
    s = t % 60
    return f"{h:d}:{m:02d}:{s:05.2f}"


def ass_escape(text: str) -> str:
    text = text.replace("{", "\\{").replace("}", "\\}")
    return text.replace("\n", r"\N")


ASS_HEADER = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 0
ScaledBorderAndShadow: yes
YCbCr Matrix: TV.709

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,TencentSans W7,56,&H00FFFFFF,&H000000FF,&H00101010,&H64000000,0,0,0,0,100,100,0,0,1,5.0,1.6,2,70,70,18,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def write_ass(path: Path, cues: list[tuple[float, float, str]], offset: float = 0.0):
    lines = [ASS_HEADER]
    for s, e, text in cues:
        lines.append(
            f"Dialogue: 0,{ass_ts(s+offset)},{ass_ts(e+offset)},Default,,0,0,0,,{ass_escape(text)}\n"
        )
    path.write_text("".join(lines), encoding="utf-8")


def write_srt(path: Path, all_cues: list[tuple[float, float, str]]):
    chunks = []
    for i, (s, e, text) in enumerate(all_cues, 1):
        chunks.append(f"{i}\n{srt_ts(s)} --> {srt_ts(e)}\n{text}\n")
    path.write_text("\n".join(chunks) + "\n", encoding="utf-8")


def write_vtt(path: Path, all_cues: list[tuple[float, float, str]]):
    chunks = ["WEBVTT\n"]
    for i, (s, e, text) in enumerate(all_cues, 1):
        chunks.append(f"{i}\n{vtt_ts(s)} --> {vtt_ts(e)}\n{text}\n")
    path.write_text("\n".join(chunks) + "\n", encoding="utf-8")


def main():
    # Validate cues
    for p, cues in CUES.items():
        d = DUR[p]
        prev = 0.0
        for s, e, text in cues:
            assert 0 <= s < e, (p, s, e, text)
            assert e <= d + 0.05, (p, e, d, text)
            assert s >= prev - 1e-6, (p, s, prev, text)
            prev = e
            # line length check
            for line in text.split("\n"):
                # rough: 26 han chars max
                n = sum(2 if ord(ch) > 127 else 1 for ch in line)
                if n > 44:
                    print("WARN long line page", p, n, line)

    # Per-page ASS (local times) and global SRT/VTT/ASS
    global_cues = []
    for p in (1, 2, 3, 4):
        write_ass(WORK / f"page{p}.ass", CUES[p], 0.0)
        for s, e, text in CUES[p]:
            global_cues.append((s + OFFSET[p], e + OFFSET[p], text))
    write_ass(OUT_DIR / "网络出版物内容把关要点_前4页原声示例.ass", global_cues, 0.0)
    write_srt(OUT_DIR / "网络出版物内容把关要点_前4页原声示例.srt", global_cues)
    write_vtt(OUT_DIR / "网络出版物内容把关要点_前4页原声示例.vtt", global_cues)

    # Plain text scripts
    lines = ["# 前4页原声口播字幕定稿（跟嘴，非课件照抄）", ""]
    titles = {
        1: "第1页 封面：网络出版物内容审查要点—博击率问题",
        2: "第2页 棋牌游戏：虚拟资产转移与游戏币回流",
        3: "第3页 棋牌游戏：系统抽水判定标准",
        4: "第4页 棋牌游戏：投入上限与封顶机制",
    }
    for p in (1, 2, 3, 4):
        lines.append(f"## {titles[p]}")
        lines.append(f"音频时长：{DUR[p]:.3f}s")
        lines.append("")
        for s, e, text in CUES[p]:
            lines.append(f"{srt_ts(s)} --> {srt_ts(e)}")
            lines.append(text)
            lines.append("")
    (OUT_DIR / "网络出版物内容把关要点_前4页原声字幕.txt").write_text("\n".join(lines), encoding="utf-8")

    # Encode each page, then concat
    segs = []
    for p in (1, 2, 3, 4):
        slide = ROOT / "slides_png" / f"slide-{p}.png"  # 3840x2160
        audio = ROOT / f"audio_att{p}.m4a"
        ass = WORK / f"page{p}.ass"
        seg = WORK / f"page{p}.mp4"
        # fontconfig
        vf = (
            f"scale=1920:1080:flags=lanczos,"
            f"subtitles={ass.as_posix()}:fontsdir={FONTDIR.as_posix()}:"
            f"charenc=UTF-8,"
            f"format=yuv420p"
        )
        cmd = [
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "warning",
            "-loop", "1", "-framerate", "30", "-i", str(slide),
            "-i", str(audio),
            "-vf", vf,
            "-c:v", "libx264", "-profile:v", "high", "-level:v", "4.1",
            "-pix_fmt", "yuv420p", "-r", "30",
            "-tune", "stillimage", "-preset", "slow", "-crf", "18",
            "-c:a", "aac", "-b:a", "160k", "-ac", "2", "-ar", "48000",
            "-t", f"{DUR[p]:.6f}",
            "-movflags", "+faststart",
            str(seg),
        ]
        print("ENC page", p, flush=True)
        subprocess.check_call(cmd)
        segs.append(seg)

    lst = WORK / "concat.txt"
    lst.write_text("".join(f"file '{s.as_posix()}'\n" for s in segs), encoding="utf-8")
    final = OUT_DIR / "网络出版物内容把关要点_前4页原声示例.mp4"
    # try stream copy first
    cmd = [
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "warning",
        "-f", "concat", "-safe", "0", "-i", str(lst),
        "-c", "copy", "-movflags", "+faststart",
        str(final),
    ]
    print("CONCAT", flush=True)
    subprocess.check_call(cmd)
    print("wrote", final, final.stat().st_size)


if __name__ == "__main__":
    main()
