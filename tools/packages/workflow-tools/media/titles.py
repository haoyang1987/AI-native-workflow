"""Native-resolution ASS vector titles. Text is also the independent OCR reference."""
HOOKS = [
    ("rush", 1.2, ("MAKE IT DOUBLE", "穿过倍增门")),
    ("rally", 8.0, ("HOLD THE LINE", "守住防线")),
    ("close", 12.1, ("EIGHT HP LEFT", "只差八点血")),
    ("rush", 12.8, ("BOSS AMBUSH", "首领突袭")),
]
STORIES = {
    "rush": (("BUILD YOUR SQUAD", "集结小队"), ("BREAK THROUGH", "突破包围"), ("SQUAD WINS", "全队胜利")),
    "close": (("TAKE THE GATE", "穿过能量门"), ("LAST STAND", "最后一战"), ("SO CLOSE", "差一点胜利")),
    "rally": (("GROW THE SQUAD", "壮大小队"), ("BOSS MUTATION", "首领变异"), ("COMEBACK WIN", "逆转取胜")),
}
CTA = ("PLAY NOW", "立即挑战")
# Center lines of the authored title, caption, outcome, and CTA.
OCR_REGIONS = {0.95:0.17,4.0:0.86,10.0:0.86,18.0:0.17,19.55:0.721}


def titles(path, hook, story, rig, lang, palette=None, adjustments=None):
    c = ("EN","ZH").index(lang)
    h = {"4x5":1350,"9x16":1920}[rig]
    font = ("Helvetica Neue", "Hiragino Sans GB")[c]
    top, bottom = int(h*.17), int(h*.86)
    header = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: {h}
ScaledBorderAndShadow: yes
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Title,{font},80,&H00F7FFFF,&H00000000,&H00342717,&H88321A11,-1,0,0,0,100,100,1,0,3,6,0,5,24,24,24,1
Style: Caption,{font},59,&H00E9FFFF,&H00000000,&H00342717,&H88321A11,-1,0,0,0,100,100,0,0,3,4,0,5,24,24,24,1
Style: Action,{font},69,&H00223922,&H00000000,&H00ACF4FF,&H44321A11,-1,0,0,0,100,100,0,0,1,5,0,5,24,24,24,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    if palette:
        def ass_color(key):
            rgb=palette[key][1:]
            return "&H00"+rgb[4:6]+rgb[2:4]+rgb[:2]
        header=header.replace("&H00F7FFFF",ass_color("key_light")).replace("&H00342717",ass_color("hud")).replace("&H00ACF4FF",ass_color("cta"))
    if (adjustments or {}).get("larger_titles"):
        header = header.replace(f"Title,{font},80",f"Title,{font},90").replace(f"Caption,{font},59",f"Caption,{font},68").replace(f"Action,{font},69",f"Action,{font},76")
    rows=[]
    def line(start,end,style,y,text):
        intro = r"\fscx90\fscy90\t(0,140,\fscx100\fscy100)"
        rows.append(f"Dialogue: 0,0:00:{start},0:00:{end},{style},,0,0,0,,{{\\pos(540,{y}){intro}}}{text}")
    opener=HOOKS[hook][2][c]
    opening,turn,result=[pair[c] for pair in STORIES[story]]
    line("00.00","03.00","Title",top,opener)
    line("03.00","08.50","Caption",bottom,opening)
    line("08.50","17.00","Caption",bottom,turn)
    line("17.00","20.00","Title",top,result)
    line("19.30","20.00","Action",int(h*.721),CTA[c])
    path.write_text(header+"\n".join(rows)+"\n")
    return {0.95:opener,4.0:opening,10.0:turn,18.0:result,19.55:CTA[c]}
