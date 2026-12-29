"""从同一物理步的网页截图制作对照图，两列的裁切窗口相同。"""
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

here = Path(__file__).resolve().parent
browser = here / "browser"
pose = json.loads((browser / "start-same-tick.json").read_text())["pose"]
frames = [Image.open(browser / name).convert("RGB") for name in ["original-start-same-tick.png", "k2-start-same-tick.png"]]
assert all(frame.size == (540, 960) for frame in frames)
bg, ink, muted, accent = "#101716", "#eef1e6", "#b0bbac", "#d4f37a"
card_w, gap, margin = 432, 18, 28
sheet = Image.new("RGB", (2*card_w + gap + 2*margin, 1282), bg)
draw = ImageDraw.Draw(sheet)
font_path = "/System/Library/Fonts/Hiragino Sans GB.ttc"
def label(x, y, words, size, color=ink):
    draw.text((x,y), words, font=ImageFont.truetype(font_path,size), fill=color)
label(margin,14,"裂巷救援  /  角色试装对照",30)
label(margin,60,f"同一局、同一物理步  ·  tick {pose['tick']}  ·  环境暂用程序几何",17,muted)
object_labels = [("heroScreen", "英雄"), ("survivorScreen", "幸存者")]
for col, (source, title) in enumerate(zip(frames, ["原版", "K2角色试装"])):
    left = margin + col*(card_w+gap)
    label(left,101,title,22,accent if col else ink)
    sheet.paste(source.resize((432,768), Image.Resampling.LANCZOS),(left,143))
    for i, (key, name) in enumerate(object_labels):
        head, feet = pose[key]["head"], pose[key]["feet"]
        padding = 68 if key == "heroScreen" else 40
        size = round(max(100,abs(feet[1]-head[1])+padding,abs(feet[0]-head[0])+60))
        cx, cy = (feet[0]+head[0])/2, (feet[1]+head[1])/2
        if key == "heroScreen":
            cy += 8  # 在斜俯视角下，靠镜头的一只靴子投影低于接地点。
        x = max(0,min(source.width-size,round(cx-size/2)))
        y = max(0,min(source.height-size,round(cy-size/2)))
        crop = source.crop((x,y,x+size,y+size)).resize((210,210),Image.Resampling.NEAREST)
        xx = left + 222*i
        label(xx,935,name,18)
        sheet.paste(crop, (xx,976))
label(margin,1220,"下排取自上方游戏画面，两列按同一屏幕坐标裁切放大。",16,muted)
sheet.save(here/"skin-comparison.png", optimize=True)
