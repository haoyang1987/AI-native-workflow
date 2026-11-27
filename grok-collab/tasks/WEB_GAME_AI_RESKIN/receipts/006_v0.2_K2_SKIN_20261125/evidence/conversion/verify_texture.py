"""独立由 GLB bufferView 读取 JPEG，核对原始 PNG 的像素、尺寸及 UV；在项目根目录运行 python3。"""
import hashlib
import io
import json
from pathlib import Path
import struct

from PIL import Image, ImageChops, ImageStat

results = {}
for name, source in [('hero', 'npc_man_01_d.png'), ('survivor', 'CHR-0074_hero_civilian_1_d.png')]:
    data = Path('out/assets/k2', name + '.glb').read_bytes()
    n, = struct.unpack_from('<I', data, 12)
    gltf = json.loads(data[20:20+n])
    bin_start = 20+n+8
    texref = gltf['materials'][0]['pbrMetallicRoughness']['baseColorTexture']
    tex = gltf['textures'][texref['index']]
    image_ref = gltf['images'][tex['source']]
    view = gltf['bufferViews'][image_ref['bufferView']]
    start = bin_start + view.get('byteOffset', 0)
    embedded = data[start:start+view['byteLength']]
    img = Image.open(io.BytesIO(embedded)).convert('RGB')
    original = Image.open(Path('raw/k2_assets', source))
    alpha = original.getchannel('A').getextrema() if 'A' in original.getbands() else None
    assert alpha is None or alpha == (255, 255)
    ref = original.convert('RGB').resize(img.size, Image.Resampling.LANCZOS)
    delta = ImageStat.Stat(ImageChops.difference(img, ref))
    assert max(delta.mean)<8, (name,delta.mean)
    uvs = []
    for primitive in gltf['meshes'][0]['primitives']:
        accessor = gltf['accessors'][primitive['attributes']['TEXCOORD_' + str(texref.get('texCoord',0))]]
        assert accessor['count'] == gltf['accessors'][primitive['attributes']['POSITION']]['count']
        uvs.append({k: accessor[k] for k in ('count','type')})
    results[name] = {'source': source, 'source_pixels': list(original.size), 'source_alpha_range': alpha,
                     'embedded_pixels': list(img.size), 'embedded_mime': image_ref['mimeType'],
                     'embedded_bytes':len(embedded),'embedded_sha256':hashlib.sha256(embedded).hexdigest(),
                     'mean_abs_error_rgb_255': delta.mean, 'comparison':'原始 PNG 保持方向并同比等比采样；逐像素比较 JPEG 的 RGB。',
                     'uv0_accessors':uvs}
Path('evidence/conversion/texture_validation.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(results, ensure_ascii=False))
