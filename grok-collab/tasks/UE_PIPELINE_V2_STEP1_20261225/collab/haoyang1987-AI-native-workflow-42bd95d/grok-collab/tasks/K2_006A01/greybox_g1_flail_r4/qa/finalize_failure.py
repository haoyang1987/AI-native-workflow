import csv
import hashlib
import json
from pathlib import Path
from datetime import datetime, timezone, timedelta

W=Path(r'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r4')
SESSION='01a1dd77-909c-7e80-86d5-d4fd4776feae'
NOW=datetime.now(timezone(timedelta(hours=8))).isoformat(timespec='seconds')
START=(W/'logs/SESSION_G1_FLAIL_r4_START.txt').read_text(encoding='utf-8-sig').strip()
ORIGINAL='d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2'

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None

def write(path,value):
    (W/path).parent.mkdir(parents=True,exist_ok=True)
    (W/path).write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

work=W/'work/K2_006A01_greybox_g1_flail.blend'
assert sha(work)==ORIGINAL
failure={
    'result':'FAIL','stage':'G1_FLAIL_r4','session':SESSION,'recorded_at':NOW,
    'host_pid':33848,'host_started_at':'2026-11-15T12:29:15+08:00',
    'crash_at':datetime.fromtimestamp((W/'logs/host_crash_r4.txt').stat().st_mtime,timezone(timedelta(hours=8))).isoformat(),
    'client_error':'WinError 10054: remote host forcibly closed the connection',
    'host_exception':'EXCEPTION_ACCESS_VIOLATION (0xc0000005)',
    'failing_operation':'scene.rigidbody_world.point_cache.use_disk_cache = True',
    'phase':'enable persistent disk cache before first r4 save',
    'native_stack':['blender::ptcache_filepath','blender::BKE_ptcache_id_clear','blender::BKE_ptcache_toggle_disk_cache','blender::rna_Cache_toggle_disk_cache'],
    'save_call_reached':False,'work_file_changed':False,'work_sha256':sha(work),
    'in_memory_edits_lost':True,'saved_work_reopen_verified':False,
    'persistent_disk_cache_verification_completed':False,
    'process_absent_on_single_post_failure_snapshot':True,
    'blender_restarted_after_failure':False,'additional_blender_started':False,
    'no_wait_sleep_or_process_polling':True,'running_lock_untouched':True,
    'host_logs':[
        {'path':str(p.relative_to(W)),'sha256':sha(p)} for p in [
            W/'logs/mcp_host_20261115_122912.log',W/'logs/mcp_host_20261115_122912.log.err',W/'logs/host_crash_r4.txt']
    ],
    'evidence_boundary':'Host stack identifies disk-cache toggle as crash site; deeper root cause has not been investigated. No save, bake, reopen, final film or G5 pass is claimed.'
}
write('qa/host_failure.json',failure)
write('qa/flail_bake.json',{
    'session':SESSION,'result':'FAIL','bake_completed':False,
    'persistent_disk_cache_verification_completed':False,
    'saved_work_reopen_verified':False,'saved_work_modified':False,
    'initial_work_sha256':ORIGINAL,'final_work_sha256':sha(work),
    'reason':'启用磁盘缓存时宿主 EXCEPTION_ACCESS_VIOLATION；保存语句尚未执行。',
    'host_failure':'qa/host_failure.json'
})
setup=json.loads((W/'qa/flail_setup.json').read_text(encoding='utf-8'))
setup.update({'result':'INCOMPLETE','evidence_scope':'unsaved runtime before host crash',
              'saved_work_contains_setup':False,'initial_keyframe_visuals_reviewed':True,
              'visual_review_completed':False,'note':'本记录说明崩溃前内存场景；磁盘工作件仍为原 r2 副本，不含这些修改。'})
write('qa/flail_setup.json',setup)
furniture=json.loads((W/'qa/furniture_break.json').read_text(encoding='utf-8'))
furniture.update({'result':'INCOMPLETE','evidence_scope':'unsaved runtime contact-triggered simulation',
                  'saved_work_contains_fracture':False,'post_bake_contact_verification_completed':False,
                  'all_fractures_visually_verified':False,
                  'note':'7 件为内存解算的接触触发记录；尚未完成固定事件时间轴复烘焙、碎裂视觉验收或持久化，不作为交付通过证据。'})
write('qa/furniture_break.json',furniture)
write('qa/K2_006A01_g1_flail_collision_summary.json',{
    'session':SESSION,'result':'NOT_RUN','hits':None,'frames_checked':0,
    'reason':'宿主崩溃，逐帧胶囊体穿插验收尚未执行；不得将未执行写成 hits=0。',
    'script':'work/r4_collision_review.py','script_executed':False
})
with (W/'qa/K2_006A01_g1_flail_collision_frames.csv').open('w',encoding='utf-8',newline='') as f:
    csv.writer(f).writerow(['frame','time_s','actor','radius','min_clearance','obstacle','hit'])
write('qa/camera_vs_ref.json',{
    'session':SESSION,'result':'INCOMPLETE','evidence_scope':'live scene inspected before crash; no r4 final film',
    'film_camera_class':'oblique_perspective_follow','is_straight_down_ortho':False,
    'camera':'K2G1_Camera','type':'PERSP','lens_mm':50.0,'sensor_width_mm':36.0,
    'frame_1_position':[19.799999237060547,-3.4000000953674316,14.449999809265137],
    'frame_1_rotation_radians':[0.6738842129707336,-1.986227360362136e-08,-0.17985352873802185],
    'camera_modified':False,'final_side_by_side_completed':False,
    'reference_difference':'r2 原斜俯视透视跟拍保持；原参考布局、人物尺度与本场景差异仍存在，未因本轮扩大修改范围。'
})
write('qa/g5_playback.json',{
    'session':SESSION,'result':'NOT_RUN','performed':False,
    'silent_playback':{'performed':False,'reason':'本轮成片未生成，宿主崩溃后按停止条件收尾。'},
    'player':r'C:\Users\Administrator\AppData\Local\Microsoft\WinGet\Links\ffplay.exe',
    'command':None,'argv':[],'muted':False,'wall_clock_sec':0,
    'start_local':None,'end_local':None,'timezone':'Asia/Shanghai',
    'start_screenshot':None,'end_screenshot':None,'ffplay_started_by_this_session':False,
    'script_sha256_before':'6fd0c55999ce09cf561c4f27699f5eab061b8d585af0b12a95144a26208ef97d',
    'script_sha256_after':sha(W/'ref/run_live_playback.py'),
    'script_executed':False,'script_modified':False
})
write('qa/greybox_review.json',{
    'session':SESSION,'result':'FAIL','failure':'qa/host_failure.json',
    'silent_playback':{'performed':False},'small_screen_final_review':{'performed':False},
    'final_keyframes_contact_review':{'performed':False},
    'preliminary_hand_frames_reviewed':[1,24,60,106],
    'preliminary_frames_scope':'hand setup only, before furniture fracture preparation',
    'image_texture_nodes_at_runtime':0,'final_film_created':False,
    'persistent_disk_cache_verification_completed':False,'saved_work_reopen_verified':False
})

before=json.loads((W/'qa/base_sha_before.json').read_text(encoding='utf-8'))
after=json.loads((W/'qa/base_sha_after.json').read_text(encoding='utf-8'))
frozen=json.loads((W/'qa/frozen_inputs_after.json').read_text(encoding='utf-8'))
status=f'''# K2_006A01 G1_FLAIL_r4 阶段状态

结果：FAIL。启用磁盘缓存时宿主崩溃，按停止条件立即结束 Blender 操作；未重开宿主，未继续渲染。

- session：{SESSION}
- stage：G1_FLAIL_r4；hop=1。
- 会话起点：{START}；记录时间：{NOW}（Asia/Shanghai）。
- 工作目录：{W}

事实：宿主 33848 在设置 `point_cache.use_disk_cache = True` 时发生 `EXCEPTION_ACCESS_VIOLATION (0xc0000005)`，客户端收到 `WinError 10054`。本次崩溃调用栈为 `ptcache_filepath → BKE_ptcache_id_clear → BKE_ptcache_toggle_disk_cache → rna_Cache_toggle_disk_cache`。故障位于磁盘缓存切换，保存语句尚未执行；更深层根因未核验。证据为 `qa/host_failure.json`、`logs/host_crash_r4.txt` 及原 MCP 日志。

磁盘工作件仍是开工 r2 副本，SHA256：`{sha(work)}`。本轮改动没有保存进工作件，不能交付为 r4 成品。未使用 r3 工作件，也未新开第二份 Blender。

已完成的局部工作及边界：

- 开工工作件 SHA 匹配；母版与指定 r2/r3/r1/G1_PHYS 文件、参考片及 G5 脚本开工和收尾 SHA 均匹配，具体见 `qa/base_sha_before.json`、`qa/base_sha_after.json`、`qa/frozen_inputs_before.json`、`qa/frozen_inputs_after.json`。
- 崩溃前内存场景中，手柄父级改为 `GP_HeroRig/R4_Hand_R`，原角色右手网格通过真实变形骨骼抡动；握持高度 0.85–1.09 米，开场 0.97 米；270 帧最大手骨附着误差约 0.00000676 米。链节和球未加位置关键帧，链长、13 个 Bullet 约束、3kg 球质量及原路线、相机动画保持。保留 `work/r4_hand_setup.py` 与 `qa/flail_setup.json`。
- 仅手部修改的初轮解算在 F105 接触授权墙；`qa/hand_f001.png`、`hand_f024.png`、`hand_f060.png`、`hand_f106.png` 已实际查看，握持从手部读出。这些图片早于家具碎裂设置，不能冒充最终全片。
- 原家具网格已在内存中切成碎块；动态探针实际触发 7 件：DESK_WORK.001 F13、MONITOR_DESK.002 F23、CHAIR_OFFICE.002 F26、CHAIR_OFFICE.003 F44、DESK_WORK.002 F48、DESK_EXEC.001 F66、CHAIR_OFFICE.004 F239。未接触家具保持完整显示。该轮墙首次接触为 F101（3.333秒）；固定事件时间轴复烘焙及视觉验收尚未执行，不作最终命中与碎裂 PASS。证据见 `qa/furniture_break.json`、`qa/contact_release_trajectory.json`。
- 实际操作只发生在 r4 树和本任务已起 MCP；没有更改 CONFIG、保护目录、RUNNING.lock、官方 G5 脚本，没有上传、发布、Seedance、G2/G3 甩击或 0–40s 拼接。

未完成的硬门：磁盘缓存烘焙及持久化、保存重开验证、家具碎裂视觉验收、逐帧穿插检查、最终俯视及并排图、9秒270帧成片、G5 实时静音回放。穿插摘要 `hits=null`、CSV 仅表头表示未运行，不能解释为零穿插；G5 performed=false，本会话未启动 ffplay。缺失 PNG 和视频不制造占位证据。

后续交接：本阶段按故障条件停止，由 runner 执行既有完成通知。须以新的明确阶段安排先处理 Blender 5.2.1 刚体磁盘缓存切换崩溃，再考虑从已核 r2 副本重新执行；本会话不重启、不续旧会话。本轮保留脚本、参考提帧、原始探针和故障日志供审阅。

官方校验：将执行 `_runner/validate_exit.ps1`，预期因未完成硬门保持 FAIL；以 `EXIT_G1_FLAIL_r4.validation.json` 为最终机器校验输出。runner finally 再次覆写该校验文件属于既定流程。
'''
(W/'STATUS.md').write_text(status,encoding='utf-8')
assert '?' not in (W/'STATUS.md').read_text(encoding='utf-8')

brief=(W/'BRIEF.md').read_text(encoding='utf-8')
begin=brief.index('## 6. 当前 / 下一步')
end=brief.index('## 7. 软注',begin)
brief=brief[:begin]+'''## 6. 当前 / 下一步
- 当前：r4 本会话 FAIL。手部修订及家具接触触发仅在内存完成；启用刚体磁盘缓存时宿主 EXCEPTION_ACCESS_VIOLATION，MCP WinError 10054。保存语句未执行，工作件 SHA 仍为 d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2。已按停止条件停止，不重开 Blender。
- 交接：STATUS.md、qa/host_failure.json、logs/host_crash_r4.txt、现有 MCP 日志及 EXIT_G1_FLAIL_r4.json；局部脚本、手部预览和接触记录只供诊断，不作 PASS。固定时轴复烘焙、持久化重开、全片和 G5 均未完成。
- 下一步：由派活方按 FAIL 核收并另定新阶段，优先处理磁盘缓存切换崩溃；本会话不继续、不上传、不发布，不开 G2/G3、Seedance 或再拼。

'''+brief[end:]
(W/'BRIEF.md').write_text(brief,encoding='utf-8')

required=[
 ('全片视频','out/K2_006A01_g1_flail_L7.mp4'),('flail_setup','qa/flail_setup.json'),('flail_bake','qa/flail_bake.json'),('furniture_break','qa/furniture_break.json'),
 ('穿插摘要','qa/K2_006A01_g1_flail_collision_summary.json'),('穿插逐帧','qa/K2_006A01_g1_flail_collision_frames.csv'),
 ('俯视S01','out/K2_006A01_g1_flail_top_S01.png'),('俯视S02','out/K2_006A01_g1_flail_top_S02.png'),('俯视S03','out/K2_006A01_g1_flail_top_S03.png'),('俯视总览','out/K2_006A01_g1_flail_top_overview.png'),
 ('并排S01','out/compare/K2_006A01_g1_flail_S01_sidebyside.png'),('并排S02','out/compare/K2_006A01_g1_flail_S02_sidebyside.png'),('并排S03','out/compare/K2_006A01_g1_flail_S03_sidebyside.png'),
 ('greybox_review','qa/greybox_review.json'),('camera_vs_ref','qa/camera_vs_ref.json'),('g5_playback','qa/g5_playback.json'),('g5_start','qa/g5_playback/start.png'),('g5_end','qa/g5_playback/end.png'),
 ('工作复制件','work/K2_006A01_greybox_g1_flail.blend'),('母文件开工前 SHA','qa/base_sha_before.json'),('母文件收尾后 SHA','qa/base_sha_after.json'),('阶段状态','STATUS.md')]
extras=[('宿主故障','qa/host_failure.json'),('宿主崩溃日志','logs/host_crash_r4.txt'),('MCP stdout','logs/mcp_host_20261115_122912.log'),('MCP stderr','logs/mcp_host_20261115_122912.log.err'),('冻结输入收尾','qa/frozen_inputs_after.json'),('手部预览F001','qa/hand_f001.png'),('手部预览F060','qa/hand_f060.png'),('接触探针','qa/contact_release_trajectory.json')]
evidence=[{'check':check,'path':str(W/path),'sha256':sha(W/path),'status':'exists_diagnostic_only' if (W/path).is_file() else 'missing_not_produced'} for check,path in required+extras]
assert not (W/'EXIT_G1_FLAIL_r4.json').exists(), 'Do not overwrite an existing EXIT'
write('EXIT_G1_FLAIL_r4.json',{
    'result':'FAIL','session':SESSION,'stage':'G1_FLAIL_r4','hop':1,'created_at':NOW,
    'session_start':START,'base_sha_before':before,'base_sha_after':after,
    'failure':'Host EXCEPTION_ACCESS_VIOLATION during disk-cache toggle before save; work remains original r2 copy.',
    'persistent_disk_cache_verification_completed':False,'saved_work_reopen_verified':False,
    'g5_completed':False,'evidence':evidence,
    'missing_required':[path for check,path in required if not (W/path).is_file()],
    'frozen_inputs_unchanged':True,'host_restarted_after_crash':False,'running_lock_untouched':True
})
print(json.dumps({'result':'FAIL','session':SESSION,'exit':str(W/'EXIT_G1_FLAIL_r4.json'),'required_evidence_rows':len(required),'missing_required':sum(not (W/p).is_file() for _,p in required),'work_sha256':sha(work),'status_utf8_readback_ok':True},ensure_ascii=False))
