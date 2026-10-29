# Run on box after plates copied back, or on PC with paths adjusted
import subprocess, json, hashlib
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path('/workspace/tasks/KOA_18149U01')
# will be filled after CopyToBox
A = ROOT/'greybox'/'plate_main.mp4'
B = ROOT/'greybox_b'/'plate_main.mp4'
S = ROOT/'greybox'/'greybox_spliced.mp4'
print('A exists', A.exists(), 'B exists', B.exists())
