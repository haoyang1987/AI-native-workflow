"""Close the verified r12 wall-gate ASK before releasing the owned host."""
import csv
import datetime
import os
import re
from pathlib import Path
from prepare_r12 import W,QA,load,sha,write,base_hashes

STAGE='G1_FLAIL_r12'
SESSION=os.environ['CODEX_THREAD_ID']
START=datetime.datetime.fromisoformat((W/'logs/SESSION_G1_FLAIL_r12_START.txt').read_text().strip())
def main():
    lock=load(W/'RUNNING.lock')
    assert lock['session']==SESSION and lock['stage']==STAGE and lock['runner_pid']==52884
    kb=load(QA/'keyframe_bake.json')
    mat=load(QA/'runner_matrix_validation.json')
    wall=load(QA/'wall_impact.json')
    col=load(QA/'K2_006A01_g1_flail_collision_summary.json')
    assert mat['result']=='PASS' and kb['matrices_match'] and kb['all_frames_keyed'] and kb['all_objects_removed_from_simulation']
    assert wall['result']=='FAIL' and wall['contact_frame'] is None and wall['trigger_frame']==106
    assert wall['pivot'][1]['support_projection_distance_to_wall_mesh_m']==0
    before=load(QA/'base_sha_before.json')
    after=base_hashes()
    assert before==after
    write(QA/'base_sha_after.json',after)
    inputs=load(QA/'input_verification.json')
    final={i['name']:sha(i['pc_path']) for i in load(W/'ref/INPUT_LOCKS_r12.json')['items'] if i['pc_path']}
    frozen={key:sha(W/key) for key in inputs['frozen_files']}
    manifest=load(QA/'work_copy_verification.json')
    source_diff=[]; copy_diff=[]
    for item in manifest['files']:
        if sha(item['source'])!=item['source_sha256']:
            source_diff.append(item['source'])
        if sha(item['copy'])!=item['copy_sha256']:
            copy_diff.append(item['copy'])
    assert final==inputs['locked_inputs'] and frozen==inputs['frozen_files'] and source_diff==[]
    changed_work=Path(copy_diff[0]) if len(copy_diff)==1 else None
    assert changed_work==W/'work/K2_006A01_greybox_g1_flail.blend',copy_diff
    write(QA/'frozen_inputs_after.json',dict(locked_inputs=final,frozen_files=frozen,source_work_files_rehashed=manifest['file_count'],
        source_work_mismatches=source_diff,changed_work_copies=copy_diff,unchanged_local_cache_files=manifest['cache_file_count'],old_ask_hashes_unchanged=True))
    write(QA/'flail_bake.json',dict(stage=STAGE,session=SESSION,source='r10 verified existing Bullet disk cache via locked r11 pre matrices',
        source_sha256=final['source_r10_blend'],disk_cache_files=manifest['cache_file_count'],cache_before=kb['cache_before'],
        generated_from_existing_cache=True,resimulated=False,hand_keyed=False,ball_location_keyframes=True,all_objects_removed_from_simulation=kb['all_objects_removed_from_simulation'],
        original_ball_trajectory_preserved_at_sampled_frames=True,max_translation_error_m=mat['max_translation_error_m'],matrix_report=str(QA/'runner_matrix_validation.json'),
        film_visual_verification_completed=False))
    furniture=load(QA/'furniture_contact_samples.json')['rows']
    targets={'DESK_WORK.002':23,'DESK_WORK.001':32,'CHAIR_OFFICE.003':47,'DESK_EXEC.001':67,'CHAIR_OFFICE.004':238}
    at_contact=[r for r in furniture if targets[r['object']]==r['frame']]
    actual=[r['object'] for r in at_contact if r['triangle_overlap_pairs']]
    write(QA/'furniture_break.json',dict(stage=STAGE,session=SESSION,scope='five prescribed contact frames and the preceding/following frame; no full-film review',
        hits=len(actual),hits_definition='objects with intersecting evaluated ball and intact furniture triangles on the five prescribed contact frames only',
        objects=at_contact,expected_contact_frames=targets,verified_baseline_contacts=actual,source=str(QA/'furniture_contact_samples.json'),
        visual_verification_completed=False,all_fragments_landed_verified=False,reason='墙击门停止；尚无全片视觉与落地证据。'))
    minimum=col['minimum']
    assert col['revalidation_completed'] and col['hits']==0
    stop='F105 球与完整主墙相隔 206.0914 mm，实际三角面相交 0 对；F106 主墙隐藏、30/30 碎块可见。'
    ask={'ask':[{'id':'006-G1_FLAIL_r12-01','title':'冻结缓存缺少墙击，如何收口？',
         'facts':stop+'转换前同帧也相隔 206.0916 mm。见 qa/wall_impact.json、qa/wall_pre_crosscheck.json。',
         'options':['保留 r12 工程与证据，冻结当前缓存并结束本阶段。','另立只读诊断，追查墙击基准对应的缓存来源，复核后另定制作范围。'],
         'recommend':0,'after':'新会话按 BRIEF'}]}
    write(W/'ASK_G1_FLAIL_r12.json',ask)
    required={
        'work/K2_006A01_greybox_g1_flail.blend':'工作复制件','qa/base_sha_before.json':'母文件开工前 SHA','qa/base_sha_after.json':'母文件收尾后 SHA',
        'qa/keyframe_bake.json':'keyframe_bake','qa/wall_impact.json':'wall_impact','qa/hero_wall_mesh_overlap.json':'hero_wall_mesh_overlap',
        'qa/skeleton06_offset.json':'skeleton06_offset','qa/K2_006A01_g1_flail_collision_summary.json':'穿插摘要',
        'qa/K2_006A01_g1_flail_collision_frames.csv':'穿插逐帧','qa/collision_validator_manifest.json':'collision_validator_manifest',
        'qa/capsule_definition_provenance.json':'capsule_definition_provenance','qa/furniture_break.json':'furniture_break',
        'qa/flail_setup.json':'flail_setup','qa/flail_bake.json':'flail_bake'}
    paths=[W/key for key in required]
    paths+=sorted(p for p in QA.rglob('*') if p.is_file() and p not in paths)
    paths += [W/'ref/collision_validator/r6_collision.py',W/'_mcp/state/host_ready.json',W/'logs/HEADER_G1_FLAIL_r12.txt',Path(kb['blend_backup'])]
    paths+=sorted((W/'scripts').glob('*.py'))
    def entry(p):
        assert p.stat().st_mtime>START.timestamp(),str(p)
        return dict(check=required.get(p.relative_to(W).as_posix(),p.name),path=str(p),sha256=sha(p))
    ev=[entry(p) for p in paths]
    text=[
        '# K2_006A01 · G1_FLAIL r12 · ASK',
        f'会话 `{SESSION}`，执行机 BJQJPC-0853。当前停在 §4.3 墙击门。生产硬门阻塞 1 项，已完成的独立矩阵与原胶囊检测均通过。',
        '## 实测事实',
        'r10 work 共 280 个文件，逐文件源/副本 SHA 一致，其中 270 个物理缓存逐项符合锁定库存。r11 转换前矩阵及四份配套文件按原字节新写，仅作输入。',
        'Blender 5.2.4 LTS 在本 W 后台宿主生成 118 ACTIVE 与 53 PASSIVE 对象的全部 F1–270 位置/四元数键，原有非 LocRot 曲线和父级保留。Wrist_R 使用已锁定的本地通道。全部对象退出仿真，未重仿真或手 K。首次准备在内存中的单位缩放假设不适用于六个链节，写盘前从同一已核工作副本重新载入，按各自的源缩放生成旋转；未改缩放或验收上限。',
        f'持久化工作工程 SHA256 为 `{kb["blend_sha256"]}`。post 来自本轮转换后 depsgraph 实际逐帧求值，独立 raw 检查覆盖 46,170 个矩阵、738,720 个元素；上限 {mat["maximum_permitted_float32_roundoff"]}，最大绝对差 {mat["max_matrix_error"]}，最大位置分量差 {mat["max_translation_error_m"]} m，超限 {mat["failed_elements"]}。最差为 {kb["worst_object"]}，F{kb["worst_frame"]}，[行 2, 列 2]（从 0 开始）。',
        '主墙 F104 沿 Y 的分离下界为 211.1130 mm（球支撑点投影越过墙的侧边）；要求约 +0.86 mm。F105（3.4667 s）主墙完整，球支撑点投影位于墙面上，实际净距 206.0914 mm。三个授权构件在完整可见期间均无一次球面相交。F106（3.5 s）主墙碎块才显现，30/30 可见。',
        '使用转换前锁定矩阵和同一球网格交叉核对，F105 沿 Y 分离 206.0916 mm，转换前已存在该缺口。当前结论限于指定输入和整数帧。',
        f'原胶囊对 11 个角色逐帧实测，270 行 hits 均为 0；全片最小净空 {minimum["signed_clearance_m"]:.12f} m，F{minimum["frame"]}，{minimum["actor"]} 对 {minimum["obstacle"]}。主角可见网格与未碎墙相交帧数 0。Skeleton06 保持 (20.39299964904785, 6.599999904632568, 0) m。',
        '五个指定家具接触帧中，仅 CHAIR_OFFICE.003 在 F47 测到球与完整家具相交（12 对三角面）。其余四个指定帧均为 0 对。五个对象均在各自预定的后一帧切到碎块。',
        '父级、源文件、两份母版、参考片、270 份本地缓存及 r10/r11 原 ASK 均已复核。仅本 W 的工作 .blend 与开工副本不同。冻结 runner、两个验收器及 diff 的前后 SHA 一致，详见 frozen_inputs_after.json。',
        '## 待验证与处置',
        '本轮未确定哪份缓存产生简报中的历史墙击。家具全片落地、链球视觉、俯视及镜头对照、9 秒片、ffprobe 和 G5 未验收。未生成 MP4。保持当前 ASK，NOTIFY_PENDING；由现有 runner 收口，不启动后续阶段。',
        '## 本轮证据与 SHA256',
        '路径均相对本 W，STATUS 自身 SHA 见 EXIT。','',
        *[f'- `{Path(e["path"]).relative_to(W).as_posix()}`  `{e["sha256"]}`' for e in ev]]
    status=W/'STATUS.md'
    with status.open('x',encoding='utf-8',newline='\n') as f:
        f.write('\n\n'.join(text[:text.index('')])+'\n\n'+'\n'.join(text[text.index('')+1:])+'\n')
    reread=status.read_text(encoding='utf-8')
    assert '206.0914 mm' in reread and '生产硬门阻塞 1 项' in reread and all(e['sha256'] in reread for e in ev)
    ev.append(dict(check='阶段状态',path=str(status),sha256=sha(status)))
    write(W/'EXIT_G1_FLAIL_r12.json',dict(result='ASK',stage=STAGE,session=SESSION,base_sha_before=before,base_sha_after=after,
        blocked_gate='4.3',failures=1,reason=stop,matrix_gate='PASS',capsule_gate='PASS',full_render_performed=False,g5_performed=False,
        ask_path=str(W/'ASK_G1_FLAIL_r12.json'),notification='NOTIFY_PENDING',evidence=ev))
    print('ASK written;',len(ev),'fresh evidence entries')

if __name__=='__main__':
    main()
