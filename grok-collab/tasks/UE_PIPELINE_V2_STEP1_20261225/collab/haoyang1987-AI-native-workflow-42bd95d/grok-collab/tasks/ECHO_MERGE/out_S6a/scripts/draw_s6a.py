from __future__ import annotations

from pathlib import Path
from typing import Iterable

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
SHOTS = ROOT / "shots"
FONT_PATH = Path(r"C:\Windows\Fonts\msyh.ttc")

CANVAS = "#f4f6fb"
INK = "#182238"
MUTED = "#71809a"
LINE = "#e5eaf3"
SURFACE = "#ffffff"
BLUE = "#526df6"
PURPLE = "#7457e8"
GREEN = "#0e9f6e"
DANGER = "#c44f5f"
ORANGE = "#b87925"
SOFT_BLUE = "#eef1ff"
SOFT_GREEN = "#ecfbf5"
SOFT_RED = "#fff2f3"
SOFT_ORANGE = "#fff6e7"
KEYBOARD = "#d8dde7"
KEYBOARD_LINE = "#b9c2d1"


_FONT_CACHE: dict[tuple[int, bool], ImageFont.FreeTypeFont] = {}


def fnt(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    key = (size, bold)
    if key not in _FONT_CACHE:
        _FONT_CACHE[key] = ImageFont.truetype(str(FONT_PATH), size=size, index=0)
    return _FONT_CACHE[key]


def rr(draw: ImageDraw.ImageDraw, rect: list[int] | tuple[int, int, int, int], radius: int = 14,
       fill: str = SURFACE, outline: str | None = None, width: int = 1) -> None:
    draw.rounded_rectangle(rect, radius=radius, fill=fill, outline=outline, width=width)


def txt(draw: ImageDraw.ImageDraw, xy: tuple[int, int], value: str, size: int = 16,
        fill: str = INK, bold: bool = False, anchor: str | None = None) -> None:
    draw.text(xy, value, font=fnt(size, bold), fill=fill, anchor=anchor)


def text_width(value: str, size: int) -> int:
    return int(fnt(size).getlength(value))


def wrap_lines(value: str, size: int, max_width: int) -> list[str]:
    lines: list[str] = []
    current = ""
    for ch in value:
        trial = current + ch
        if current and text_width(trial, size) > max_width:
            lines.append(current)
            current = ch
        else:
            current = trial
    if current:
        lines.append(current)
    return lines or [""]


def wrapped(draw: ImageDraw.ImageDraw, rect: tuple[int, int, int, int], value: str,
            size: int = 14, fill: str = MUTED, line_gap: int = 5) -> None:
    x, y, w, _ = rect
    for index, line in enumerate(wrap_lines(value, size, w)):
        txt(draw, (x, y + index * (size + line_gap)), line, size=size, fill=fill)


def pill(draw: ImageDraw.ImageDraw, rect: tuple[int, int, int, int], value: str,
         fill: str = SOFT_BLUE, color: str = BLUE, size: int = 13) -> None:
    rr(draw, rect, radius=(rect[3] - rect[1]) // 2, fill=fill)
    txt(draw, ((rect[0] + rect[2]) // 2, (rect[1] + rect[3]) // 2), value,
        size=size, fill=color, bold=True, anchor="mm")


def audio_button(draw: ImageDraw.ImageDraw, rect: tuple[int, int, int, int]) -> None:
    rr(draw, rect, radius=13, fill=SOFT_BLUE, outline="#cbd4ff")
    x, y, x2, y2 = rect
    cy = (y + y2) // 2
    # Small speaker glyph drawn as lines so the diagram has no external icon asset.
    draw.polygon([(x + 16, cy - 5), (x + 22, cy - 5), (x + 29, cy - 12),
                  (x + 29, cy + 12), (x + 22, cy + 5), (x + 16, cy + 5)], fill=BLUE)
    draw.arc((x + 25, cy - 13, x + 43, cy + 13), start=300, end=60, fill=BLUE, width=2)
    txt(draw, (x + 52, cy), "发音", size=14, fill=BLUE, bold=True, anchor="lm")


def cell_input(draw: ImageDraw.ImageDraw, rect: tuple[int, int, int, int], compact: bool = False) -> None:
    x, y, x2, y2 = rect
    rr(draw, rect, radius=13, fill="#f8f9ff", outline="#ccd4e4")
    count = 8 if not compact else 7
    gap = 8 if not compact else 7
    inner_x = x + 14
    inner_w = x2 - x - 28
    cell_w = (inner_w - gap * (count - 1)) // count
    for i in range(count):
        cx = inner_x + i * (cell_w + gap)
        rr(draw, (cx, y + 12, cx + cell_w, y2 - 12), radius=8,
           fill=SURFACE, outline="#d3d9e7")
        if i == 0:
            txt(draw, ((cx + cx + cell_w) // 2, (y + y2) // 2), "p", size=22,
                fill=INK, bold=True, anchor="mm")


def single_input(draw: ImageDraw.ImageDraw, rect: tuple[int, int, int, int]) -> None:
    rr(draw, rect, radius=13, fill="#f8f9ff", outline="#ccd4e4")
    x, y, _, y2 = rect
    txt(draw, (x + 18, (y + y2) // 2), "在此输入完整单词……", size=16, fill="#9aa6bb", anchor="lm")


def feedback_spell(draw: ImageDraw.ImageDraw, rect: tuple[int, int, int, int]) -> None:
    rr(draw, rect, radius=13, fill=SOFT_GREEN, outline="#bfe8d7")
    x, y, x2, y2 = rect
    txt(draw, (x + 16, y + 13), "即时对错反馈 · 逐字母", size=13, fill=GREEN, bold=True)
    rr(draw, (x + 16, y + 38, x + 82, y2 - 12), radius=8, fill="#d5f4e6")
    txt(draw, (x + 49, y + 51), "p  ✓", size=13, fill=GREEN, bold=True, anchor="mm")
    rr(draw, (x + 92, y + 38, x + 158, y2 - 12), radius=8, fill=SOFT_RED)
    txt(draw, (x + 125, y + 51), "_  ·", size=13, fill=DANGER, bold=True, anchor="mm")
    txt(draw, (x + 174, y + 51), "每个字母独立标记，示意不展示完整答案", size=12, fill=MUTED, anchor="lm")


def feedback_dictation(draw: ImageDraw.ImageDraw, rect: tuple[int, int, int, int]) -> None:
    rr(draw, rect, radius=13, fill=SOFT_ORANGE, outline="#f0d7aa")
    x, y, x2, y2 = rect
    txt(draw, (x + 16, y + 13), "整词判定反馈位", size=13, fill=ORANGE, bold=True)
    txt(draw, (x + 16, y + 39), "输入完成并提交后，在这里显示对 / 错与回炉提示", size=12, fill=MUTED)


def draw_retry(draw: ImageDraw.ImageDraw, rect: tuple[int, int, int, int]) -> None:
    rr(draw, rect, radius=10, fill="#fff8ec", outline="#f2d5a6")
    txt(draw, (rect[0] + 12, (rect[1] + rect[3]) // 2), "回炉 2 / 本轮剩余 5", size=12, fill=ORANGE, bold=True, anchor="lm")


def action_button(draw: ImageDraw.ImageDraw, rect: tuple[int, int, int, int], value: str,
                  primary: bool = True) -> None:
    fill = BLUE if primary else SOFT_BLUE
    color = "#ffffff" if primary else BLUE
    rr(draw, rect, radius=12, fill=fill)
    txt(draw, ((rect[0] + rect[2]) // 2, (rect[1] + rect[3]) // 2), value,
        size=14, fill=color, bold=True, anchor="mm")


def kbd_hint(draw: ImageDraw.ImageDraw, rect: tuple[int, int, int, int]) -> None:
    rr(draw, rect, radius=10, fill="#f7f8fc", outline=LINE)
    txt(draw, (rect[0] + 14, (rect[1] + rect[3]) // 2), "外接键盘：Enter 提交 · Tab 跳过",
        size=12, fill=MUTED, anchor="lm")


def draw_keyboard(draw: ImageDraw.ImageDraw, rect: tuple[int, int, int, int], orientation: str) -> None:
    x, y, x2, y2 = rect
    draw.rectangle(rect, fill=KEYBOARD, outline=KEYBOARD_LINE, width=2)
    txt(draw, (x + 24, y + 16), "软键盘占位 · 高度为假设值（含联想栏）", size=14, fill="#58657b", bold=True)
    txt(draw, (x2 - 24, y + 16), "仅示意布局", size=12, fill="#78859a", anchor="ra")
    suggestion = (x + 22, y + 48, x2 - 22, y + 88)
    rr(draw, suggestion, radius=10, fill="#eef1f5", outline="#c9d0dc")
    txt(draw, (suggestion[0] + 16, (suggestion[1] + suggestion[3]) // 2),
        "联想栏：□  □  □  □", size=13, fill="#7d899c", anchor="lm")
    if orientation == "portrait":
        rows = [list("QWERTYUIOP"), list("ASDFGHJKL"), list("ZXCVBNM")]
        row_top = y + 102
        row_h = 51
        gap = 7
        for row_index, letters in enumerate(rows):
            inset = 20 + (row_index == 1) * 17 + (row_index == 2) * 43
            usable = (x2 - x) - inset * 2
            key_w = (usable - gap * (len(letters) - 1)) // len(letters)
            for i, letter in enumerate(letters):
                kx = x + inset + i * (key_w + gap)
                ky = row_top + row_index * (row_h + gap)
                rr(draw, (kx, ky, kx + key_w, ky + row_h), radius=8,
                   fill="#eef1f5", outline="#c4ccd8")
                txt(draw, ((kx + kx + key_w) // 2, ky + row_h // 2), letter,
                    size=15, fill="#5b6880", anchor="mm")
        bottom_y = row_top + 3 * (row_h + gap)
        special = [(x + 42, bottom_y, x + 120, bottom_y + 46, "123"),
                   (x + 138, bottom_y, x2 - 180, bottom_y + 46, "空格"),
                   (x2 - 168, bottom_y, x2 - 90, bottom_y + 46, "⌫"),
                   (x2 - 78, bottom_y, x2 - 20, bottom_y + 46, "↵")]
    else:
        rows = [list("QWERTYUIOP"), list("ASDFGHJKL"), list("ZXCVBNM")]
        row_top = y + 108
        row_h = 58
        gap = 8
        for row_index, letters in enumerate(rows):
            inset = 34 + (row_index == 1) * 28 + (row_index == 2) * 78
            usable = (x2 - x) - inset * 2
            key_w = (usable - gap * (len(letters) - 1)) // len(letters)
            for i, letter in enumerate(letters):
                kx = x + inset + i * (key_w + gap)
                ky = row_top + row_index * (row_h + gap)
                rr(draw, (kx, ky, kx + key_w, ky + row_h), radius=9,
                   fill="#eef1f5", outline="#c4ccd8")
                txt(draw, ((kx + kx + key_w) // 2, ky + row_h // 2), letter,
                    size=16, fill="#5b6880", anchor="mm")
        bottom_y = row_top + 3 * (row_h + gap)
        special = [(x + 72, bottom_y, x + 154, bottom_y + 50, "123"),
                   (x + 172, bottom_y, x2 - 246, bottom_y + 50, "空格"),
                   (x2 - 232, bottom_y, x2 - 126, bottom_y + 50, "⌫"),
                   (x2 - 112, bottom_y, x2 - 26, bottom_y + 50, "↵")]
    for sx, sy, ex, ey, label in special:
        rr(draw, (sx, sy, ex, ey), radius=9, fill="#eef1f5", outline="#c4ccd8")
        txt(draw, ((sx + ex) // 2, (sy + ey) // 2), label, size=14, fill="#5b6880", anchor="mm")


def page_base(size: tuple[int, int], orientation: str, mode_label: str) -> tuple[Image.Image, ImageDraw.ImageDraw]:
    image = Image.new("RGB", size, CANVAS)
    draw = ImageDraw.Draw(image)
    w, _ = size
    txt(draw, (34 if orientation == "portrait" else 36, 20), "ECHO MERGE · S6a", size=13, fill=BLUE, bold=True)
    txt(draw, (34 if orientation == "portrait" else 36, 42),
        "打字默写 · iPad " + ("竖屏" if orientation == "portrait" else "横屏"), size=24, fill=INK, bold=True)
    badge_x = w - (188 if orientation == "portrait" else 192)
    pill(draw, (badge_x, 26, w - 34, 60), mode_label, fill=SOFT_BLUE, color=BLUE, size=13)
    return image, draw


def draw_spell_portrait() -> tuple[Image.Image, dict]:
    image, draw = page_base((820, 1180), "portrait", "拼写态 · 逐字母")
    rr(draw, (34, 78, 786, 130), radius=16, fill=SURFACE, outline=LINE)
    txt(draw, (56, 94), "拼写 → 默写 · 第 3 题 / 本轮 8 词", size=15, fill=INK, bold=True)
    txt(draw, (56, 115), "题面、输入、反馈均留在软键盘上方", size=12, fill=MUTED)
    pill(draw, (634, 91, 764, 118), "拼写态", fill=SOFT_BLUE, color=BLUE, size=12)
    rr(draw, (34, 146, 786, 836), radius=24, fill=SURFACE, outline=LINE)
    txt(draw, (70, 168), "拼写态：先看释义，按首字母和长度逐字母输入", size=16, fill=INK, bold=True)
    txt(draw, (70, 191), "逐字母即时反馈，错词会进入本轮回炉队列", size=12, fill=MUTED)
    meaning = (70, 205, 566, 259)
    audio = (594, 205, 750, 259)
    phonetic = (70, 278, 300, 316)
    hint = (70, 330, 750, 400)
    input_rect = (70, 426, 750, 510)
    feedback = (70, 532, 750, 614)
    retry = (70, 636, 300, 678)
    submit = (490, 704, 614, 756)
    skip = (628, 704, 750, 756)
    kbd = (70, 776, 750, 814)
    rr(draw, meaning, radius=13, fill="#f8f9ff", outline="#d9def0")
    txt(draw, (meaning[0] + 16, meaning[1] + 9), "释义", size=11, fill=MUTED, bold=True)
    txt(draw, (meaning[0] + 16, meaning[1] + 30), "n. 坚持；毅力（占位释义）", size=17, fill=INK, bold=True)
    audio_button(draw, audio)
    rr(draw, phonetic, radius=10, fill=SOFT_BLUE, outline="#d4dcff")
    txt(draw, (phonetic[0] + 14, (phonetic[1] + phonetic[3]) // 2), "音标  /pə·sɪstəns/（占位）", size=13, fill=BLUE, bold=True, anchor="lm")
    rr(draw, hint, radius=13, fill="#fbfcff", outline=LINE)
    txt(draw, (hint[0] + 16, hint[1] + 10), "首字母与长度提示（仅拼写态）", size=12, fill=BLUE, bold=True)
    txt(draw, (hint[0] + 16, hint[1] + 39), "p  ·  _  _  _  _  _  _  _", size=19, fill=INK, bold=True)
    txt(draw, (hint[0] + 390, hint[1] + 42), "默写态无此提示", size=12, fill=MUTED)
    txt(draw, (input_rect[0], input_rect[1] - 20), "输入区 · 逐字母格", size=12, fill=MUTED, bold=True)
    cell_input(draw, input_rect)
    feedback_spell(draw, feedback)
    draw_retry(draw, retry)
    action_button(draw, submit, "提交", primary=True)
    action_button(draw, skip, "跳过", primary=False)
    kbd_hint(draw, kbd)
    # Callout line highlights the hard boundary above the keyboard.
    draw.line((752, 788, 780, 788), fill="#9aa6bb", width=1)
    draw.line((780, 788, 780, 836), fill="#9aa6bb", width=1)
    txt(draw, (640, 820), "下方整块为软键盘占位", size=11, fill=MUTED, anchor="ra")
    keyboard = (0, 860, 820, 1180)
    draw_keyboard(draw, keyboard, "portrait")
    elements = {"meaning": meaning, "audio_btn": audio, "phonetic": phonetic, "hint": hint,
                "input": input_rect, "feedback": feedback, "retry_counter": retry,
                "submit": submit, "skip": skip, "kbd_hint": kbd}
    return image, {"w": 820, "h": 1180, "mode": "spell", "orientation": "portrait",
                   "keyboard": keyboard, "elements": elements}


def draw_dictation_portrait() -> tuple[Image.Image, dict]:
    image, draw = page_base((820, 1180), "portrait", "默写态 · 整词")
    rr(draw, (34, 78, 786, 130), radius=16, fill=SURFACE, outline=LINE)
    txt(draw, (56, 94), "拼写 → 默写 · 第 3 题 / 本轮 8 词", size=15, fill=INK, bold=True)
    txt(draw, (56, 115), "默写态只给释义和发音，提交后整词判定", size=12, fill=MUTED)
    pill(draw, (634, 91, 764, 118), "默写态", fill="#f1edff", color=PURPLE, size=12)
    rr(draw, (34, 146, 786, 836), radius=24, fill=SURFACE, outline=LINE)
    txt(draw, (70, 168), "默写态：只看释义与发音，完成整词后提交", size=16, fill=INK, bold=True)
    txt(draw, (70, 191), "默写态不显示音标 · 默写态无提示", size=12, fill=PURPLE, bold=True)
    meaning = (70, 246, 566, 300)
    audio = (594, 246, 750, 300)
    note = (70, 316, 750, 368)
    input_rect = (70, 402, 750, 486)
    feedback = (70, 508, 750, 590)
    retry = (70, 612, 300, 654)
    submit = (490, 686, 614, 738)
    skip = (628, 686, 750, 738)
    kbd = (70, 758, 750, 796)
    rr(draw, meaning, radius=13, fill="#f8f9ff", outline="#d9def0")
    txt(draw, (meaning[0] + 16, meaning[1] + 9), "释义", size=11, fill=MUTED, bold=True)
    txt(draw, (meaning[0] + 16, meaning[1] + 30), "n. 坚持；毅力（占位释义）", size=17, fill=INK, bold=True)
    audio_button(draw, audio)
    rr(draw, note, radius=13, fill="#f7f5ff", outline="#e2dbff")
    txt(draw, (note[0] + 16, note[1] + 12), "默写态不显示音标", size=14, fill=PURPLE, bold=True)
    txt(draw, (note[0] + 16, note[1] + 39), "默写态无提示 · 只给释义和发音", size=13, fill=MUTED)
    txt(draw, (input_rect[0], input_rect[1] - 20), "输入区 · 单行整词", size=12, fill=MUTED, bold=True)
    single_input(draw, input_rect)
    feedback_dictation(draw, feedback)
    draw_retry(draw, retry)
    action_button(draw, submit, "提交", primary=True)
    action_button(draw, skip, "跳过", primary=False)
    kbd_hint(draw, kbd)
    draw.line((752, 770, 780, 770), fill="#9aa6bb", width=1)
    draw.line((780, 770, 780, 836), fill="#9aa6bb", width=1)
    txt(draw, (640, 820), "下方整块为软键盘占位", size=11, fill=MUTED, anchor="ra")
    keyboard = (0, 860, 820, 1180)
    draw_keyboard(draw, keyboard, "portrait")
    elements = {"meaning": meaning, "audio_btn": audio, "input": input_rect, "feedback": feedback,
                "retry_counter": retry, "submit": submit, "skip": skip, "kbd_hint": kbd}
    return image, {"w": 820, "h": 1180, "mode": "dictation", "orientation": "portrait",
                   "keyboard": keyboard, "elements": elements}


def landscape_header(draw: ImageDraw.ImageDraw, mode_label: str) -> None:
    rr(draw, (36, 72, 1144, 406), radius=24, fill=SURFACE, outline=LINE)
    txt(draw, (64, 90), "题面与输入区保持同屏", size=16, fill=INK, bold=True)
    txt(draw, (64, 114), "横屏：底栏 / 侧栏收起，顶部压缩；软键盘从 y=420 起", size=12, fill=MUTED)
    pill(draw, (940, 88, 1116, 118), mode_label, fill=SOFT_BLUE if mode_label.startswith("拼") else "#f1edff",
         color=BLUE if mode_label.startswith("拼") else PURPLE, size=12)
    rr(draw, (64, 140, 566, 378), radius=16, fill="#fbfcff", outline=LINE)
    rr(draw, (588, 140, 1116, 378), radius=16, fill="#fbfcff", outline=LINE)


def draw_spell_landscape() -> tuple[Image.Image, dict]:
    image, draw = page_base((1180, 820), "landscape", "拼写态 · 横屏")
    landscape_header(draw, "拼写态 · 逐字母")
    txt(draw, (84, 148), "题面 · 拼写态", size=13, fill=BLUE, bold=True)
    meaning = (84, 174, 420, 216)
    audio = (438, 174, 546, 216)
    phonetic = (84, 226, 280, 258)
    hint = (84, 270, 546, 334)
    input_rect = (614, 168, 1090, 230)
    feedback = (614, 242, 1090, 300)
    retry = (614, 316, 790, 348)
    submit = (864, 312, 966, 352)
    skip = (980, 312, 1090, 352)
    kbd = (614, 358, 1090, 378)
    rr(draw, meaning, radius=11, fill="#f8f9ff", outline="#d9def0")
    txt(draw, (meaning[0] + 12, meaning[1] + 7), "释义", size=10, fill=MUTED, bold=True)
    txt(draw, (meaning[0] + 12, meaning[1] + 25), "n. 坚持；毅力（占位释义）", size=15, fill=INK, bold=True)
    audio_button(draw, audio)
    rr(draw, phonetic, radius=9, fill=SOFT_BLUE, outline="#d4dcff")
    txt(draw, (phonetic[0] + 11, (phonetic[1] + phonetic[3]) // 2), "音标  /pə·sɪstəns/（占位）", size=11, fill=BLUE, bold=True, anchor="lm")
    rr(draw, hint, radius=11, fill="#ffffff", outline=LINE)
    txt(draw, (hint[0] + 12, hint[1] + 8), "首字母与长度提示（仅拼写态）", size=11, fill=BLUE, bold=True)
    txt(draw, (hint[0] + 12, hint[1] + 32), "p  ·  _  _  _  _  _  _  _", size=15, fill=INK, bold=True)
    txt(draw, (hint[0] + 300, hint[1] + 35), "默写态无提示", size=11, fill=MUTED)
    txt(draw, (input_rect[0], input_rect[1] - 14), "输入区 · 逐字母格", size=11, fill=MUTED, bold=True)
    cell_input(draw, input_rect, compact=True)
    feedback_spell(draw, feedback)
    draw_retry(draw, retry)
    action_button(draw, submit, "提交", primary=True)
    action_button(draw, skip, "跳过", primary=False)
    kbd_hint(draw, kbd)
    draw.line((1089, 370, 1115, 370), fill="#9aa6bb", width=1)
    draw.line((1115, 370, 1115, 406), fill="#9aa6bb", width=1)
    txt(draw, (1078, 392), "题面 / 输入 / 反馈均在键盘上方", size=10, fill=MUTED, anchor="ra")
    keyboard = (0, 420, 1180, 820)
    draw_keyboard(draw, keyboard, "landscape")
    elements = {"meaning": meaning, "audio_btn": audio, "phonetic": phonetic, "hint": hint,
                "input": input_rect, "feedback": feedback, "retry_counter": retry,
                "submit": submit, "skip": skip, "kbd_hint": kbd}
    return image, {"w": 1180, "h": 820, "mode": "spell", "orientation": "landscape",
                   "keyboard": keyboard, "elements": elements}


def draw_dictation_landscape() -> tuple[Image.Image, dict]:
    image, draw = page_base((1180, 820), "landscape", "默写态 · 横屏")
    landscape_header(draw, "默写态 · 整词")
    txt(draw, (84, 148), "题面 · 默写态", size=13, fill=PURPLE, bold=True)
    meaning = (84, 174, 420, 216)
    audio = (438, 174, 546, 216)
    note = (84, 226, 546, 300)
    input_rect = (614, 168, 1090, 230)
    feedback = (614, 242, 1090, 300)
    retry = (614, 316, 790, 348)
    submit = (864, 312, 966, 352)
    skip = (980, 312, 1090, 352)
    kbd = (614, 358, 1090, 378)
    rr(draw, meaning, radius=11, fill="#f8f9ff", outline="#d9def0")
    txt(draw, (meaning[0] + 12, meaning[1] + 7), "释义", size=10, fill=MUTED, bold=True)
    txt(draw, (meaning[0] + 12, meaning[1] + 25), "n. 坚持；毅力（占位释义）", size=15, fill=INK, bold=True)
    audio_button(draw, audio)
    rr(draw, note, radius=11, fill="#f7f5ff", outline="#e2dbff")
    txt(draw, (note[0] + 12, note[1] + 10), "默写态不显示音标", size=13, fill=PURPLE, bold=True)
    txt(draw, (note[0] + 12, note[1] + 35), "默写态无提示 · 只给释义和发音", size=12, fill=MUTED)
    txt(draw, (input_rect[0], input_rect[1] - 14), "输入区 · 单行整词", size=11, fill=MUTED, bold=True)
    single_input(draw, input_rect)
    feedback_dictation(draw, feedback)
    draw_retry(draw, retry)
    action_button(draw, submit, "提交", primary=True)
    action_button(draw, skip, "跳过", primary=False)
    kbd_hint(draw, kbd)
    draw.line((1089, 370, 1115, 370), fill="#9aa6bb", width=1)
    draw.line((1115, 370, 1115, 406), fill="#9aa6bb", width=1)
    txt(draw, (1078, 392), "题面 / 输入 / 反馈均在键盘上方", size=10, fill=MUTED, anchor="ra")
    keyboard = (0, 420, 1180, 820)
    draw_keyboard(draw, keyboard, "landscape")
    elements = {"meaning": meaning, "audio_btn": audio, "input": input_rect, "feedback": feedback,
                "retry_counter": retry, "submit": submit, "skip": skip, "kbd_hint": kbd}
    return image, {"w": 1180, "h": 820, "mode": "dictation", "orientation": "landscape",
                   "keyboard": keyboard, "elements": elements}


def xyxy_to_xywh(rect: tuple[int, int, int, int]) -> list[int]:
    x, y, x2, y2 = rect
    return [x, y, x2 - x, y2 - y]


def main() -> None:
    SHOTS.mkdir(parents=True, exist_ok=True)
    drawings: Iterable[tuple[str, tuple[Image.Image, dict]]] = [
        ("s6a_spell_portrait.png", draw_spell_portrait()),
        ("s6a_spell_landscape.png", draw_spell_landscape()),
        ("s6a_dictation_portrait.png", draw_dictation_portrait()),
        ("s6a_dictation_landscape.png", draw_dictation_landscape()),
    ]
    spec: dict = {"keyboard_assumed": True, "images": {}}
    for filename, (image, metadata) in drawings:
        image.save(SHOTS / filename, format="PNG", optimize=False)
        normalized = dict(metadata)
        normalized["keyboard"] = xyxy_to_xywh(metadata["keyboard"])
        normalized["elements"] = {
            key: xyxy_to_xywh(rect) for key, rect in metadata["elements"].items()
        }
        spec["images"][filename] = normalized
    import json

    (ROOT / "layout_spec_S6a.json").write_text(
        json.dumps(spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
