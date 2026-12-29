import hashlib
import json
import os
import shutil
from pathlib import Path

W = Path(__file__).resolve().parents[1]
QA = W / 'qa'
R10 = W.with_name(W.name.removesuffix('12') + '10')
M = Path(r'C:\Users\Administrator\k2_scn01\v3e_r9_build')
ZIP = Path(r'C:\Users\Administrator\blender\blender-5.2.4-windows-x64.zip')

def sha(path):
    with Path(path).open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()

def read(path):
    return Path(path).read_text(encoding='utf-8-sig')

def load(path):
    return json.loads(read(path))

def write(path, data):
    with Path(path).open('x', encoding='utf-8', newline='\n') as f:
        json.dump(data, f, indent=2, ensure_ascii=False, allow_nan=False)
        f.write('\n')

def checked_copy(src, dst, expected=None):
    dst.parent.mkdir(parents=True, exist_ok=True)
    with src.open('rb') as s, dst.open('xb') as d:
        shutil.copyfileobj(s, d)
    src_hash, dst_hash = sha(src), sha(dst)
    assert src_hash == dst_hash and expected in (None, src_hash), str(src)
    return dict(source=str(src), copy=str(dst), bytes=dst.stat().st_size,
                source_sha256=src_hash, copy_sha256=dst_hash)

def base_hashes():
    return dict(assembled=sha(M/'K2_SCN01_assembled_v3e_r9.blend'),
                modules=sha(M/'K2_SCN01_modules_v3e_r9.blend'),
                reference=sha(R10/'ref/1614_3588154883786494088.mp4'))

def main():
    QA.mkdir(exist_ok=True)
    inp=W/'ref/INPUT_LOCKS_r12.json'
    assert sha(inp)=='f554a2e7e30f838b2d79d35ddc2b86b65858122b5a8e0f5fcbab8b3529c6b51f'
    locks=load(inp)['items']
    checked={i['name']:sha(i['pc_path']) for i in locks if i['pc_path']}
    assert all(checked[i['name']]==i['sha256'] for i in locks if i['pc_path'])
    pf=load(W/'logs/PREFLIGHT_r12.json')
    assert pf['result']=='PREFLIGHT_OK' and all(checked[i['name']]==i['sha256'] for i in pf['checked'])
    base=base_hashes()
    assert base==dict(assembled=pf['mother_assembled'],modules=pf['mother_modules'],reference=pf['ref_sha'])
    write(QA/'base_sha_before.json',base)
    dispatch=load(W/'DISPATCH_SHA.json')
    frozen={k:sha(W/k) for k in dispatch if k.startswith(('_runner/','_mcp/')) or k in ('BRIEF.md','ref/run_live_playback.py','_rules/codex-dispatch.md','_rules/blender-greybox-delivery.md','_rules/K2.md','_rules/AGENTS.md')}
    assert all(dispatch[k]==val for k,val in frozen.items())
    script=W/'ref/run_live_playback.py'
    assert hashlib.sha256(script.read_bytes().replace(b'_r12',b'_r11')).hexdigest()==next(i['sha256'] for i in locks if i['name']=='g5_r11_template')
    zipped=sha(ZIP)
    assert zipped=='bbd78f8931dc940444da4ff2983374930f9f5c092ae0e330588e9760bb9d967c'
    write(QA/'input_verification.json',dict(locked_inputs=checked,frozen_files=frozen, zip_sha256=zipped,
          g5_reverse_path_bytes_verified=True,header_session=os.environ['CODEX_THREAD_ID'],preflight_sha256=sha(W/'logs/PREFLIGHT_r12.json'),stage='G1_FLAIL_r12'))
    inv=load(R10/'qa/cache_reopened.json')
    inventory={Path(i['path']):i['sha256'] for i in inv['cache_inventory_after']}
    assert len(inventory)==270 and inventory=={Path(i['path']):i['sha256'] for i in inv['cache_inventory_before']}
    assert set((R10/'work').rglob('*.bphys'))==set(inventory)
    files=[]
    for src in sorted((R10/'work').rglob('*')):
        dest=W/src.relative_to(R10)
        if src.is_dir():
            dest.mkdir(exist_ok=True,parents=True)
        else:
            files.append(checked_copy(src,dest,inventory.get(src)))
    blend=Path(locks[0]['pc_path'])
    assert sha(W/blend.relative_to(R10))==checked['source_r10_blend']
    write(QA/'work_copy_verification.json',dict(files=files,file_count=len(files),cache_file_count=len(inventory),cache_inventory_sha256=checked['r10_cache_inventory'],source_blend_sha256=checked['source_r10_blend'],preconversion_copy_sha256=sha(W/blend.relative_to(R10))))
    copied=[]
    for item in locks:
        if item['name'].startswith('r11_pre_'):
            src=Path(item['pc_path'])
            copied.append(checked_copy(src, QA/'pre_keyframe_matrices'/src.name,item['sha256']))
    assert len(copied)==5
    write(QA/'pre_input_reuse.json',dict(origin='r11 pre-conversion measurement of r10 existing cache',remeasured_this_session=False,method='new byte copies',files=copied))
    print(len(files),'work files,',len(inventory),'cache files,',len(copied),'baseline files verified',flush=True)

if __name__=='__main__':
    main()
