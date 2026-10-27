# -*- coding: utf-8 -*-
"""Make side-by-side CMP_ref1_vs_v2_1.jpg"""
from PIL import Image
from pathlib import Path
ref = Path(r"C:\Users\Administrator\k2_scn01\input_v2_1\ref1_ASH_Studio.jpg")
v21 = Path(r"C:\Users\Administrator\k2_scn01\v2_1\K2_SCN01_ash_studio_grey_panorama_v2_1.png")
out = Path(r"C:\Users\Administrator\k2_scn01\v2_1\CMP_ref1_vs_v2_1.jpg")
a = Image.open(ref).convert('RGB')
b = Image.open(v21).convert('RGB')
H = 720
def fit(im, h):
    w = int(im.width * h / im.height)
    return im.resize((w, h), Image.Resampling.LANCZOS)
a2, b2 = fit(a, H), fit(b, H)
gap = 12
canvas = Image.new('RGB', (a2.width + gap + b2.width, H), (30, 30, 32))
canvas.paste(a2, (0, 0)); canvas.paste(b2, (a2.width + gap, 0))
canvas.save(out, quality=92, optimize=True)
print('CMP_DONE', out, canvas.size)
