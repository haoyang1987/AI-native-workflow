#!/usr/bin/env bash
# ue-mat P0 自测。只在临时目录里跑，不碰团队包、不推送任何远端。
set -u
CLI_DIR="$(cd "$(dirname "$0")/.." && pwd)"
T="$(mktemp -d)" || exit 1
UE="$CLI_DIR/ue_mat.py"
export HOME="$T/home"; mkdir -p "$HOME"
unset UE_MAT_CONFIG || true
cd "$T"
run() { echo; echo "\$ $*"; "$@" 2>&1; echo "[exit=$?]"; }

echo "===== 1. help"
run python3 "$UE" --help
for c in "install" "update" "doctor" "log check" "log sync" "qc check" "record build" "record ledger" "asset index" "asset list" "asset pull" "asset clean" "render sizes"; do
  echo; echo "\$ ue-mat $c --help"; python3 "$UE" $c --help >/dev/null 2>&1; echo "[exit=$?]"
done
run python3 "$UE" --version

echo; echo "===== 2. 准备测试配置"
mkdir -p "$T/nas_ro/KOA" "$T/nas_rw" "$T/localdisk"
echo x > "$T/nas_ro/KOA/sample.zip"
cat > "$T/local.config.json" <<EOF
{
  "member_alias": "tester",
  "ue_editor_path": "<ue_editor_path>",
  "nas_readonly_source": "$T/nas_ro/KOA",
  "nas_writable_index_root": "$T/nas_rw/index",
  "local_temp_project_dir": "<local_temp_project_dir>",
  "output_root": "$T/out",
  "repo_root": "<repo_root>",
  "usage_logs_branch": "ue-usage-logs",
  "usage_logs_remote": "origin"
}
EOF

echo; echo "===== 3. 首次运行：临时目录未配置（非交互）"
run python3 "$UE" doctor --config "$T/local.config.json" --non-interactive
run python3 "$UE" install --config "$T/local.config.json" --dry-run --non-interactive
echo "-- 传 UNC 路径应被拒绝"
run python3 "$UE" install --config "$T/local.config.json" --dry-run --non-interactive --temp-dir '//example.invalid/share/tmp'
echo "-- 传配置里的 NAS 只读源之下的目录应被拒绝"
run python3 "$UE" doctor --config "$T/local.config.json" --non-interactive --temp-dir "$T/nas_ro/KOA/tmp"
echo "-- dry-run 传合法本机目录：校验但不写入"
run python3 "$UE" install --config "$T/local.config.json" --dry-run --non-interactive --temp-dir "$T/localdisk/ue_tmp"
grep -n local_temp_project_dir "$T/local.config.json"
echo "-- 正式写入（doctor 带 --temp-dir）"
run python3 "$UE" doctor --config "$T/local.config.json" --non-interactive --temp-dir "$T/localdisk/ue_tmp"
grep -n local_temp_project_dir "$T/local.config.json"
echo "-- 之后复用，不再询问"
run python3 "$UE" update --config "$T/local.config.json" --dry-run --non-interactive
echo "-- 环境变量 UE_MAT_CONFIG"
UE_MAT_CONFIG="$T/local.config.json" python3 "$UE" doctor --non-interactive > "$T/doctor_env.txt" 2>&1; echo "[exit=$?]"; head -3 "$T/doctor_env.txt"

echo; echo "===== 4. install / update dry-run 命令拼装"
run python3 "$UE" install --config "$T/local.config.json" --dry-run --source-dir "$T/pack" --dest-root "$T/skills"
run python3 "$UE" update --config "$T/local.config.json" --dry-run

echo; echo "===== 5. log check"
cat > "$T/log_ok.json" <<'EOF'
{
  "member_alias": "tester",
  "date": "2026-12-29",
  "project": "K2",
  "asset_id": "K2-20261229-01",
  "stage_reached": "delivered",
  "assets_used": [{"type": "scene", "id": "SCN-01"}, {"type": "character", "id": "CHR-01"}],
  "rounds": {"schematic": 1, "layout": 2, "final": 1},
  "duration_minutes": 95,
  "qc_summary": "自动检查全部通过",
  "outcome": "pass",
  "blockers": ["layout 第二轮调整了镜头高度"],
  "lesson_learned": "先锁体型再改动作",
  "skill_version": "0.1.0"
}
EOF
python3 - "$T" <<'EOF'
import json, os, sys
t = sys.argv[1]
d = json.load(open(t + "/log_ok.json", encoding="utf-8"))
d["lesson_learned"] = "参考 https://example.invalid/doc 和 " + os.path.join(t, "work", "clip") + " 以及 token 字段"
json.dump(d, open(t + "/log_bad.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
EOF
run python3 "$UE" log check --config "$T/local.config.json" --input "$T/log_ok.json"
run python3 "$UE" log check --config "$T/local.config.json" --input "$T/log_bad.json"
run python3 "$UE" log sync --config "$T/local.config.json" --input "$T/log_ok.json" --dry-run
run python3 "$UE" log sync --config "$T/local.config.json" --input "$T/log_bad.json" --dry-run
echo "-- 字段用命令行补全"
run python3 "$UE" log check --config "$T/local.config.json" --input "$T/log_ok.json" -- --outcome rework

echo; echo "===== 6. qc check"
R="$T/run_K2-20261229-01"; mkdir -p "$R"
python3 - "$R" <<'EOF'
import json, sys, os
r = sys.argv[1]
n = 120
frames = []
for f in range(n):
    frames.append(dict(f=f, red_back=0, blue_back=0, red_speed=1.0, blue_speed=1.0, blue=6,
                       spread_cm=300, left_pct=30, fire=2, stopped=0, no_pair=0, red_fire=2, stopped_red=0,
                       empty_attack=0, front_cm=1000 - f * 2, truck_visible=1, top=400, bottom=900,
                       bad_gun=0, muzzle_cm=0.01))
json.dump({"fps": 30, "n": n, "frames": frames}, open(os.path.join(r, "frames.json"), "w"), ensure_ascii=False)
json.dump({"segments": [{"start": 0, "end": 60, "dy": 1.0, "ref_dy": 1.0, "visible": 6, "ref_visible": 6, "lanes": [1.0, 1.0, 1.0]},
                        {"start": 60, "end": 120, "dy": 1.05, "ref_dy": 1.0, "visible": 6, "ref_visible": 6, "lanes": [1.0, 0.95, 1.0]}],
           "gates": [{"frame": 30, "gate": 2, "entered": 3, "actual": 6}], "gate_balance_errors": 0,
           "unhit": 0, "shrink_exits": 0, "tail_frames": 60}, open(os.path.join(r, "events.json"), "w"))
json.dump({"combat_end": 110, "waves": [[10, 40], [60, 90]], "safe": [192, 1440], "max_muzzle_cm": 0.1,
           "min_hold_s": 1.5, "global_scale": 1.0, "original_paths": [], "min_retained": 50},
          open(os.path.join(r, "spec.json"), "w"))
json.dump({"scales": [[1, 1, 1]], "global_scale": 1.0, "building_meshes": ["/Game/Env/House"],
           "material_paths": ["/Game/Env/Road"], "batch_tint_count": 0, "retained_objects": 80, "post_2d_count": 0},
          open(os.path.join(r, "assets.json"), "w"))
EOF
run python3 "$UE" qc check --run-dir "$R" --report-dir "$T/qc_out"
echo "-- 制造不通过：空播攻击、基础几何体建筑"
python3 - "$R" "$T" <<'EOF'
import json, sys, os, shutil
r, t = sys.argv[1], sys.argv[2]
bad = os.path.join(t, "run_bad"); shutil.copytree(r, bad)
fr = json.load(open(os.path.join(bad, "frames.json")))
fr["frames"][20]["empty_attack"] = 1
json.dump(fr, open(os.path.join(bad, "frames.json"), "w"))
a = json.load(open(os.path.join(bad, "assets.json")))
a["building_meshes"].append("/Engine/BasicShapes/Cube.Cube")
json.dump(a, open(os.path.join(bad, "assets.json"), "w"))
inc = os.path.join(t, "run_incomplete"); os.makedirs(inc)
shutil.copy(os.path.join(r, "frames.json"), inc)
EOF
run python3 "$UE" qc check --run-dir "$T/run_bad" --out-json "$T/qc_bad.json" --out-md "$T/qc_bad.md"
run python3 "$UE" qc check --export-dir "$T/run_incomplete"
echo "-- 分开传四个文件"
run python3 "$UE" qc check --frames "$R/frames.json" --events "$R/events.json" --spec "$R/spec.json" --assets "$R/assets.json" --name split-inputs
echo "-- 单个规范化 JSON"
python3 - "$R" "$T" <<'EOF'
import json, sys, os
r, t = sys.argv[1], sys.argv[2]
d = json.load(open(os.path.join(r, "frames.json")))
d.update(json.load(open(os.path.join(r, "events.json"))))
d["spec"] = json.load(open(os.path.join(r, "spec.json")))
d["assets"] = json.load(open(os.path.join(r, "assets.json")))
d["name"] = "normalized"
json.dump(d, open(os.path.join(t, "qc_input.json"), "w"))
EOF
run python3 "$UE" qc check --input "$T/qc_input.json"
run python3 "$UE" qc check --run-dir "$T/does_not_exist"
ls -la "$T/qc_out"

echo; echo "===== 7. record build"
for s in schematic layout final; do mkdir -p "$T/rounds/$s"; done
printf 'start=2026-12-29T10:00:00+08:00\n' > "$T/rounds/schematic/_exec_start.txt"
printf 'end=2026-12-29T10:25:00+08:00\n' > "$T/rounds/schematic/_exec_exit.txt"
printf 'result=PASS\n' > "$T/rounds/schematic/EXIT.txt"
printf 'log\ntokens used 12,345\n' > "$T/rounds/schematic/_exec.err"
printf '# BRIEF\n\n浩洋看过示意图后原话：\n> 「动线可以，救人点再靠近房子」\n' > "$T/rounds/schematic/BRIEF.md"
printf 'start=2026-12-29T11:00:00+08:00\n' > "$T/rounds/layout/_exec_start.txt"
printf 'end=2026-12-29T11:40:00+08:00\n' > "$T/rounds/layout/_exec_exit.txt"
printf 'result=PASS\n' > "$T/rounds/layout/EXIT.txt"
printf 'start=2026-12-29T13:00:00+08:00\n' > "$T/rounds/final/_exec_start.txt"
printf 'end=2026-12-29T14:10:00+08:00\n' > "$T/rounds/final/_exec_exit.txt"
printf 'result=PASS\ncompleted=2026-12-29T14:12:00+08:00\n' > "$T/rounds/final/EXIT.txt"
printf '# 规格卡\n\n- 素材编号：K2-20261229-01\n- 时长：45 秒\n- 本次验证假设：示例\n' > "$T/spec_card.md"
mkdir -p "$T/artifacts"; echo v > "$T/artifacts/final_9x16.mp4"; echo v > "$T/artifacts/final_16x9.mp4"
run python3 "$UE" record build --config "$T/local.config.json" --asset-id K2-20261229-01 --project K2 \
  --round 示意图="$T/rounds/schematic" --round layout="$T/rounds/layout" --round 成片="$T/rounds/final" \
  --spec-card "$T/spec_card.md" --qc-report "$T/qc_out/qc_report.json" --artifacts-dir "$T/artifacts" \
  --out-dir "$T/record_out"
echo "----- 档案内容"
cat "$T/record_out/K2-20261229-01_制作档案.md"
echo "-- 默认输出目录取配置 output_root"
run python3 "$UE" record build --config "$T/local.config.json" --asset-id K2-20261229-02 --round layout="$T/rounds/layout"
echo "-- 错误：目录不存在"
run python3 "$UE" record build --asset-id K2-20261229-03 --round layout="$T/nope" --out-dir "$T/x"

echo; echo "===== 8. P1 帮助"
for c in "asset index" "asset list" "asset pull" "asset clean" "render sizes" "record ledger"; do run python3 "$UE" $c --help; done

echo; echo "===== 9. 残留检查"
cd "$CLI_DIR"
python3 "$CLI_DIR/tests/audit.py"
