"""三尺寸成片上传 NAS 投放目录：只使用临时目录和示例编号。"""
import contextlib
import errno
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime
from unittest import mock

SKILL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SKILL))

import ue_mat  # noqa: E402
from ue_mat_lib import deliver as D, ledger, video_size  # noqa: E402

ASSET = "K2-20300101-DEMO-01"
MID = "00001U01"


class DeliveryTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.nas = self.root / "nas"
        self.source = self.root / "finals" / MID
        self.readonly = self.root / "readonly"
        self.index = self.nas / "index"
        self.archive = self.nas / "archive"
        self.month = self.nas / "【2030】年KOA广告汇总" / "1月"
        self.target = self.month / "0非消耗" / "K2_跑酷" / "0101"
        self.spend = self.month / "0常规素材-承担消耗" / "D-迭代"
        for p in (self.nas, self.source, self.readonly, self.index, self.archive, self.target, self.spend):
            p.mkdir(parents=True, exist_ok=True)
        self.ledger = self.root / "ledger.json"
        self.config = self.root / "local.config.json"
        self.cfg = dict(ledger_path=str(self.ledger), nas_readonly_source=str(self.readonly),
                        nas_writable_index_root=str(self.index), nas_writable_archive_root=str(self.archive),
                        nas_writable_delivery_root=str(self.nas))
        self.save_cfg()
        self.names = {r: "KOA_%s_%s_EN_CREATOR_20300101_FP_跑酷_示例.mp4" % (MID, size)
                      for r, size in (("16x9", "169"), ("1x1", "11"), ("9x16", "916"))}
        for r, name in self.names.items():
            (self.source / name).write_bytes(("video-" + r).encode())
        ledger.bind_official(self.ledger, ASSET, dict(
            variant="", language="EN", material_number="00001", material_id=MID,
            files=self.names, folder=MID, assigned_at="2030-01-01", status="assigned"))
        env = mock.patch.dict(os.environ, {"UE_MAT_CONFIG": str(self.config)})
        env.start()
        self.addCleanup(env.stop)
        os.environ.pop(D.ENV_ROOT, None)
        clock = mock.patch.object(D, "now", return_value=datetime(2030, 1, 2, 10, 0, tzinfo=D.BEIJING))
        clock.start()
        self.addCleanup(clock.stop)

    def save_cfg(self):
        self.config.write_text(json.dumps(self.cfg, ensure_ascii=False), encoding="utf-8")

    def args(self, selected=True):
        a = ["--config", str(self.config), "deliver", "upload", "--material-id", MID,
             "--source-dir", str(self.source), "--json"]
        if selected:
            a += ["--bucket", "0非消耗", "--subfolder", "K2_跑酷/0101"]
        return a

    def cli(self, *extra, rc=0, selected=True, args=None):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = ue_mat.main((self.args(selected) if args is None else args) + list(extra))
        self.assertEqual(code, rc, out.getvalue() + err.getvalue())
        if rc:
            return err.getvalue()
        return json.loads(out.getvalue())

    def upload(self, preview=None, rc=0):
        preview = preview or self.cli("--dry-run")
        return self.cli("--confirm", preview["confirmation"], "--archive-verified", rc=rc)

    def entry(self):
        return ledger.load(self.ledger)["records"][0]["official"][0]

    def assert_no_delivery(self):
        self.assertEqual(list(self.target.iterdir()), [])

    def test_cli_default_and_dry_run_are_read_only(self):
        before = self.ledger.read_bytes()
        listing = self.cli(selected=False)
        self.assertEqual(set(listing["available"]), set(D.BUCKETS))
        self.assertEqual(listing["available"]["0非消耗"]["subfolders"], ["K2_跑酷"])
        # 子进程使用真实时钟，指定月份即可独立验证命令行入口。
        p = subprocess.run([sys.executable, "-B", str(SKILL / "ue_mat.py"), *self.args(),
                            "--dry-run", "--month", "2030-01"],
                           cwd=self.root, env=dict(os.environ, PYTHONUTF8="1"),
                           capture_output=True, encoding="utf-8")
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        preview = json.loads(p.stdout)
        self.assertTrue(preview["dry_run"])
        self.cli()  # 不加参数也只预演
        self.assert_no_delivery()
        self.assertEqual(self.ledger.read_bytes(), before)
        self.assertFalse(Path(str(self.ledger) + ".lock").exists())

    def test_confirmed_upload_verifies_records_and_keeps_local_files(self):
        preview = self.cli("--dry-run")
        result = self.upload(preview)
        self.assertFalse(result["dry_run"])
        self.assertEqual(sorted(p.name for p in self.target.iterdir()), sorted(self.names.values()))
        for name in self.names.values():
            self.assertEqual((self.target / name).read_bytes(), (self.source / name).read_bytes())
        rec = self.entry()["delivery_uploads"][0]
        self.assertEqual(rec["bucket"], "0非消耗")
        self.assertEqual(rec["subfolder"], "K2_跑酷/0101")
        self.assertEqual(rec["status"], "verified")
        self.assertTrue(rec["verified"])
        self.assertEqual(rec["timestamp"], "2030-01-02T10:00:00+08:00")
        self.assertEqual(len(rec["files"]), 3)
        self.assertIn("不覆盖", self.cli("--dry-run", rc=2))

    def test_spending_bucket(self):
        a = self.args(False) + ["--bucket", "0常规素材-承担消耗", "--subfolder", "D-迭代"]
        p = self.cli(args=a)
        self.cli("--confirm", p["confirmation"], "--archive-verified", args=a)
        self.assertEqual(len(list(self.spend.iterdir())), 3)
        self.assert_no_delivery()

    def test_confirmation_and_archive_required(self):
        p = self.cli()
        self.cli("--confirm", "wrong", "--archive-verified", rc=2)
        self.assertIn("归档", self.cli("--confirm", p["confirmation"], rc=2))
        self.cli("--confirm", p["confirmation"], "--archive-verified", selected=False, rc=2)
        self.cli("--bucket", "0非消耗", "--confirm", p["confirmation"], "--archive-verified",
                 args=self.args(False), rc=2)
        self.assert_no_delivery()
        self.assertNotIn("delivery_uploads", self.entry())

    def test_changes_after_preview_invalidate_confirmation(self):
        p = self.cli()
        (self.source / self.names["9x16"]).write_bytes(b"changed")
        self.assertIn("确认码", self.upload(p, rc=2))
        p = self.cli()
        a = self.args(False) + ["--bucket", "0常规素材-承担消耗", "--subfolder", "D-迭代"]
        self.cli("--confirm", p["confirmation"], "--archive-verified", args=a, rc=2)
        self.assert_no_delivery()
        self.assertEqual(list(self.spend.iterdir()), [])

    def test_missing_empty_and_oversized_files(self):
        f = self.source / self.names["1x1"]
        f.unlink()
        self.cli("--dry-run", rc=2)
        f.write_bytes(b"")
        self.assertIn("空文件", self.cli(rc=2))
        with open(f, "wb") as out:
            out.truncate(video_size.MAX_FINAL_VIDEO_BYTES + 1)
        self.assertIn("100,000,000", self.cli(rc=2))
        with open(f, "wb") as out:
            out.truncate(video_size.MAX_FINAL_VIDEO_BYTES)
        self.cli()
        self.assert_no_delivery()

    def test_explicit_files_and_naming(self):
        a = ["--config", str(self.config), "deliver", "upload", "--material-id", MID, "--json",
             "--bucket", "0非消耗", "--subfolder", "K2_跑酷/0101"]
        files = [str(self.source / self.names[r]) for r in D.REQUIRED]
        explicit = [x for f in files for x in ("--file", f)]
        self.assertEqual(len(self.cli(args=a + explicit)["files"]), 3)
        self.assertIn("缺少", self.cli(args=a + explicit[:4], rc=2))
        self.assertIn("重复", self.cli(args=a + explicit + ["--file", files[0]], rc=2))
        for bad in (
            "KOA_00002U01_169_EN_CREATOR_20300101_FP_示例.mp4",
            "KOA_00001U01_169_XX_CREATOR_20300101_FP_示例.mp4",
            "KOA_00001U01_169_EN_CREATOR_20301340_FP_示例.mp4",
            "KOA_00001U01_45_EN_CREATOR_20300101_FP_示例.mp4",
            "KOA_00001U01_169_EN.mp4",
            "final_16x9.mp4",
        ):
            with self.subTest(name=bad):
                p = self.source / bad
                p.write_bytes(b"x")
                self.cli(args=a + ["--file", str(p)] + explicit[2:], rc=2)
        self.assert_no_delivery()

    def test_pixel_names_and_fallback_directory_scan(self):
        data = ledger.load(self.ledger)
        o = data["records"][0]["official"][0]
        o["files"] = {}
        ledger.atomic_json(self.ledger, data)
        for r, pixel in (("16x9", "19201080"),):
            old = self.source / self.names[r]
            old.rename(self.source / self.names[r].replace("_169_", "_" + pixel + "_"))
        self.assertEqual(len(self.cli()["files"]), 3)
        mixed = self.source / self.names["9x16"].replace("_EN_", "_JP_")
        (self.source / self.names["9x16"]).rename(mixed)
        self.assertIn("同一正式编号", self.cli(rc=2))

    def test_existing_destination_never_overwritten(self):
        p = self.cli()
        existing = self.target / self.names["9x16"]
        existing.write_bytes(b"existing")
        self.upload(p, rc=2)
        self.assertEqual(existing.read_bytes(), b"existing")
        self.assertEqual(len(list(self.target.iterdir())), 1)

    def test_publish_race_cleans_only_own_files(self):
        p = self.cli()
        original = D.publish
        raced = self.target / self.names["1x1"]

        def race(temp, dest, created):
            if dest == raced:
                dest.write_bytes(b"other writer")
            return original(temp, dest, created)

        with mock.patch.object(D, "publish", side_effect=race):
            self.upload(p, rc=2)
        self.assertEqual(list(self.target.iterdir()), [raced])
        self.assertEqual(raced.read_bytes(), b"other writer")
        self.assertEqual(self.entry()["delivery_uploads"][-1]["status"], "failed")

    def test_verification_failure_rolls_back_and_records(self):
        p = self.cli()
        original = D.verify

        def corrupt(path, item):
            if Path(path) == self.target / self.names["9x16"]:
                Path(path).write_bytes(b"corrupt")
            return original(path, item)

        with mock.patch.object(D, "verify", side_effect=corrupt):
            self.assertIn("校验失败", self.upload(p, rc=2))
        self.assert_no_delivery()
        self.assertEqual(len(list(self.source.iterdir())), 3)
        rec = self.entry()["delivery_uploads"][-1]
        self.assertFalse(rec["verified"])
        self.assertEqual(rec["status"], "failed")

    def test_nas_without_hardlinks(self):
        if os.name == "nt":
            self.skipTest("Windows 使用不覆盖的 rename")
        with mock.patch.object(D.os, "link", side_effect=OSError(errno.EOPNOTSUPP, "unsupported")):
            self.upload()
        self.assertEqual(len(list(self.target.iterdir())), 3)
        self.assertTrue(self.entry()["delivery_uploads"][-1]["verified"])

    def test_root_priority(self):
        self.cfg.pop("nas_writable_delivery_root")
        self.save_cfg()
        self.assertIn("未配置投放根目录", self.cli(rc=2))
        self.cfg["nas_writable_delivery_root"] = str(self.root / "missing")
        self.save_cfg()
        with mock.patch.dict(os.environ, {D.ENV_ROOT: str(self.nas)}):
            self.cli()
            self.cli("--delivery-root", str(self.root / "missing"), rc=2)
        self.cli("--delivery-root", str(self.nas))
        self.assert_no_delivery()

    def test_path_traversal_missing_month_and_symlinks(self):
        a = self.args(False) + ["--bucket", "0非消耗"]
        for value in ("..", "../0常规素材-承担消耗/D-迭代", "/tmp", str(self.spend), "..\\index", "不存在"):
            with self.subTest(value=value):
                self.cli("--subfolder", value, args=a, rc=2)
        self.cli("--month", "2030-13", rc=2)
        self.cli("--month", "2030-02", rc=2)
        self.assertFalse((self.nas / "【2030】年KOA广告汇总" / "2月").exists())
        link = self.month / "0非消耗" / "link"
        try:
            link.symlink_to(self.readonly, target_is_directory=True)
        except (OSError, NotImplementedError):
            self.skipTest("当前系统不能创建符号链接")
        self.assertIn("符号链接", self.cli("--subfolder", "link", args=a, rc=2))
        self.assertEqual(list(self.readonly.iterdir()), [])

    def test_protected_directories(self):
        for key in D.PROTECTED:
            with self.subTest(key=key):
                old = self.cfg[key]
                self.cfg[key] = str(self.nas)
                self.save_cfg()
                self.assertIn(key, self.cli(rc=2))
                self.cfg[key] = str(self.target)
                self.save_cfg()
                self.assertIn(key, self.cli(rc=2))
                self.cfg[key] = old
                self.save_cfg()
        self.cfg.pop("nas_readonly_source")
        self.save_cfg()
        self.assertIn("nas_readonly_source", self.cli(rc=2))
        self.assert_no_delivery()

    def test_ledger_selection_and_multiple_versions(self):
        second = "00001U02"
        names = {r: n.replace(MID, second) for r, n in self.names.items()}
        ledger.bind_official(self.ledger, ASSET, dict(
            variant="", language="EN", material_number="00001", material_id=second,
            files=names, folder=second, assigned_at="2030-01-01", status="assigned"))
        self.assertFalse(self.cli("--asset-id", ASSET)["previous_uploads"])
        alt = self.root / "alt-ledger.json"
        self.ledger.rename(alt)
        self.cli(rc=2)
        p = self.cli("--ledger", str(alt))
        self.cli("--ledger", str(alt), "--confirm", p["confirmation"], "--archive-verified")
        official = ledger.load(alt)["records"][0]["official"]
        self.assertEqual(official[0]["delivery_uploads"][0]["status"], "verified")
        self.assertNotIn("delivery_uploads", official[1])
        ledger.mark_official(alt, MID, "void")
        self.cli("--ledger", str(alt), rc=2)

    def test_windows_style_subfolder(self):
        a = self.args(False) + ["--bucket", "0非消耗", "--subfolder", "K2_跑酷\\0101"]
        self.assertEqual(self.cli(args=a)["subfolder"], "K2_跑酷/0101")


    def test_skip_upload_records_local_decision_without_nas(self):
        self.cfg.pop("nas_writable_delivery_root")
        self.cfg.pop("nas_readonly_source")
        self.save_cfg()
        before_nas = sorted(str(p) for p in self.nas.rglob("*"))
        a = ["--config", str(self.config), "deliver", "skip", "--material-id", MID, "--json"]
        before = self.ledger.read_bytes()
        self.assertTrue(self.cli("--dry-run", args=a)["dry_run"])
        self.assertEqual(self.ledger.read_bytes(), before)
        with mock.patch.object(D, "root_path", side_effect=AssertionError("不应访问 NAS")):
            r = self.cli("--reason", "内部留存", args=a)
            r2 = self.cli(args=a)
        self.assertEqual(r["status"], "skipped")
        self.assertIsNone(r2["delivery"]["reason"])
        history = self.entry()["delivery_uploads"]
        self.assertEqual(history[0], dict(status="skipped", verified=False,
                         timestamp="2030-01-02T10:00:00+08:00", reason="内部留存", confirmed_by="producer"))
        self.assertEqual(len(history), 2)
        self.assertEqual(sorted(str(p) for p in self.nas.rglob("*")), before_nas)
        self.assertEqual(sorted(p.name for p in self.source.iterdir()), sorted(self.names.values()))

    def test_preview_offers_skip_and_later_upload_is_possible(self):
        for selected in (False, True):
            a = [x for x in self.args(selected) if x != "--json"]
            p = subprocess.run([sys.executable, "-B", str(SKILL / "ue_mat.py"), *a,
                                "--dry-run", "--month", "2030-01"],
                               cwd=self.root, env=dict(os.environ, PYTHONUTF8="1"),
                               capture_output=True, encoding="utf-8")
            self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
            self.assertIn("也可以选择「不上传」", p.stdout)
            self.assertIn("ue-mat deliver skip", p.stdout)
        previous = self.cli()
        self.assertTrue(previous["can_skip"])
        alt = self.root / "alt-ledger.json"
        self.ledger.rename(alt)
        a = ["--config", str(self.config), "deliver", "skip", "--material-id", MID,
             "--ledger", str(alt), "--json"]
        self.cli(args=a)
        self.assertFalse(self.ledger.exists())
        alt.rename(self.ledger)
        self.assertIn("确认码", self.upload(previous, rc=2))
        self.upload()
        self.assertEqual([x["status"] for x in self.entry()["delivery_uploads"]], ["skipped", "verified"])
        r = self.cli(args=["--config", str(self.config), "deliver", "skip", "--material-id", MID, "--json"])
        self.assertTrue(r["previously_uploaded"])
        self.assertEqual(len(list(self.target.iterdir())), 3)


if __name__ == "__main__":
    unittest.main()
