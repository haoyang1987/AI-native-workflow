from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
r8 = Image.open(ROOT / 'K2_SCN01_street_grey_panorama_v3e_r8.png').convert('RGB')
r9 = Image.open(ROOT / 'K2_SCN01_street_grey_panorama_v3e_r9.png').convert('RGB')
if r8.size != (1600, 1290) or r9.size != (1600, 1290):
    raise RuntimeError(f'尺寸不符: r8={r8.size}, r9={r9.size}')

font_path = r'C:\Windows\Fonts\msyh.ttc'
font = ImageFont.truetype(font_path, 34)
small = ImageFont.truetype(font_path, 28)
canvas = Image.new('RGB', (3200, 1380), (25, 25, 28))
canvas.paste(r8, (0, 70))
canvas.paste(r9, (1600, 70))
draw = ImageDraw.Draw(canvas, 'RGBA')
draw.rectangle((0, 0, 3200, 70), fill=(35, 35, 40, 255))
draw.text((32, 17), 'r8 母版（基线）', font=font, fill=(245, 245, 245, 255))
draw.text((1632, 17), 'r9 新增元素（同机位）', font=font, fill=(245, 225, 165, 255))
draw.line((1600, 0, 1600, 1380), fill=(230, 190, 90, 220), width=4)

labels = [
    ('民房', (1460, 760), (1450, 700)),
    ('伞', (1330, 735), (1260, 720)),
    ('公园', (1230, 650), (1165, 625)),
    ('车', (1110, 1090), (1050, 1060)),
    ('灯', (1460, 1060), (1415, 1010)),
    ('人', (1270, 940), (1235, 900)),
]
for text, anchor, box in labels:
    x, y = anchor
    bx, by = box
    bbox = draw.textbbox((0, 0), text, font=small)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    draw.line((1600 + bx, 70 + by, 1600 + x, 70 + y), fill=(255, 220, 120, 220), width=3)
    draw.rounded_rectangle((1600 + x - 8, 70 + y - 4, 1600 + x + tw + 12, 70 + y + th + 8), radius=8, fill=(35, 25, 15, 205), outline=(255, 220, 120, 235), width=2)
    draw.text((1600 + x, 70 + y), text, font=small, fill=(255, 235, 170, 255))

out = ROOT / 'CMP_r8_vs_r9.png'
canvas.save(out, format='PNG', optimize=True)
print(f'写入 {out} size={canvas.size}')
