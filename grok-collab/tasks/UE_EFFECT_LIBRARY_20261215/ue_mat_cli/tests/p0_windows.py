"""Windows 下用标准库重放 selftest.sh 的 P0 用例。保留输入、输出和逐条退出码。"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


class Suite:
    def __init__(self, cli, out):
        self.cli, self.out = cli, out
        self.env = os.environ.copy()
        self.env.pop("UE_MAT_CONFIG", None)
        self.env.update(PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1", PYTHONIOENCODING="utf-8",
                        HOME=str(out), USERPROFILE=str(out), TEMP=str(out), TMP=str(out), TMPDIR=str(out))
        self.results = []

    def run(self, name, command, *args, code=0, contains=(), env=None):
        argv = command.split() + list(map(str, args))
        proc = subprocess.run([sys.executable, "-B", str(self.cli), *argv], cwd=self.out,
                              env={**self.env, **(env or {})}, stdin=subprocess.DEVNULL,
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding="utf-8")
        (self.out / (name + ".txt")).write_text(proc.stdout, encoding="utf-8")
        missing = [item for item in contains if item not in proc.stdout]
        self.check(name, proc.returncode == code and not missing and "Traceback (" not in proc.stdout,
                   argv=argv, expected=code, exit=proc.returncode, missing=missing)

    def check(self, name, passed, **data):
        self.results.append(dict(name=name, ok=bool(passed), **data))
        if not passed:
            print("FAIL", name, data)

    def help_and_config(self):
        for command in ("", "install", "update", "doctor", "log check", "log sync", "qc check",
                        "record build", "record ledger", "asset index", "asset list", "asset pull",
                        "asset clean", "render sizes"):
            self.run("help_" + (command or "main").replace(" ", "_"), command, "--help",
                     contains=["ue-mat"])
        self.run("version", "--version", contains=["ue-mat "])
        root = self.out
        ro, rw, local = root / "source", root / "shared", root / "localdisk"
        for d in (ro, rw, local):
            d.mkdir()
        (ro / "sample.zip").write_bytes(b"x")
        cfg, temp = root / "local.config.json", local / "ue_tmp"
        config = dict(member_alias="tester", ue_editor_path="<ue_editor_path>", repo_root="<repo_root>",
                      nas_readonly_source=str(ro), nas_writable_index_root=str(rw / "index"),
                      local_temp_project_dir="<local_temp_project_dir>", output_root=str(root / "out"),
                      usage_logs_branch="ue-usage-logs", usage_logs_remote="origin")
        save(cfg, config)
        opts = ["--config", cfg, "--non-interactive"]
        self.run("doctor_missing", "doctor", *opts, code=1, contains=["请先问制作人", "FAIL"])
        self.run("install_missing", "install", *opts, "--dry-run", contains=["请先问制作人"])
        self.run("install_unc", "install", *opts, "--dry-run", "--temp-dir",
                 "//example.invalid/share/tmp", code=2, contains=["UNC"])
        self.run("doctor_source", "doctor", *opts, "--temp-dir", ro / "tmp",
                 code=2, contains=["nas_readonly_source"])
        self.run("install_local", "install", *opts, "--dry-run", "--temp-dir", temp)
        self.check("dry_run_unchanged", read(cfg) == config and not temp.exists())
        self.run("doctor_save", "doctor", *opts, "--temp-dir", temp, contains=["已把本机临时解压目录写入"])
        config["local_temp_project_dir"] = str(temp)
        self.check("local_path_saved", read(cfg) == config)
        self.run("update_reuse", "update", *opts, "--dry-run", contains=["dry-run"])
        self.run("doctor_env", "doctor", "--non-interactive", env={"UE_MAT_CONFIG": str(cfg)},
                 contains=["环境变量 UE_MAT_CONFIG"])
        self.run("install_preview", "install", *opts, "--dry-run", "--source-dir", root / "pack",
                 "--dest-root", root / "skills", contains=["-SourceDir", "-DestRoot"])
        self.run("update_preview", "update", "--config", cfg, "--dry-run", contains=["dry-run"])
        self.check("no_install", not (root / "skills").exists() and read(cfg) == config)

    def logs(self):
        good = dict(member_alias="tester", date="2026-12-29", project="K2", asset_id="K2-20261229-01",
                    stage_reached="delivered", duration_minutes=95, qc_summary="自动检查全部通过",
                    assets_used=[dict(type="scene", id="SCN-01"), dict(type="character", id="CHR-01")],
                    rounds=dict(schematic=1, layout=2, final=1), outcome="pass", skill_version="0.1.0",
                    blockers=["layout 第二轮调整了镜头高度"], lesson_learned="先锁体型再改动作")
        save(self.out / "log_ok.json", good)
        save(self.out / "log_bad.json", dict(good, lesson_learned="参考 https://example.invalid/doc"))
        common = ["--config", "local.config.json", "--input"]
        for action, dry in [("check", []), ("sync", ["--dry-run"])]:
            self.run(action + "_ok", "log " + action, *common, "log_ok.json", *dry,
                     contains=["脱敏检查通过", "没有写入远端"])
            self.run(action + "_bad", "log " + action, *common, "log_bad.json", *dry, code=1,
                     contains=["脱敏拦截"])
        self.run("check_fields", "log check", *common, "log_ok.json", "--", "--outcome", "rework",
                 contains=['"outcome": "rework"'])

    def qc(self):
        frames = [dict(f=f, red_back=0, blue_back=0, red_speed=1., blue_speed=1., blue=6, spread_cm=300,
                       left_pct=30, fire=2, stopped=0, no_pair=0, red_fire=2, stopped_red=0, empty_attack=0,
                       front_cm=1000 - f * 2, truck_visible=1, top=400, bottom=900, bad_gun=0, muzzle_cm=.01)
                  for f in range(120)]
        segments = [dict(start=t, end=t + 60, dy=dy, ref_dy=1., visible=6, ref_visible=6, lanes=[1., mid, 1.])
                    for t, dy, mid in ((0, 1., 1.), (60, 1.05, .95))]
        data = dict(frames=dict(fps=30, n=len(frames), frames=frames),
                    events=dict(segments=segments, gates=[dict(frame=30, gate=2, entered=3, actual=6)],
                                gate_balance_errors=0, unhit=0, shrink_exits=0, tail_frames=60),
                    spec=dict(combat_end=110, waves=[[10, 40], [60, 90]], safe=[192, 1440], max_muzzle_cm=.1,
                              min_hold_s=1.5, global_scale=1., original_paths=[], min_retained=50),
                    assets=dict(scales=[[1, 1, 1]], global_scale=1., building_meshes=["/Game/Env/House"],
                                material_paths=["/Game/Env/Road"], batch_tint_count=0, retained_objects=80,
                                post_2d_count=0))
        save(self.out / "normalized.json", dict(**data["frames"], **data["events"], spec=data["spec"],
                                               assets=data["assets"], name="normalized"))
        for mode in ("full", "incomplete", "bad"):
            folder = self.out / mode
            folder.mkdir()
            if mode == "bad":
                frames[20]["empty_attack"] = 1
                data["assets"]["building_meshes"].append("/Engine/BasicShapes/Cube.Cube")
            for key, values in data.items():
                if mode != "incomplete" or key == "frames":
                    save(folder / (key + ".json"), values)
        self.run("qc_full", "qc check", "--run-dir", "full", "--report-dir", "qc_out", code=3)
        self.run("qc_bad", "qc check", "--run-dir", "bad", "--out-json", "bad.json", "--out-md", "bad.md",
                 code=1)
        self.run("qc_missing", "qc check", "--export-dir", "incomplete", code=3)
        opts = [a for key in data for a in ("--" + key, "full/" + key + ".json")]
        self.run("qc_split", "qc check", *opts, "--name", "split-inputs", code=3, contains=["split-inputs"])
        self.run("qc_normalized", "qc check", "--input", "normalized.json", code=3)
        self.run("qc_input_error", "qc check", "--run-dir", "absent", code=2, contains=["导出目录不存在"])
        for prefix, verdict, status, ids in (("qc_out/qc_report", "INCOMPLETE", "数据不足", ["Q06", "Q14", "Q16"]),
                                             ("bad", "FAIL", "FAIL", ["Q09", "Q22"])):
            report = read(self.out / (prefix + ".json"))
            actual = [c["id"] for c in report["checks"] if c["status"] == status]
            self.check("report_" + verdict, report["verdict"] == verdict and actual == ids
                       and (self.out / (prefix + ".md")).stat().st_size > 0, ids=actual, counts=report["counts"])

    def record(self):
        args = []
        for name, stage, start, end in (("schematic", "示意图", "10:00", "10:25"),
                                        ("layout", "layout", "11:00", "11:40"),
                                        ("final", "成片", "13:00", "14:10")):
            folder = self.out / "rounds" / name
            folder.mkdir(parents=True)
            args.extend(["--round", stage + "=rounds/" + name])
            for key, time, suffix in (("start", start, "start"), ("end", end, "exit")):
                (folder / ("_exec_" + suffix + ".txt")).write_text(f"{key}=2026-12-29T{time}:00+08:00\n")
            completed = "completed=2026-12-29T14:12:00+08:00\n" if name == "final" else ""
            (folder / "EXIT.txt").write_text("result=PASS\n" + completed)
        first = self.out / "rounds" / "schematic"
        (first / "_exec.err").write_text("log\ntokens used 12,345\n")
        quote = "动线可以，救人点再靠近房子"
        (first / "BRIEF.md").write_text(f"浩洋看过示意图后原话：\n> 「{quote}」\n", encoding="utf-8")
        (self.out / "spec_card.md").write_text("# 规格卡\n- 时长 45 秒\n", encoding="utf-8")
        artifacts = self.out / "artifacts"
        artifacts.mkdir()
        for aspect in ("9x16", "16x9"):
            (artifacts / f"final_{aspect}.mp4").write_bytes(b"v")
        common = ["--config", "local.config.json", "--asset-id"]
        self.run("record_full", "record build", *common, "K2-20261229-01", "--project", "K2", *args,
                 "--spec-card", "spec_card.md", "--qc-report", "qc_out/qc_report.json",
                 "--artifacts-dir", "artifacts", "--out-dir", "record_out")
        self.run("record_default", "record build", *common, "K2-20261229-02", "--round", "layout=rounds/layout")
        self.run("record_missing", "record build", "--asset-id", "K2-20261229-03", "--round", "layout=absent",
                 "--out-dir", "unused", code=2, contains=["轮次目录不存在"])
        folder = self.out / "record_out"
        evidence = read(folder / "K2-20261229-01_证据.json")
        doc = (folder / "K2-20261229-01_制作档案.md").read_text(encoding="utf-8")
        rows = evidence["rounds"]
        self.check("record_details", evidence["board"]["Codex分钟"] == "135.00" and len(rows) == 3
                   and rows[0]["runs"][0]["tokens"] == 12345 and rows[-1]["delivered"].endswith("14:12:00")
                   and all(x in doc for x in [quote, "45 秒", "final_9x16", "final_16x9", "INCOMPLETE"]))
        hashes = evidence["document_sha256"]
        self.check("record_hashes", bool(hashes) and all(
            hashlib.sha256((self.out / path).read_bytes()).hexdigest() == digest for path, digest in hashes.items()))
        folder = self.out / "out" / "K2-20261229-02" / "制作档案"
        self.check("record_paths", (folder / "K2-20261229-02_制作档案.md").is_file()
                   and (folder / "K2-20261229-02_证据.json").is_file() and not (self.out / "unused").exists())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cli", type=Path, required=True, help="ue_mat.py 或所在目录")
    parser.add_argument("--out", type=Path, required=True, help="空的本地自测目录，保留证据")
    args = parser.parse_args()
    cli = args.cli / "ue_mat.py" if args.cli.is_dir() else args.cli
    if not cli.is_file():
        parser.error("找不到 ue_mat.py")
    root = args.out.resolve()
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from ue_mat_lib.config import validate_temp_dir
    ok, why = validate_temp_dir(root)
    if not ok:
        parser.error(why)
    root.mkdir(parents=True, exist_ok=True)
    if any(root.iterdir()):
        parser.error("请选择空目录，已有文件不会被覆盖")
    suite = Suite(cli.resolve(), root)
    suite.help_and_config()
    suite.logs()
    suite.qc()
    suite.record()
    failed = [item["name"] for item in suite.results if not item["ok"]]
    save(root / "summary.json", dict(cli=str(suite.cli), failed=failed, checks=suite.results))
    print(f"{len(suite.results)} 项，失败 {len(failed)} 项。{root / 'summary.json'}")
    return int(bool(failed))


if __name__ == "__main__":
    sys.exit(main())
