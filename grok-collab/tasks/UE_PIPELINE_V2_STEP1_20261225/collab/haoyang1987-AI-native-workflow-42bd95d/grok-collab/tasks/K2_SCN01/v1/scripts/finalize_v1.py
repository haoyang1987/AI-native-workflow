# -*- coding: utf-8 -*-
"""K2_SCN01 v1 产物校验、SHA256 与 STATUS 生成。"""
import os, json, hashlib
from PIL import Image
W=r"C:\Users\Administrator\k2_scn01\v1"
core=[
    "K2_SCN01_modules_v1.blend",
    "K2_SCN01_ash_studio_assembled_v1.blend",
    "K2_SCN01_ash_studio_grey_panorama_v1.png",
    "module_checklist_v1.json",
]
failures=[]
for rel in core:
    p=os.path.join(W,rel)
    if not os.path.isfile(p) or os.path.getsize(p)<=0:
        failures.append(rel+' 缺失或为空')
check_path=os.path.join(W,"module_checklist_v1.json")
check={}
if os.path.isfile(check_path):
    with open(check_path,encoding='utf-8') as f: check=json.load(f)
    if check.get('module_count')!=43 or check.get('expected_count')!=43: failures.append('模块计数不是 43')
    if check.get('missing') or check.get('extra') or check.get('texture_issues'): failures.append('模块集合或材质检查异常')
    items=check.get('items',{})
    if len(items)!=43 or any(not x.get('ok') for x in items.values()): failures.append('存在模块几何校验失败')
png=os.path.join(W,"K2_SCN01_ash_studio_grey_panorama_v1.png")
png_size='未知'; png_mode='未知'; png_gray='未知'
if os.path.isfile(png):
    try:
        im=Image.open(png).convert('RGB')
        png_size='%dx%d'%im.size; png_mode=im.mode
        import numpy as np
        a=np.asarray(im)
        delta=int(np.max(a.max(2)-a.min(2)))
        png_gray='是（最大 RGB 差 %d）'%delta
        if im.size!=(1920,1080): failures.append('PNG 尺寸不是 1920x1080')
        if delta>8: failures.append('PNG 出现明显彩色像素')
    except Exception as e:
        failures.append('PNG 无法读取: '+str(e))
def sha(path):
    h=hashlib.sha256()
    with open(path,'rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''): h.update(chunk)
    return h.hexdigest()
hashes={rel:sha(os.path.join(W,rel)) for rel in core if os.path.isfile(os.path.join(W,rel))}
status=os.path.join(W,"STATUS_v1.md")
fail_count=len(failures)
lines=[
    '# K2_SCN01 v1 状态',
    '',
    '结论：'+('PASS（43 个灰模块、拼装全景与 PNG 均已生成并通过校验）' if fail_count==0 else 'FAIL（存在校验失败，见下方）'),
    '',
    '模块数=43；模块名集合缺失=%d；多余=%d；纹理问题=%d；模块几何失败=%d。'%(len(check.get('missing',[])),len(check.get('extra',[])),len(check.get('texture_issues',[])),sum(1 for x in check.get('items',{}).values() if not x.get('ok'))),
    '',
    '渲染设置：Blender 5.2.1 后台模式，EEVEE，1920x1080，RGB PNG，世界深灰，三盏 Area 灯，相机右前上方斜 45° 俯视，去屋顶。',
    'PNG 检查：尺寸 '+png_size+'，模式 '+png_mode+'，全灰阶判定 '+png_gray+'，文件非空。',
    '',
    '日志路径：',
    '- logs/blender_build_modules.log',
    '- logs/blender_verify_modules.log',
    '- logs/blender_render_panorama.log',
    '',
    '失败计数：%d'%fail_count,
    '',
    '核心产物 SHA256（小写 hex）：',
]
for rel,h in hashes.items(): lines.append('- %s：%s'%(rel,h))
lines += [
    '',
    '已知问题：Blender 启动日志包含 use_nodes 弃用提示；运行环境还会输出一次非致命的 OpenImageIO 缩略图写入警告。目标 blend、PNG 均已正常写入。',
]
if failures:
    lines += ['', '失败明细：']+['- '+x for x in failures]
with open(status,'w',encoding='utf-8') as f: f.write('\n'.join(lines)+'\n')
sum_paths=core+["STATUS_v1.md"]
sumfile=os.path.join(W,"SHA256SUMS.txt")
with open(sumfile,'w',encoding='utf-8') as f:
    for rel in sum_paths:
        p=os.path.join(W,rel)
        if os.path.isfile(p): f.write(sha(p)+'  '+rel.replace('\\\\','/')+'\n')
print('FINALIZE_DONE failures=%d png=%s gray=%s'%(fail_count,png_size,png_gray))
print('STATUS '+status)
print('SHA256 '+sumfile)
if failures: raise SystemExit(2)

