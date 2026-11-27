"""根据本轮真实证据编写交付说明；官方验收仍由指定 PowerShell 脚本执行。"""
import argparse
import hashlib
import json
import math
import re
import sys
from fractions import Fraction
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')

W = Path(r'C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1')
SESSION = '01a1cee6-5aa6-7d22-9cfb-79363352b744'
REQUIRED = [
    ('片段成片', 'out/K2_007A01_rg1_S01-S04.mp4'),
    ('碰撞汇总', 'qa/K2_007A01_rg1_collision_summary.json'),
    ('逐帧碰撞表', 'qa/K2_007A01_rg1_collision_per_frame.csv'),
    ('十六秒结束相机', 'qa/camera_end_16s.json'),
    ('镜头与L3对照', 'qa/camera_vs_l3.json'),
    ('人数与L3对照', 'qa/squad_vs_l3.json'),
    *[(f'{shot}俯视动线', f'out/K2_007A01_rg1_top_{shot}.png') for shot in ['S01', 'S02', 'S03', 'S04']],
    ('俯视总览', 'out/K2_007A01_rg1_top_overview.png'),
    *[(f'{shot}同期画面对照', f'out/compare/K2_007A01_rg1_{shot}_sidebyside.png') for shot in ['S01', 'S02', 'S03', 'S04']],
    ('灰模审阅', 'qa/greybox_review.json'),
    ('实时静音回放', 'qa/g5_playback.json'),
    ('回放开始截图', 'qa/g5_playback/start.png'),
    ('回放结束截图', 'qa/g5_playback/end.png'),
    ('RG1工作副本', 'work/K2_007A01_rerender_rg1.blend'),
    ('源副本初始核验', 'qa/src_copy_sha_before.json'),
    ('输入初始SHA', 'qa/base_sha_before.json'),
    ('输入收尾SHA', 'qa/base_sha_after.json'),
    ('交付说明', 'STATUS.md'),
]
EXTRA = [
    'qa/fbx_action_inspection.json', 'qa/material_checks.json',
    'qa/encode_rg1.py', 'qa/encode_record.json', 'qa/encode_stderr.log',
    'qa/make_motion_samples.py',
    'qa/media_probe.json', 'qa/frames_sha256.json', 'qa/collision_scope.json',
    'qa/geometry_proofs.json', 'qa/asset_inspection.json', 'qa/rg1_edits.json',
    'qa/readonly_trees_before.json', 'qa/readonly_trees_after.json',
    'qa/readonly_trees_comparison.json', 'qa/integrity_manifest.json',
    'qa/prepare_rg1.py', 'qa/render_rg1.py', 'qa/check_rg1_scene.py',
    'qa/geometry_proofs.py', 'qa/make_evidence_images.py',
    'qa/finish_integrity.py', 'qa/write_delivery.py',
    'qa/g5_playback/run_live_playback.py', 'qa/g5_playback/result.json',
    'qa/contact_sheet.png', 'qa/small_screen.png',
    'qa/image_evidence_manifest.json', 'qa/scene_geometry.json',
    'qa/render_batches.jsonl', 'qa/render_frame_integrity.json',
    'qa/horde_motion_samples.json', 'qa/runtime_cleanup.json',
]


def sha(path):
    with Path(path).open('rb') as handle:
        return hashlib.file_digest(handle, 'sha256').hexdigest()


def compact(value):
    return json.dumps(value, ensure_ascii=False, separators=(',', ':'))


def number(value):
    try:
        result = float(value)
        return result if math.isfinite(result) else None
    except (TypeError, ValueError):
        return None


def fps(value):
    try:
        return float(Fraction(str(value)))
    except (ValueError, ZeroDivisionError):
        return None


def load(relative, issues, required=True):
    path = W / relative
    if not path.is_file():
        if required:
            issues.append(f'缺少证据文件：{relative}')
        return None
    try:
        return json.loads(path.read_text(encoding='utf-8-sig'))
    except (OSError, ValueError) as error:
        issues.append(f'证据文件无法读取：{relative}；{error}')
        return None


def file_evidence(issues):
    rows = []
    missing = []
    for check, relative in REQUIRED:
        if relative == 'STATUS.md':
            continue
        path = W / relative
        if not path.is_file():
            missing.append(str(path))
            issues.append(f'缺少规定交付物：{relative}')
            continue
        try:
            rows.append({'check': check, 'path': str(path), 'sha256': sha(path)})
        except OSError as error:
            issues.append(f'交付物无法计算SHA：{relative}；{error}')
    for relative in EXTRA:
        path = W / relative
        if path.is_file():
            try:
                rows.append({'check': '补充证据或脚本', 'path': str(path), 'sha256': sha(path)})
            except OSError as error:
                issues.append(f'补充证据无法计算SHA：{relative}；{error}')
    listed = {row['path'] for row in rows}
    for path in sorted((W/'qa').rglob('*')):
        if path.is_file() and path.suffix.lower() in {'.json','.jsonl','.csv','.png','.py','.log'} and str(path) not in listed:
            rows.append({'check':'本轮补充记录','path':str(path),'sha256':sha(path)})
            listed.add(str(path))
    return rows, missing


def refresh_brief(phase, complete, issues, edits):
    path = W / 'BRIEF.md'
    with path.open('r', encoding='utf-8-sig', newline='') as handle:
        original = handle.read()
    if complete:
        current = 'RG1 的 0–16 秒成片、逐帧碰撞、俯视动线、同期画面对照、人数及相机证据、G5 实时静音回放均已完成。'
        current += '官方校验已返回 PASS。' if phase == 'validated' else '已整理候选交付，待官方校验。'
        next_step = '由 runner 执行或收取官方校验结果，再交 Jarvis 核收。本轮止于 G5；RG2、16 秒以后、Seedance、拼接及 K2_006A01 均未启动。'
    else:
        current = '本轮尚未满足 RG1 完整交付条件；已完成部分见 STATUS.md，EXIT 按 FAIL 记录。'
        next_step = '先处理 STATUS.md 所列缺项或失败项，再按 BRIEF 接续本阶段；不进入 RG2、Seedance、拼接或 K2_006A01。'
    section7 = f'- 当前：{current}\n- 下一步：{next_step}\n\n'
    section8 = (
        '- 31.8mm/45°/8.8m 是单目反推的一组可行解，不宣称还原原片真实内参。尸潮 200–380 的参考数量范围仍属假设，不作为本轮实际数量结论。\n'
        '- L3 留存软注为 S03 尸潮离小队略远于参考、S06 略近（量测口径不同）；S06 不在本轮范围，这两项不作 RG1 硬门。\n'
        '- 本轮已目视确认：建筑壳已去除，路外左侧仍有少量低矮路缘线条；未改相机。未将路外完全清空作为既成事实。\n'
        '- 尸潮动画方法及前端回收处理以本轮 qa/rg1_edits.json 和 STATUS.md 为准；C18 资产检索结果见 qa/asset_inspection.json。\n'
        '- 碰撞净空数值是算法证明的保守下界，不等于实际几何最小距离；本段纳入 8 个路缘和 14 个护栏，范围见 collision_scope.json。\n'
        '- MCP 超时 180s，重活分块；缓存结束须删除。接近 1.5 小时或约 150 次调用须在完整子交付处收尾；未完成不得写 PASS。\n'
    )
    updated, count7 = re.subn(r'(?m)(^## 7\.[^\r\n]*\r?\n)[\s\S]*?(?=^## 8\.)', lambda match: match[1] + section7, original, count=1)
    updated, count8 = re.subn(r'(?m)(^## 8\.[^\r\n]*\r?\n)[\s\S]*?(?=^## [0-9]+\.|\Z)', lambda match: match[1] + section8, updated, count=1)
    if count7 != 1 or count8 != 1:
        raise RuntimeError('BRIEF 第7或第8节未唯一匹配；未写入交付文件')
    with path.open('w', encoding='utf-8', newline='') as handle:
        handle.write(updated)


def main():
    parser = argparse.ArgumentParser(description='从实际证据编写 RG1 交付说明和 EXIT，不运行官方校验。')
    parser.add_argument('--phase', required=True, choices=['candidate', 'validated', 'fail'])
    args = parser.parse_args()
    if args.phase == 'validated':
        receipt_path = W / 'EXIT_RG1.validation.json'
        receipt = json.loads(receipt_path.read_text(encoding='utf-8-sig'))
        if receipt.get('verdict') != 'PASS':
            raise SystemExit('官方校验回执 verdict 不是 PASS，拒绝写入 validated 交付。')

    issues = []
    data = {name: load(relative, issues) for name, relative in {
        'probe': 'qa/media_probe.json',
        'collision': 'qa/K2_007A01_rg1_collision_summary.json',
        'camera': 'qa/camera_vs_l3.json',
        'end': 'qa/camera_end_16s.json',
        'squad': 'qa/squad_vs_l3.json',
        'review': 'qa/greybox_review.json',
        'g5': 'qa/g5_playback.json',
        'before': 'qa/base_sha_before.json',
        'after': 'qa/base_sha_after.json',
        'source': 'qa/src_copy_sha_before.json',
        'edits': 'qa/rg1_edits.json',
        'assets': 'qa/asset_inspection.json',
    }.items()}
    data['cleanup'] = load('qa/runtime_cleanup.json', issues, required=False)
    probe = data['probe'] or {}
    streams = probe.get('streams', [])
    videos = [stream for stream in streams if stream.get('codec_type') == 'video']
    audios = [stream for stream in streams if stream.get('codec_type') == 'audio']
    video = videos[0] if videos else {}
    duration = number(video.get('duration', probe.get('format', {}).get('duration')))
    spec = {'codec': video.get('codec_name'), 'duration_s': duration, 'frames': number(video.get('nb_frames')), 'fps': fps(video.get('avg_frame_rate', video.get('r_frame_rate'))), 'width': video.get('width'), 'height': video.get('height'), 'audio_streams': len(audios)}
    if not (len(videos) == 1 and spec['codec'] == 'h264' and duration is not None and abs(duration - 16) <= .08 and spec['frames'] == 480 and spec['fps'] == 30 and spec['width'] == 720 and spec['height'] == 900 and not audios):
        issues.append('媒体证据尚未确认 H.264、无音轨、16.000秒、480帧、30fps、720×900 的规定规格。')
    collision = data['collision'] or {}
    if not (collision.get('frames_checked') == 480 and collision.get('hits') == 0 and collision.get('horde_wall_hits') == 0 and number(collision.get('min_clearance_m')) is not None and collision['min_clearance_m'] >= 0):
        issues.append('480帧碰撞证据未完整通过，或碰撞数/净空下界不符合要求。')
    camera = data['camera'] or {}
    camera_metrics = ['max_location_delta_m', 'max_rotation_delta_deg', 'max_lens_delta_mm']
    camera_limits = {'max_location_delta_m': 1e-5, 'max_rotation_delta_deg': 1e-4, 'max_lens_delta_mm': 1e-5}
    camera_deltas_ok = all(number(camera.get(key)) is not None and 0 <= number(camera[key]) <= limit for key, limit in camera_limits.items())
    if not (camera.get('projection') == 'PERSP' and camera.get('camera_cut_count') == 0 and camera_deltas_ok and camera.get('samples')):
        issues.append('相机连续透视与数值对照证据不完整，或最大差值超过位置1e-5米、旋转1e-4度、焦距1e-5毫米的写入阈值。')
    end = data['end'] or {}
    if not (end.get('frame') == 481 and end.get('time_s') == 16 and all(key in end for key in ['location', 'rotation_euler_rad', 'lens_mm', 'sensor_width_mm', 'sensor_height_mm', 'sensor_fit', 'shift_x', 'shift_y'])):
        issues.append('第481帧、16.000秒的相机接续记录不完整。')
    squad = data['squad'] or {}
    if squad.get('match') is not True or squad.get('max_count_this_segment') != 4:
        issues.append('人数与 L3 的对照未确认一致，或本段最大人数不是4。')
    review = data['review'] or {}
    if review.get('hard_checks_passed') is not True or review.get('visual_review_completed') is not True:
        issues.append('灰模硬项或视觉审阅未确认完成。')
    g5 = data['g5'] or {}
    playback = g5.get('silent_playback', {})
    wall_clock = number(playback.get('wall_clock_sec', g5.get('wall_clock_sec')))
    muted = playback.get('muted', g5.get('muted'))
    if not (playback.get('performed') is True and wall_clock is not None and wall_clock >= 16 and muted is True):
        issues.append('G5 可见窗口、静音实时完整回放证据未确认完成。')
    before = data['before'] or {}
    after = data['after'] or {}
    if before.get('all_match') is not True or after.get('integrity_ok') is not True:
        issues.append('输入开工核验或收尾只读目录完整性证据未确认一致。')
    edits = data['edits'] or {}
    if edits.get('camera_changed') is not False or edits.get('squad_changed') is not False or edits.get('library_registered') is not False:
        issues.append('工作副本改动记录未确认保持相机、小队锁和正式资产库边界。')
    if args.phase == 'fail':
        issues.append('本次按 fail 阶段收尾；尚未宣告 RG1 完成。')
    evidence, missing = file_evidence(issues)
    issues = list(dict.fromkeys(issues))
    complete = not issues
    result = 'PASS' if complete else 'FAIL'
    conclusion = '结论：PASS。' if complete and args.phase == 'validated' else ('结论：全部规定自检已完成，待官方校验。' if complete else '结论：FAIL。本轮未满足完整交付条件。')

    lines = [conclusion, '', f'会话：`{SESSION}`。阶段：RG1，仅参考时间 0–16 秒，S01–S04。', '']
    if issues:
        lines += ['未完成或不一致项：', '', *['- ' + item for item in issues], '']
    lines += ['## 本轮事实', '', '媒体实测规格：`' + compact(spec) + '`。四段对应 S01 0–4秒、S02 4–8秒、S03 8–12秒、S04 12–16秒；本轮不含16秒后的渲染。', '', '视觉事实：第20、410帧的非实体门板锚点短暂遮挡部分队员，联系表保留真实画面；360×450小屏下门、武器文字偏淡，仅按占位锚点使用。', '']
    lines += [f"碰撞记录检查帧数 `{collision.get('frames_checked', '未记录')}`；`hits={collision.get('hits', '未记录')}`，`horde_wall_hits={collision.get('horde_wall_hits', '未记录')}`；净空保守下界 `min_clearance_m={collision.get('min_clearance_m', '未记录')}`，小队 `{collision.get('squad_min_clearance_m', '未记录')}`，尸潮 `{collision.get('horde_min_clearance_m', '未记录')}`。这些数值是算法证明的保守下界，不能表述为实际几何最小距离。", '', '本段实际障碍范围为8个路缘和14个护栏，共22项。道路内墙、实体门、家具沿用L3移除；路外街区在工作副本中隐藏。非实体玩法锚点及可行走地面排除，名单与胶囊包络依据见 collision_scope.json 和 geometry_proofs.json。', '']
    lines += ['镜头与 L3 的最大差值：`' + compact({key: camera.get(key) for key in camera_metrics}) + '`。', '', '| 分镜/采样 | 帧 | 位置差向量（米） | 旋转差向量（弧度） | 焦距差（毫米） |', '|---|---:|---|---|---:|']
    for sample in camera.get('samples', []):
        tag = {'start': '开始', 'still': '同期静帧', 'end': '结束'}.get(sample.get('sample'), sample.get('sample'))
        lines.append(f"| {sample.get('shot')}/{tag} | {sample.get('frame')} | `{compact(sample.get('location_delta_m'))}` | `{compact(sample.get('rotation_delta_rad'))}` | {sample.get('lens_delta_mm')} |")
    lines += ['', '16.000秒、第481帧的接续相机完整数值如下；包含位置、旋转、焦距、传感器和偏移：', '', '```json', json.dumps(end, ensure_ascii=False, indent=2), '```', '']
    lines += ['人数实际变化：`' + compact(squad.get('events_actual')) + '`；L3变化：`' + compact(squad.get('events_l3')) + '`；对照一致：`' + compact(squad.get('match')) + '`。0.65秒与13.65秒是语义拍点，沿用L3量化至第21帧与第411帧，即0.666667秒与13.666667秒；本段为1→2→4人，21.65秒的再增3人属于后续阶段。', '']
    lines += ['尸潮动画：' + str(edits.get('animation_method', '未记录')) + f" 数据记录的实例总数为 `{edits.get('instance_count', '未记录')}`，此值不是屏内同时可见人数。相对推进速度范围 `{compact(edits.get('approach_relative_speed_mps'))}` 米/秒，起伏范围 `{compact(edits.get('bob_range_m'))}` 米，前沿间距参数 `{compact(edits.get('ragged_front_gap_m'))}` 米。位置、朝向、速度及步幅相位按实例打散；近端缩小回收、远端重新进入的行为如实保留在动画记录中。", '']
    roadside = edits.get('roadside_edits', [])
    hidden_count = sum('隐藏' in str(item.get('action', '')) for item in roadside)
    ground_count = sum('路外空地' in str(item.get('object', '')) and '隐藏' not in str(item.get('action', '')) for item in roadside)
    lines += [f'路外处理：实际改动记录共{len(roadside)}项，其中隐藏街区物件{hidden_count}项，添加路外空地对象{ground_count}项。记录的编辑范围为RG1工作副本；相机是否改动记录为 `{compact(edits.get("camera_changed"))}`。源目录保持情况以本页SHA及只读目录核验结果为准，最终观感以本轮同期对照和视觉审阅记录为准。', '']
    lines += ['本轮已目视确认：建筑壳已去除，路外左侧仍有少量低矮路缘线条；未改相机。路外未完全清空，保留此软注。', '']
    material_checks = review.get('material_checks')
    if isinstance(material_checks, dict) and material_checks:
        lines += ['材质实测记录：`' + compact(material_checks) + '`。', '']
        texture_fact = '已记录ImageTexture节点数为0。' if material_checks.get('image_texture_nodes') == 0 else 'ImageTexture是否清零需按记录核对，当前规范字段未确认，待验证。'
        grey_fact = '已记录非灰阶材质数为0，材质均为灰阶。' if material_checks.get('non_grayscale_materials') == 0 else '灰阶材质的完整检查结果当前规范字段未确认，待验证。'
        lines += [texture_fact + grey_fact, '']
    else:
        lines += ['材质事实待验证：greybox_review.material_checks 尚未提供；不据此宣称无ImageTexture或材质全部为灰阶。', '']
    cleanup = data['cleanup']
    if cleanup is not None:
        lines += ['驱动命名空间清理记录：`' + compact(cleanup) + '`。该记录用于核对本轮结束时 `bpy.app.driver_namespace[\'k2_007_rg1\']` 的清除情况。', '']
    else:
        lines += ['驱动命名空间清理待验证：尚无 qa/runtime_cleanup.json 记录，不宣称清除已完成。', '']
    assets = data['assets'] if isinstance(data['assets'], list) else []
    lines += ['资产库命中：' + ('、'.join('`' + str(item.get('file')) + '`' for item in assets) or '未记录') + '。', '']
    if edits.get('walk_action_found') is False:
        lines += ['资产缺口：已查C18资产未发现可复用走路 action。本轮按授权使用现有骷髅代理的整体位移与轻微起伏，采用独立相位；未把它写成已复用骨骼走路动作。门、武器仍为L2占位锚点，UI/FX仅保留锚点，未登记到正式模块库。', '']
    else:
        lines += ['走路 action 检索结果：`' + compact(edits.get('walk_action_found')) + '`，具体以 asset_inspection.json 和 rg1_edits.json 为准。', '']
    lines += ['G5记录：`' + compact({'performed': playback.get('performed'), 'wall_clock_sec': wall_clock, 'muted': muted, 'player': playback.get('player', g5.get('player')), 'command': playback.get('command', g5.get('command'))}) + '`。开始与结束截图作为独立证据列在下表；视频探测、静帧和解码不替代此实时回放。', '', '母版及源文件SHA：', '', '| 文件身份 | 开工SHA256 | 收尾SHA256 |', '|---|---|---|']
    for key in ['mother_assembled', 'mother_modules', 'l3_work_blend', 'g1_film', 'g2_film']:
        lines.append(f'| `{key}` | `{before.get(key, "未记录")}` | `{after.get(key, "未记录")}` |')
    source = data['source'] or {}
    lines += ['', f"工作副本初始SHA256：`{source.get('copy_sha_at_start', '未记录')}`；当前SHA256：`{after.get('work_copy', '未记录')}`。只读目录元数据未变：`{after.get('readonly_trees_metadata_unchanged', '未记录')}`；会话开始后无新写：`{after.get('readonly_trees_no_writes_after_session_start', '未记录')}`。完整输入逐项SHA见 base_sha_before.json / base_sha_after.json。", '', '## 假设', '', '- 尸潮200–380的参考数量范围仍是假设，不冒充本轮实例数或屏内可见数。', '- 31.8mm焦距、45°俯角、离路面8.8m是一组可行的单目反推解，不宣称它们是原片真实相机内参。', '', '## 待验证与软注', '', '- Jarvis及后续人工QC仍待执行；本轮未取得后续实验数据，不据此宣告投放或成片效果。', '- L3历史软注：S03尸潮离小队略远于参考，S06略近，量测口径不同。它们不作RG1硬门；S06不属于本轮，未在此重新验证。', '- 本轮停止于G5。RG2、16秒以后的内容、Seedance、拼接及K2_006A01均未启动。', '', '## 交付路径与SHA256', '', '下列SHA256均从实际文件计算。STATUS自身摘要只写入EXIT，避免自引用；逐帧图像摘要以frames_sha256.json清单承载。', '', '| 证据 | 绝对路径 | SHA256 |', '|---|---|---|']
    for row in evidence:
        lines.append(f"| {row['check']} | `{row['path']}` | `{row['sha256']}` |")
    status = '\n'.join(lines) + '\n'
    if '\ufffd' in status or '???' in status:
        raise RuntimeError('中文回查发现替换字符或连续问号，拒绝写入交付。')

    refresh_brief(args.phase, complete, issues, edits)
    status_path = W / 'STATUS.md'
    status_path.write_text(status, encoding='utf-8', newline='\n')
    reread = status_path.read_text(encoding='utf-8')
    if reread != status or '\ufffd' in reread or '???' in reread:
        raise RuntimeError('STATUS的UTF-8回读不一致，未写EXIT。')
    evidence.append({'check': '交付说明', 'path': str(status_path), 'sha256': sha(status_path)})
    payload = {'result': result, 'session': SESSION, 'stage': 'RG1', 'base_sha_before': data['before'] or {}, 'base_sha_after': data['after'] or {}, 'evidence': evidence}
    if not complete:
        payload.update({'reason': 'incomplete_or_failed_checks', 'missing': missing, 'issues': issues})
    # EXIT 最后写入，一次打开、一份合法 JSON，无 BOM，无文档后缀。
    with (W / 'EXIT_RG1.json').open('w', encoding='utf-8', newline='\n') as handle:
        json.dump(payload, handle, ensure_ascii=False, indent=2)
    print(compact({'phase': args.phase, 'result': result, 'required_evidence_count': len(REQUIRED), 'actual_evidence_count': len(evidence), 'missing': missing, 'issues': issues, 'status_sha256': evidence[-1]['sha256']}))
    return 0 if complete else 1


if __name__ == '__main__':
    raise SystemExit(main())
