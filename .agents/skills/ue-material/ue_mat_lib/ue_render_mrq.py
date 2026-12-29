"""Entry point inside Unreal Editor only. Never create, edit or save a camera or sequence."""
import json
import os
from pathlib import Path
import traceback

import unreal


PLAN = Path(os.environ["UE_MAT_RENDER_PLAN"])
RESULT = PLAN.with_name("mrq_result.json")


def _finish(success, **details):
    try:
        RESULT.write_text(json.dumps(dict(success=bool(success), **details), ensure_ascii=False, indent=2),
                          encoding="utf-8")
    finally:
        unreal.EditorPythonScripting.set_keep_python_script_alive(False)


def _on_finished(executor, success):
    _finish(success, frames=FRAME_COUNT, bindings=BINDINGS)


def _object_path(package):
    return package + "." + package.rsplit("/", 1)[-1]


def _validate_cut(seq, camera, actor, world):
    """All root camera cuts must refer to the matching placed actor and cover the playback range."""
    tracks = seq.find_tracks_by_type(unreal.MovieSceneCameraCutTrack)
    if len(tracks) != 1:
        raise ValueError(camera + " 需要唯一的主 Camera Cuts 轨道")
    start, end = seq.get_playback_start(), seq.get_playback_end()
    if start >= end:
        raise ValueError(camera + " 播放范围为空")
    spans = []
    for section in tracks[0].get_sections():
        if not section.is_active():
            continue
        left = max(start, section.get_start_frame()) if section.has_start_frame() else start
        right = min(end, section.get_end_frame()) if section.has_end_frame() else end
        if left >= right:
            continue
        binding = seq.resolve_binding_id(section.get_camera_binding_id())
        targets = seq.locate_bound_objects(binding, world)
        if len(targets) != 1 or targets[0] != actor:
            raise ValueError("%s 第 %d 帧起的 Camera Cut 未绑定指定相机" % (camera, left))
        spans.append((left, right))
    cursor = start
    for left, right in sorted(spans):
        if left != cursor:
            raise ValueError("%s 第 %d 帧附近 Camera Cuts 有空档或重叠" % (camera, cursor))
        cursor = right
    if cursor != end:
        raise ValueError(camera + " Camera Cuts 未覆盖完整播放范围")
    rate = seq.get_display_rate()
    return start, end, rate.numerator, rate.denominator


def _render():
    global FRAME_COUNT, BINDINGS
    plan = json.loads(PLAN.read_text(encoding="utf-8"))
    world = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
    if world.get_path_name() != _object_path(plan["map"]):
        raise ValueError("启动关卡与计划不符 " + world.get_path_name())
    actors = unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors()
    cameras = {}
    for actor in actors:
        if isinstance(actor, unreal.CameraActor) and str(actor.get_folder_path()) == "70_CAM":
            key = "70_CAM/" + actor.get_actor_label(False)
            cameras.setdefault(key, []).append(actor)
    invalid = [j["camera"] for j in plan["jobs"] if len(cameras.get(j["camera"], [])) != 1]
    if invalid:
        raise ValueError("关卡相机缺失、未加载或重名 " + "、".join(invalid))

    queue = unreal.MoviePipelineQueue()
    timing = None
    BINDINGS = {}
    for item in plan["jobs"]:
        key = item["camera"]
        actor = cameras[key][0]
        sequence_path = _object_path(item["sequence"])
        seq = unreal.load_asset(sequence_path)
        if not isinstance(seq, unreal.LevelSequence) or seq.get_path_name() != sequence_path:
            raise ValueError("找不到定稿 Level Sequence " + sequence_path)
        current = _validate_cut(seq, key, actor, world)
        if timing is not None and current != timing:
            raise ValueError("三画幅播放帧范围或帧率不一致 " + key)
        timing = current
        BINDINGS[key] = {"actor": actor.get_path_name(), "sequence": sequence_path, "timing": timing}
        job = queue.allocate_new_job(unreal.MoviePipelineExecutorJob)
        job.job_name = key.split("/")[-1]
        job.map = unreal.SoftObjectPath(world.get_path_name())
        job.sequence = unreal.SoftObjectPath(sequence_path)
        config = job.get_configuration()
        output = config.find_or_add_setting_by_class(unreal.MoviePipelineOutputSetting)
        output.output_directory = unreal.DirectoryPath(path=Path(item["directory"]).as_posix())
        output.output_resolution = unreal.IntPoint(*item["size"])
        output.file_name_format = job.job_name + ".{frame_number}"
        output.override_existing_output = False
        config.find_or_add_setting_by_class(unreal.MoviePipelineDeferredPassBase)
        config.find_or_add_setting_by_class(unreal.MoviePipelineImageSequenceOutput_PNG)

    FRAME_COUNT = timing[1] - timing[0]
    subsystem = unreal.get_editor_subsystem(unreal.MoviePipelineQueueSubsystem)
    if subsystem.is_rendering():
        raise RuntimeError("当前编辑器正在渲染，已取消本次提交")
    executor = unreal.MoviePipelinePIEExecutor(subsystem)
    executor.on_executor_finished_delegate.add_callable_unique(_on_finished)
    # Keep Python and UE callback references alive after this startup script returns.
    unreal._ue_mat_mrq = (queue, executor, _on_finished)
    unreal.EditorPythonScripting.set_keep_python_script_alive(True)
    if hasattr(subsystem, "render_queue_instance_with_executor_instance"):
        subsystem.render_queue_instance_with_executor_instance(queue, executor)
    else:
        executor.execute(queue)


try:
    _render()
except Exception:
    _finish(False, error=traceback.format_exc())
