"""汇总本轮 14 个关键时刻的同名尸潮实例实测位置，不重建未导出的帧。"""
import hashlib
import json
import math
import pathlib
import statistics
import sys

W = pathlib.Path(r"C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1")
Q = W / "qa"
GEO = Q / "scene_geometry.json"
EDITS = Q / "rg1_edits.json"
OUTPUT = Q / "horde_motion_samples.json"


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def span(values):
    return {"min": min(values), "max": max(values), "range": max(values)-min(values)}


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    geometry = json.loads(GEO.read_text(encoding="utf-8-sig"))
    edits = json.loads(EDITS.read_text(encoding="utf-8-sig"))
    frames = sorted(geometry["frames"], key=lambda r:r["frame"])
    assert len(frames) == 14
    by_frame = [{p["name"]:p for p in f["horde"]} for f in frames]
    first = by_frame[0]
    scouts = sorted(n for n in first if "前沿散兵" in n)[:4]
    others = sorted((n for n in first if n not in scouts), key=lambda n:(first[n]["location"][0],n))
    selected = scouts + [others[round(i*(len(others)-1)/15)] for i in range(16)]
    assert len(set(selected)) == 20
    parameters = {p["name"]:p for p in edits["parameters"]}
    intervals_all = []
    objects = []
    recycle_residuals = []
    for name in selected:
        samples = []
        for f,index in zip(frames,by_frame):
            actual = index[name]
            camera_x = f["camera"]["location"][0]
            samples.append({"frame":f["frame"],"time_s":f["time_s"],
                            "measured_object_fields":actual,
                            "camera_world_x_m":camera_x,
                            "relative_camera_x_m":actual["location"][0]-camera_x})
        intervals = []
        for a,b in zip(samples,samples[1:]):
            aa,bb = a["measured_object_fields"],b["measured_object_fields"]
            dt = b["time_s"]-a["time_s"]
            dx = bb["location"][0]-aa["location"][0]
            rel = b["relative_camera_x_m"]-a["relative_camera_x_m"]
            dz = bb["location"][2]-aa["location"][2]
            dr = bb["radius"]-aa["radius"]
            expected = parameters[name]["speed"]*dt
            recycle = rel < -40.0
            if recycle:
                classification = "循环回收的远端重入；不计为倒行"
                recycle_residuals.append(expected-rel)
            elif rel > 1e-6:
                classification = "关键时刻间相对相机沿正X推进"
            elif rel < -1e-6:
                classification = "关键时刻间相对相机负X变化；需单独解释"
            else:
                classification = "关键时刻间相对相机X变化低于阈值"
            interval = {"from_frame":a["frame"],"to_frame":b["frame"],
                        "from_time_s":a["time_s"],"to_time_s":b["time_s"],"dt_s":dt,
                        "world_dx_m":dx,"camera_world_dx_m":b["camera_world_x_m"]-a["camera_world_x_m"],
                        "relative_camera_dx_m":rel,"world_dz_m":dz,"radius_delta_m":dr,
                        "classification":classification,"recycle_reentry":recycle,
                        "declared_speed_mps":parameters[name]["speed"],
                        "parameter_only_expected_relative_dx_m":expected,
                        "measured_relative_dx_minus_parameter_m":rel-expected}
            if not recycle:
                interval["sample_interval_world_x_rate_mps"] = dx/dt
                interval["sample_interval_relative_x_rate_mps"] = rel/dt
            intervals.append(interval)
            intervals_all.append(interval)
        values = [r["measured_object_fields"] for r in samples]
        objects.append({"name":name,"declared_parameters":parameters[name],
                        "measured_fields_available":sorted(set().union(*(v.keys() for v in values))),
                        "sample_count":len(samples),"samples":samples,"intervals":intervals,
                        "measured_ranges":{"world_x_m":span([v["location"][0] for v in values]),
                                           "world_y_m":span([v["location"][1] for v in values]),
                                           "world_z_m":span([v["location"][2] for v in values]),
                                           "radius_m":span([v["radius"] for v in values])},
                        "recycle_interval_count":sum(x["recycle_reentry"] for x in intervals)})
    normal = [x for x in intervals_all if not x["recycle_reentry"]]
    recycled = [x for x in intervals_all if x["recycle_reentry"]]
    summary = {"selected_objects":len(objects),"keyframe_count":len(frames),
               "measured_samples":len(objects)*len(frames),"sample_intervals":len(intervals_all),
               "normal_sample_intervals":len(normal),"recycle_reentry_intervals":len(recycled),
               "normal_world_positive_x_intervals":sum(x["world_dx_m"]>1e-6 for x in normal),
               "normal_relative_positive_x_intervals":sum(x["relative_camera_dx_m"]>1e-6 for x in normal),
               "normal_relative_negative_x_intervals":sum(x["relative_camera_dx_m"] < -1e-6 for x in normal),
               "normal_sample_interval_world_x_rate_mps":span([x["sample_interval_world_x_rate_mps"] for x in normal]),
               "normal_sample_interval_relative_x_rate_mps":span([x["sample_interval_relative_x_rate_mps"] for x in normal]),
               "objects_with_measured_z_change":sum(o["measured_ranges"]["world_z_m"]["range"]>1e-6 for o in objects),
               "per_object_sampled_z_range_m":span([o["measured_ranges"]["world_z_m"]["range"] for o in objects]),
               "objects_with_measured_radius_change":sum(o["measured_ranges"]["radius_m"]["range"]>1e-6 for o in objects),
               "radius_change_note":"radius 为输入中的实测碰撞半径；未将它冒充网格 scale 或骨骼步态。"}
    if recycled:
        summary["recycle_relative_camera_dx_m"] = span([r["relative_camera_dx_m"] for r in recycled])
        summary["parameter_residual_of_recycle_m"] = span(recycle_residuals)
        summary["parameter_residual_note"] = "声明速度乘采样间隔，减实测相对位移所得；仅用于核对回收解释，不是实测连续路程。"
    report = {"session":geometry["session"],"stage":"RG1",
              "sources":[{"path":str(GEO),"sha256":sha(GEO),"role":"实际关键帧几何"},
                         {"path":str(EDITS),"sha256":sha(EDITS),"role":"编辑参数与机制说明"}],
              "selection_method":"固定选择名字排序的前四个前沿散兵，再按第1帧实测world X排序等距选择16个其他同名实例；后续时刻始终追踪相同20个名字。名字带前沿散兵不保证采样时正处前沿。",
              "keyframes":[{"frame":f["frame"],"time_s":f["time_s"]} for f in frames],
              "declared_animation_method":edits["animation_method"],
              "declared_settings":{"walk_action_found":edits["walk_action_found"],
                                   "approach_relative_speed_mps":edits["approach_relative_speed_mps"],
                                   "bob_range_m":edits["bob_range_m"],
                                   "ragged_front_gap_m":edits["ragged_front_gap_m"]},
              "recycle_classification_rule":"同名实例连续已导出关键时刻的相对相机X变化小于 -40 米时，与编辑记录中的缩小回收、远端重入机制相互印证，单列为循环回收；不把该大负跃迁统计为倒行，也不把跨回收的差值当成连续速度。",
              "summary":summary,"objects":objects,
              "facts":[f"20个同名实例在14个关键时刻产生280条实测位置记录、260个相邻样本区间；其中{len(recycled)}个区间具有远端重入的大负跃迁。",
                       f"排除上述回收区间后，{sum(x['relative_camera_dx_m']>1e-6 for x in normal)}/{len(normal)}个样本区间相对相机沿正X变化；这些数值来自实际导出位置相减。",
                       f"{summary['objects_with_measured_z_change']}/20个样本实例存在实测world Z变化，支持整体起伏确实发生；不由参数值直接推定实际最大振幅。"],
              "limitations":["仅14个关键时刻，最大相邻样本间隔为2秒；这不是全帧尸潮运动轨迹，不能据此断言任意中间帧速度或起伏极值。",
                             "第481帧为16.000秒交接位置，只作数据读取，不是本段额外渲染帧。",
                             "输入未导出 horde scale、rotation 或骨骼姿态，本文件不补造这些字段；逐帧碰撞结论由独立 collision summary 与 CSV 支持。",
                             "20个实例是可复现的审查样本，不代表对4441个实例全部运动区间的统计普查。",
                             "回收发生的精确帧、缩放过程和跨采样间隔的连续轨迹未由本文件重建；未将参数积分当成实测轨迹。",
                             "本文件仅记数值证据，不写视觉验收通过结论。"]}
    OUTPUT.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps({"path":str(OUTPUT),"sha256":sha(OUTPUT),"summary":summary},ensure_ascii=False,indent=2))


if __name__ == "__main__":
    main()
