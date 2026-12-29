"""CPU z-buffer orthographic inspection of the exported GLBs; requires Node, Pillow and NumPy."""
import io
import json
from pathlib import Path
import struct
import subprocess
import tempfile

import numpy as np
from PIL import Image, ImageDraw, ImageFont

PANEL_W, PANEL_H = 360, 378
BG = (232, 236, 240)
EVIDENCE = Path('evidence/conversion')


def albedo(role):
    data = Path('out/assets/k2', role + '.glb').read_bytes()
    n, = struct.unpack_from('<I', data, 12)
    j = json.loads(data[20:20 + n])
    v = j['bufferViews'][j['images'][0]['bufferView']]
    start = 28 + n + v.get('byteOffset', 0)
    return np.asarray(Image.open(io.BytesIO(data[start:start + v['byteLength']])).convert('RGB'))


def portrait(geometry, texture, front):
    # Positive Z is the front. The depth buffer handles overlapping surfaces.
    sign = 1 if front else -1
    v = np.array(geometry['positions'])
    uvs = np.array(geometry['uv'])
    k = (PANEL_H - 18)/np.ptp(v[:, 1])
    projected = np.column_stack([PANEL_W/2 + v[:,0]*k*sign, PANEL_H-7-(v[:,1]-v[:,1].min())*k, -sign*v[:,2]])
    pixels = np.full((PANEL_H, PANEL_W,3), BG, dtype=np.uint8)
    depth = np.full((PANEL_H,PANEL_W),np.inf)
    for tri in np.array(geometry['indices']).reshape(-1,3):
        p = projected[tri]
        uv = uvs[tri]
        x0,y0,z0 = p[0]
        ax,ay = p[1,:2]-p[0,:2]
        bx,by = p[2,:2]-p[0,:2]
        det = ax*by-ay*bx
        if abs(det)<1e-7:
            continue
        x1,y1=np.maximum([0,0],np.floor(p[:,:2].min(axis=0)).astype(int))
        x2,y2=np.minimum([PANEL_W-1,PANEL_H-1],np.ceil(p[:,:2].max(axis=0)).astype(int))
        if x2<x1 or y2<y1:
            continue
        y,x=np.mgrid[y1:y2+1,x1:x2+1]
        a=((x+.5-x0)*by-(y+.5-y0)*bx)/det
        b=(ax*(y+.5-y0)-ay*(x+.5-x0))/det
        z=z0+a*(p[1,2]-z0)+b*(p[2,2]-z0)
        draw=(a>=0)&(b>=0)&(a+b<=1)&(z<depth[y,x])
        if not draw.any():
            continue
        x,y=x[draw],y[draw]
        mapped=uv[0]+a[draw,None]*(uv[1]-uv[0])+b[draw,None]*(uv[2]-uv[0])
        ij=np.clip((mapped*(texture.shape[1]-1)).astype(int),0,texture.shape[1]-1)
        pixels[y,x]=texture[ij[:,1],ij[:,0]]
        depth[y,x]=z[draw]
    return Image.fromarray(pixels)


with tempfile.TemporaryDirectory(prefix='k2-uv-proof-') as tmp:
    subprocess.run(['node',str(EVIDENCE/'verify_models.mjs'),tmp],check=True,stdout=subprocess.DEVNULL)
    sheet=Image.new('RGB',(PANEL_W*2,PANEL_H*2+122),'#ffffff')
    draw=ImageDraw.Draw(sheet)
    font=ImageFont.truetype('/System/Library/Fonts/STHeiti Medium.ttc',18)
    for row,(role,label) in enumerate([('hero','SKL-0052 · 英雄 · 待机 0.33 秒'),('survivor','CHR-0074 · 幸存者 · 静态')]):
        geometry=json.loads(Path(tmp,role+'.json').read_text())
        texture=albedo(role)
        y=row*(PANEL_H+61)
        for col,view in enumerate([True,False]):
            sheet.paste(portrait(geometry,texture,view),(col*PANEL_W,y+46))
            draw.text((col*PANEL_W+12,y+10),label+(' · 正面' if view else ' · 背面'),font=font,fill='#223446')
    sheet.save(EVIDENCE/'k2_uv_front_back.jpg',quality=91,subsampling=0)
