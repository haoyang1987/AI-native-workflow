"""最终三尺寸成片单文件 100 MB 硬限制。"""
import contextlib
import importlib.util
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

SKILL = Path(__file__).resolve().parents[1]
ROOT = SKILL.parents[2]
sys.path.insert(0, str(SKILL))

from ue_mat_lib import pool, video_size  # noqa: E402
import sync_usage_log as log  # noqa: E402

LIMIT = 100_000_000


def make_file(path, size):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "wb") as f:
        f.truncate(size)
    return path


def fixture():
    frames = [dict(f=f, red_back=0, blue_back=0, blue=2, spread_cm=10, left_pct=50,
                   fire=0, stopped=0, no_pair=0, empty_attack=0, front_cm=f,
                   white_span_px=5, truck_visible=True, top=25, bottom=75,
                   delta_luma=30, bad_gun=0, muzzle_cm=0) for f in range(4)]
    return dict(
        n=4, fps=2, frames=frames, shots=[], unhit=0, shrink_exits=0, tail_frames=1,
        gates=[dict(frame=0, gate=2, entered=1, actual=2)],
        segments=[dict(start=0, end=4, dy=1, ref_dy=1, visible=2, ref_visible=2, lanes=[1, 1, 1])],
        ai=dict(split=False, white_band=False, recognition_s=1),
        spec=dict(shooting=False, combat_end=4, waves=[[1, 2]], safe=[10, 80], min_hold_s=0.5,
                  max_muzzle_cm=1, global_scale=1, original_paths=[], min_retained=4, max_feedback_frames=1),
        assets=dict(scales=[[1, 1, 1]], global_scale=1, building_meshes=["house"],
                    material_paths=["stone"], batch_tint_count=0, retained_objects=4, post_2d_count=0),
    )


class VideoSizeTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.pool = self.root / "pool.json"
        self.ledger = self.root / "ledger.json"
        self.config = self.root / "local.config.json"
        self.config.write_text(json.dumps(dict(ledger_path=str(self.ledger), material_id_pool_path=str(self.pool))),
                               encoding="utf-8")

    def cli(self, *args, rc=0, cwd=None):
        env = dict(os.environ, PYTHONUTF8="1", UE_MAT_CONFIG=str(self.config), PYTHONDONTWRITEBYTECODE="1")
        p = subprocess.run([sys.executable, "-B", str(SKILL / "ue_mat.py"), *map(str, args)],
                           cwd=cwd or self.root, env=env, capture_output=True, encoding="utf-8")
        self.assertEqual(p.returncode, rc, p.stdout + p.stderr)
        return p.stdout + p.stderr

    def videos(self):
        folder = self.root / "finals"
        return folder, [make_file(folder / ("final_" + r + ".mp4"), LIMIT if r == "9x16" else 1024)
                        for r in ("9x16", "16x9", "1x1")]

    def assert_advice(self, text):
        for token in ("100,000,000", "ffmpeg", "-c:v libx264", "-pix_fmt yuv420p",
                      "-movflags +faststart", "-fps_mode passthrough", "保持原分辨率"):
            self.assertIn(token, text)

    def test_boundary_is_decimal_and_per_file(self):
        self.assertEqual(video_size.MAX_FINAL_VIDEO_BYTES, LIMIT)
        files = [make_file(self.root / ("v%d.mp4" % i), size)
                 for i, size in enumerate((LIMIT - 1, LIMIT))]
        self.assertEqual([n for _, n in video_size.enforce(files)], [LIMIT - 1, LIMIT])
        for size in (LIMIT + 1, 100 * 1024 * 1024):
            with self.subTest(size=size):
                bad = make_file(self.root / "over.mp4", size)
                with self.assertRaises(ValueError) as caught:
                    video_size.enforce(files + [bad])
                self.assert_advice(str(caught.exception))
                self.assertIn(format(size, ","), str(caught.exception))

    def test_advice_uses_duration_and_falls_back_without_probe(self):
        p = make_file(self.root / "over.mp4", LIMIT + 1)
        with mock.patch.object(video_size, "_duration", return_value=45.0):
            text = video_size.compression_advice(p)
        self.assertIn("-b:v 15808k", text)
        self.assertIn("-pass 1", text)
        self.assertIn("-pass 2", text)
        with mock.patch.object(video_size.shutil, "which", return_value=None):
            self.assert_advice(video_size.over_limit(p, LIMIT + 1))
        with mock.patch.object(video_size, "_duration", return_value=100000.0):
            self.assertIn("时长过长", video_size.compression_advice(p))

    def test_standalone_cli(self):
        _, videos = self.videos()
        self.assertIn("PASS", self.cli("qc", "size", *videos))
        make_file(videos[2], LIMIT + 1)
        self.assert_advice(self.cli("qc", "size", *videos, rc=1))
        self.assertIn("无法读取", self.cli("qc", "size", self.root / "missing.mp4", rc=1))
        self.assertIn("不是普通文件", self.cli("qc", "size", self.root, rc=1))

    def test_pool_blocks_every_oversized_ratio_before_any_write(self):
        self.cli("pool", "import", "00001")
        folder, videos = self.videos()
        rec = dict(log.load_json(SKILL / "usage_log_template.json"), member_alias="artist",
                   date="2026-12-29", asset_id="K2-20261229-DEMO-01", project="K2")
        rec.pop("_comment", None)
        usage = self.root / "usage.json"
        usage.write_text(json.dumps(rec, ensure_ascii=False), encoding="utf-8")
        before = (self.pool.read_bytes(), usage.read_bytes())
        args = ["pool", "assign", "--asset-id", "K2-20261229-DEMO-01", "--type", "U",
                "--rename-dir", folder, "--usage-log", usage]
        for i, video in enumerate(videos):
            original = video.stat().st_size
            make_file(video, LIMIT + 1)
            for extra in ([], ["--dry-run"]):
                with self.subTest(video=video.name, dry=bool(extra)):
                    self.assert_advice(self.cli(*args, *extra, rc=2))
                    self.assertEqual((self.pool.read_bytes(), usage.read_bytes()), before)
                    self.assertFalse(self.ledger.exists())
                    self.assertEqual(sorted(p.name for p in folder.iterdir()), sorted(p.name for p in videos))
            make_file(video, original)

        self.cli(*args, "--dry-run")
        self.assertEqual((self.pool.read_bytes(), usage.read_bytes()), before)
        result = json.loads(self.cli(*args, "--json"))
        self.assertEqual(result["material_id"], "00001U01")
        self.assertEqual(len(result["copied"]), 3)
        self.assertEqual(sorted(Path(p).stat().st_size for p in result["copied"]), [1024, 1024, LIMIT])
        self.assertTrue(all(v.exists() for v in videos))
        self.assertEqual(list(folder.glob(".ue-mat-final-*")), [])

    def test_pool_checks_video_without_copying_and_explicit_other_extensions(self):
        self.cli("pool", "import", "00001")
        folder, videos = self.videos()
        bad = make_file(self.root / "master.mov", LIMIT + 1)
        before = self.pool.read_bytes()
        base = ["pool", "assign", "--asset-id", "K2-20261229-DEMO-01", "--type", "U"]
        self.assert_advice(self.cli(*base, "--final-video", videos[0], "--final-video", bad, rc=2))
        self.assert_advice(self.cli(*base, "--rename-dir", folder, "--source", "9x16=" + str(bad), rc=2))
        self.assertEqual(self.pool.read_bytes(), before)
        passed = make_file(self.root / "ok.mov", LIMIT)
        out = json.loads(self.cli(*base, "--final-video", passed, "--json"))
        self.assertEqual(out["material_id"], "00001U01")

    def test_copy_is_rechecked_before_assignment(self):
        self.cli("pool", "import", "00001")
        folder, videos = self.videos()
        import ue_mat
        args = ue_mat.build_parser().parse_args([
            "pool", "assign", "--asset-id", "K2-20261229-DEMO-01", "--type", "U", "--rename-dir", str(folder)])
        cfg = dict(ledger_path=str(self.ledger), material_id_pool_path=str(self.pool))
        real_copy = shutil.copy2

        def changed_copy(src, dst):
            real_copy(src, dst)
            make_file(Path(dst), LIMIT + 1)

        before = self.pool.read_bytes()
        with mock.patch.object(shutil, "copy2", side_effect=changed_copy):
            with self.assertRaises(ValueError) as caught:
                with contextlib.redirect_stdout(io.StringIO()):
                    pool.run(args, cfg)
        self.assert_advice(str(caught.exception))
        self.assertEqual(self.pool.read_bytes(), before)
        self.assertFalse(self.ledger.exists())
        self.assertEqual(sorted(p.name for p in folder.iterdir()), sorted(p.name for p in videos))

    def test_still_images_are_outside_video_limit(self):
        self.assertFalse(video_size.applies_to_copy(Path("a.jpg"), Path("b.jpg")))
        self.assertTrue(video_size.applies_to_copy(Path("a.mov"), Path("b.mp4")))
        self.assertTrue(video_size.applies_to_copy(Path("a.mp4"), Path("b.jpg")))

    def test_qc_report_fails_for_oversized_final_video(self):
        _, videos = self.videos()
        run = self.root / "run"
        run.mkdir()
        data = fixture()
        (run / "qc_input.json").write_text(json.dumps(data), encoding="utf-8")
        report_dir = self.root / "reports"
        flags = [x for v in videos for x in ("--final-video", v)]
        self.cli("qc", "check", "--run-dir", run, *flags, "--report-dir", report_dir)
        report = json.loads((report_dir / "qc_report.json").read_text(encoding="utf-8"))
        self.assertEqual(next(c for c in report["checks"] if c["id"] == "Q31")["status"], "PASS")

        make_file(videos[1], LIMIT + 1)
        self.assert_advice(self.cli("qc", "check", "--run-dir", run, *flags, "--report-dir", report_dir, rc=1))
        report = json.loads((report_dir / "qc_report.json").read_text(encoding="utf-8"))
        self.assertEqual(report["verdict"], "FAIL")
        self.assertIn("UE-26", report["qc_rule_ids"])

        self.cli("qc", "check", "--run-dir", run, "--report-dir", report_dir)
        report = json.loads((report_dir / "qc_report.json").read_text(encoding="utf-8"))
        self.assertEqual(report["verdict"], "PASS")
        self.assertNotIn("Q31", [c["id"] for c in report["checks"]])

    def test_qc_declared_final_videos_and_missing_files(self):
        _, videos = self.videos()
        run = self.root / "run"
        run.mkdir()
        data = fixture()
        (run / "qc_input.json").write_text(json.dumps(data), encoding="utf-8")
        spec = dict(data["spec"], final_videos=["../finals/" + v.name for v in videos])
        (run / "spec.json").write_text(json.dumps(spec), encoding="utf-8")
        other = self.root / "other"
        other.mkdir()
        self.assertIn("|Q31|UE-26|", self.cli("qc", "check", "--run-dir", run, cwd=other))

        videos[0].unlink()
        self.assertIn("无法读取", self.cli("qc", "check", "--run-dir", run, rc=3))
        for value, rc in (([], 3), ("final.mp4", 2), ([3], 2)):
            with self.subTest(value=value):
                spec["final_videos"] = value
                (run / "spec.json").write_text(json.dumps(spec), encoding="utf-8")
                self.cli("qc", "check", "--run-dir", run, rc=rc)

    def test_media_qa_final_option(self):
        media = ROOT / "tools/packages/workflow-tools/media/qa.py"
        if not media.is_file():
            self.skipTest("安装后的团队包不含仓库内 workflow-tools")
        spec = importlib.util.spec_from_file_location("workflow_media_qa", media)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        self.assertEqual(module.MAX_FINAL_VIDEO_BYTES, LIMIT)
        video = make_file(self.root / "final.mp4", LIMIT)
        self.assertTrue(module.file_size_check(video)["pass"])
        make_file(video, LIMIT + 1)
        self.assertFalse(module.file_size_check(video)["pass"])
        with mock.patch.object(module, "run", side_effect=AssertionError("不应继续解码超限文件")):
            result = module.inspect(video, "9x16", self.root / "qa", {0: "text"}, final=True)
        self.assertFalse(result["ok"])
        self.assertIn("libx264", result["error"])
        saved = json.loads((self.root / "qa" / "qa.json").read_text(encoding="utf-8"))
        self.assertFalse(saved["checks"]["file_size"]["pass"])

        workflow = str(ROOT / "tools/packages/workflow-tools/workflow")
        out = self.root / "cli-qa"
        p = subprocess.run([sys.executable, "-B", workflow, "av-qa", "--final", "--video", str(video),
                            "--rig", "9x16", "--out", str(out), "--sample", "0=text"],
                           capture_output=True, encoding="utf-8")
        self.assertEqual(p.returncode, 1, p.stdout + p.stderr)
        self.assertIn("100,000,000", p.stderr)

        manifest = self.root / "batch.json"
        manifest.write_text(json.dumps([dict(video=str(video), rig="9x16", seconds=1,
                                             expected_ocr={"0": "text"})]), encoding="utf-8")
        batch = self.root / "batch"
        p = subprocess.run([sys.executable, "-B", workflow, "av-batch", str(manifest), "--out", str(batch), "--final"],
                           capture_output=True, encoding="utf-8")
        self.assertNotEqual(p.returncode, 0, p.stdout + p.stderr)
        summary = json.loads((batch / "quality.json").read_text(encoding="utf-8"))
        self.assertFalse(summary["ok"])
        self.assertIn("100,000,000", summary["items"][0]["error"])

    def test_archive_config_directory_is_not_a_local_temp_directory(self):
        from ue_mat_lib import config
        example = json.loads((SKILL / "config.example.json").read_text(encoding="utf-8"))
        self.assertTrue(config.is_placeholder(example["nas_writable_archive_root"]))
        self.assertIn("nas_writable_archive_root", config.KNOWN_KEYS)
        archive = self.root / "archive"
        archive.mkdir()
        ok, _ = config.validate_temp_dir(str(archive / "tmp"), {"nas_writable_archive_root": str(archive)})
        self.assertFalse(ok)


if __name__ == "__main__":
    unittest.main()
