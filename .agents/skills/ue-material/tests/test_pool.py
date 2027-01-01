"""正式号池回归：导入去重、原子取号、防重复分配、KOA 命名、多变体与语言后缀回填。"""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SKILL))
from ue_mat_lib import VERSION, doctor, ledger  # noqa: E402

import sync_usage_log as log  # noqa: E402

FULL = ["--creator", "ZHY^WW", "--date", "20261207", "--description", "突围"]


class PoolTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.pool = self.root / "material_id_pool.json"
        self.ledger = self.root / "ledger.json"
        self.config = self.root / "local.config.json"
        self.config.write_text(json.dumps(dict(ledger_path=str(self.ledger), material_id_pool_path=str(self.pool))),
                               encoding="utf-8")

    def cli(self, *args, rc=0, stdin=None):
        env = dict(os.environ, PYTHONUTF8="1", UE_MAT_CONFIG=str(self.config), PYTHONDONTWRITEBYTECODE="1")
        p = subprocess.run([sys.executable, "-B", str(SKILL / "ue_mat.py"), *map(str, args)], cwd=self.root,
                           env=env, capture_output=True, encoding="utf-8", input=stdin)
        self.assertEqual(p.returncode, rc, p.stdout + p.stderr)
        return p.stdout if not rc else p.stdout + p.stderr

    def pool_data(self):
        return json.loads(self.pool.read_text(encoding="utf-8"))

    def ledger_row(self, key="K2-20261223-DEMO-01"):
        data = json.loads(self.ledger.read_text(encoding="utf-8"))
        return next(r for r in data["records"] if r["asset_id"] == key)

    def usage(self, asset_id="K2-20261223-DEMO-01", name="usage.json"):
        rec = log.load_json(SKILL / "usage_log_template.json")
        rec = dict(rec, member_alias="artist", date="2026-12-29", asset_id=asset_id, project=asset_id.split("-")[0])
        rec.pop("_comment", None)
        path = self.root / name
        path.write_text(json.dumps(rec, ensure_ascii=False), encoding="utf-8")
        return path

    def test_import_dedupe_formats_and_invalid_batch(self):
        csv_file = self.root / "ids.csv"
        csv_file.write_text("material_id\n19351A01\nKOA_19351A02\n"
                            "KOA_19351A01_916_EN_ZHY^WW_20261207_AI&agent_突围.mp4\n", encoding="utf-8")
        out = self.cli("pool", "import", "--file", csv_file)
        self.assertIn("新增：19351A01、19351A02", out)
        self.assertIn("重复跳过：19351A01", out)
        out = self.cli("pool", "import", stdin="19431U01\n19351A02\n")
        self.assertIn("新增：19431U01", out)
        before = self.pool.read_bytes()
        self.assertIn("整批未导入", self.cli("pool", "import", "19500A01", "bad-id", rc=2))
        self.assertEqual(self.pool.read_bytes(), before)
        self.cli("pool", "import", "19600A01", "--dry-run")
        self.assertEqual(self.pool.read_bytes(), before)
        data = json.loads(self.cli("pool", "status", "--json"))
        self.assertEqual(data["counts"], {"available": 3, "assigned": 0, "void": 0})
        self.pool.with_name(self.pool.name + ".lock").touch()
        self.assertIn("被锁定", self.cli("pool", "import", "19700A01", rc=2))

    def test_assign_names_by_koa_rule_and_backfills(self):
        self.cli("pool", "import", "19351A01", "19351A02")
        usage = self.usage("K2-20261223-DEMO-01_v2_9x16_EN")
        out = json.loads(self.cli("pool", "assign", "--asset-id", "K2-20261223-DEMO-01_v2_9x16_EN",
                                  "--usage-log", usage, "--json", *FULL))
        self.assertEqual(out["material_id"], "19351A01")
        self.assertEqual(out["files"], {
            "9x16": "KOA_19351A01_916_EN_ZHY^WW_20261207_AI&agent_突围.mp4",
            "16x9": "KOA_19351A01_169_EN_ZHY^WW_20261207_AI&agent_突围.mp4",
            "1x1": "KOA_19351A01_11_EN_ZHY^WW_20261207_AI&agent_突围.mp4"})
        self.assertTrue(out["name_complete"])
        row = self.ledger_row()
        self.assertEqual((row["material_number"], row["material_id"]), ("19351", "19351A01"))
        self.assertEqual(row["variants"], ["K2-20261223-DEMO-01_v2_9x16_EN"])
        rec = json.loads(usage.read_text(encoding="utf-8"))
        self.assertEqual(rec["material_id"], "19351A01")
        self.assertFalse(log.validate(log.normalize(rec, {})))
        # 重复执行同一绑定不再取新号，且不把完整文件名降级
        again = json.loads(self.cli("pool", "assign", "--asset-id", "K2-20261223-DEMO-01", "--json"))
        self.assertTrue(again["reused"])
        self.assertEqual(again["files"]["9x16"], "KOA_19351A01_916_EN_ZHY^WW_20261207_AI&agent_突围.mp4")
        self.assertEqual(self.pool_data()["entries"][1]["status"], "available")

    def test_language_suffix_and_multiple_variants_under_one_asset(self):
        self.cli("pool", "import", "19351A01", "19351A02", "19351A03")
        self.assertEqual(ledger.base_id("K2-20261223-DEMO-01_v2_9x16_EN"), "K2-20261223-DEMO-01")
        self.cli("record", "ledger", "--asset-id", "K2-20261223-DEMO-01_v2_9x16_EN", "--ledger", self.ledger)
        usage = self.usage()
        self.cli("pool", "assign", "--asset-id", "K2-20261223-DEMO-01", "--usage-log", usage, *FULL)
        jp = json.loads(self.cli("pool", "assign", "--asset-id", "K2-20261223-DEMO-01_JP", "--usage-log", usage, "--json", *FULL))
        self.assertEqual((jp["material_id"], jp["language"]), ("19351A02", "JP"))
        self.assertEqual(jp["files"]["16x9"], "KOA_19351A02_169_JP_ZHY^WW_20261207_AI&agent_突围.mp4")
        b = json.loads(self.cli("pool", "assign", "--asset-id", "K2-20261223-DEMO-01", "--variant", "B",
                                "--usage-log", usage, "--json"))
        self.assertEqual(b["material_id"], "19351A03")
        self.assertFalse(b["name_complete"])
        row = self.ledger_row()
        self.assertEqual(row["material_id"], "19351A01")
        self.assertEqual([o["material_id"] for o in row["official"]], ["19351A01", "19351A02", "19351A03"])
        rec = json.loads(usage.read_text(encoding="utf-8"))
        self.assertEqual(rec["material_id"], "19351A01")
        self.assertEqual(rec["material_ids"], ["19351A01", "19351A02", "19351A03"])
        self.assertFalse(log.validate(log.normalize(rec, {})))

    def test_double_assignment_and_manual_fill_are_refused(self):
        self.cli("pool", "import", "00001A01", "00001A02")
        self.cli("pool", "assign", "--asset-id", "K2-20261223-DEMO-01")
        self.assertIn("不能重复分配", self.cli("pool", "assign", "--asset-id", "K2-20261229-DEMO-02", "--id", "00001A01", rc=2))
        self.assertIn("不在号池", self.cli("pool", "assign", "--asset-id", "K2-20261229-DEMO-02", "--id", "00002A01", rc=2))
        self.assertIn("不手工填写", self.cli("record", "ledger", "--asset-id", "K2-20261223-DEMO-01",
                                            "--ledger", self.ledger, "--material-id", "00001A02", rc=2))
        dry = json.loads(self.cli("pool", "assign", "--asset-id", "K2-20261229-DEMO-02", "--dry-run", "--json"))
        self.assertEqual(dry["material_id"], "00001A02")
        self.assertEqual(self.pool_data()["entries"][1]["status"], "available")
        self.cli("pool", "assign", "--asset-id", "K2-20261229-DEMO-02")
        self.assertIn("没有可用", self.cli("pool", "assign", "--asset-id", "K2-20261229-DEMO-03", rc=2))

    def test_release_and_void_keep_history(self):
        self.cli("pool", "import", "00001A01", "00001A02")
        usage = self.usage()
        self.cli("pool", "assign", "--asset-id", "K2-20261223-DEMO-01", "--usage-log", usage)
        self.assertIn("无需释放", self.cli("pool", "release", "--id", "00001A02", "--reason", "x", rc=2))
        self.cli("pool", "release", "--id", "00001A01", "--reason", "成片取消", "--usage-log", usage)
        entries = {e["material_id"]: e for e in self.pool_data()["entries"]}
        self.assertEqual(entries["00001A01"]["status"], "available")
        self.assertEqual([h["action"] for h in entries["00001A01"]["history"]], ["import", "assign", "release"])
        row = self.ledger_row()
        self.assertIsNone(row["material_id"])
        self.assertEqual(row["official"][0]["status"], "released")
        self.assertEqual(json.loads(usage.read_text(encoding="utf-8"))["material_id"], "")
        self.cli("pool", "void", "--id", "00001A01", "--reason", "号码作废")
        self.assertIn("已作废", self.cli("pool", "assign", "--asset-id", "K2-20261229-DEMO-02", "--id", "00001A01", rc=2))
        data = json.loads(self.cli("pool", "list", "--json"))
        self.assertEqual(data["counts"], {"available": 1, "assigned": 0, "void": 1})

    def test_rename_final_videos_into_material_folder(self):
        self.cli("pool", "import", "19431U01")
        finals = self.root / "finals"
        finals.mkdir()
        for name in ("final_9x16.mp4", "final_16x9.mp4", "final_1x1.mp4"):
            (finals / name).write_bytes(b"video-" + name.encode())
        self.cli("pool", "assign", "--asset-id", "K2-20261223-DEMO-01", "--rename-dir", finals, *FULL)
        folder = finals / "19431U01"
        self.assertEqual(sorted(p.name for p in folder.iterdir()), [
            "KOA_19431U01_11_EN_ZHY^WW_20261207_AI&agent_突围.mp4",
            "KOA_19431U01_169_EN_ZHY^WW_20261207_AI&agent_突围.mp4",
            "KOA_19431U01_916_EN_ZHY^WW_20261207_AI&agent_突围.mp4"])
        self.assertTrue((finals / "final_9x16.mp4").exists())
        self.assertIn("不覆盖", self.cli("pool", "assign", "--asset-id", "K2-20261223-DEMO-01", "--rename-dir", finals, rc=2))

    def test_usage_log_rejects_made_up_material_id_and_accepts_language_suffix(self):
        rec = json.loads(self.usage("K2-20261223-DEMO-01_EN").read_text(encoding="utf-8"))
        self.assertFalse(log.validate(log.normalize(rec, {})))
        self.assertTrue(log.validate(log.normalize(dict(rec, material_id="hand-filled"), {})))
        self.assertFalse(log.validate(log.normalize(dict(rec, material_id="19431U01"), {})))

    def test_doctor_reports_pool_and_unified_version(self):
        self.assertEqual(VERSION, "0.4.5")
        self.assertEqual(doctor.version_check(SKILL / "SKILL.md")[0], "PASS")
        rows = {item: (status, detail) for status, item, detail in doctor.run(
            json.loads(self.config.read_text(encoding="utf-8")), self.config, "test", None)}
        self.assertIn("尚未建立", rows["正式号池"][1])
        self.cli("pool", "import", "19351A01")
        rows = {item: (status, detail) for status, item, detail in doctor.run(
            json.loads(self.config.read_text(encoding="utf-8")), self.config, "test", None)}
        self.assertEqual(rows["正式号池"][0], "OK")
        self.assertIn("可用 1", rows["正式号池"][1])
        self.pool.write_text("{}", encoding="utf-8")
        rows = {item: (status, detail) for status, item, detail in doctor.run(
            json.loads(self.config.read_text(encoding="utf-8")), self.config, "test", None)}
        self.assertEqual(rows["正式号池"][0], "FAIL")


    def test_default_pool_is_personal_user_path(self):
        from unittest.mock import patch
        from ue_mat_lib import pool
        home = self.root / "personal-home"
        home.mkdir()
        expected = home / ".ue-mat" / "material_id_pool.json"
        with patch.object(Path, "home", return_value=home):
            self.assertEqual(pool.pool_path(None, {}), expected)
            self.assertEqual(pool.pool_path(None, {"ledger_path": str(self.ledger)}), expected)
            self.assertEqual(pool.pool_path(None, {"material_id_pool_path": str(self.pool)}), self.pool)
            for shared in (r"\\server\share\material_id_pool.json",):
                with self.assertRaises(ValueError):
                    pool.pool_path(shared, {})
        env = dict(os.environ, PYTHONUTF8="1", UE_MAT_CONFIG=str(self.config),
                   PYTHONDONTWRITEBYTECODE="1", HOME=str(home), USERPROFILE=str(home))
        self.config.write_text(json.dumps(dict(ledger_path=str(self.ledger))), encoding="utf-8")
        for args in (("pool", "import", "PROJ_19001", "--type", "U"), ("pool", "list", "--json")):
            p = subprocess.run([sys.executable, "-B", str(SKILL / "ue_mat.py"), *args],
                               cwd=self.root, env=env, capture_output=True, encoding="utf-8")
            self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertEqual(json.loads(expected.read_text(encoding="utf-8"))["entries"][0]["material_id"], "19001")
        self.assertFalse(self.pool.exists())


if __name__ == "__main__":
    unittest.main()


class NumericPoolTest(PoolTest):
    def test_producer_is_required_and_part_of_binding(self):
        from ue_mat_lib import pool, record
        old = "K2-20300101-01"
        first = "K2-20300101-A1-01"
        second = "K2-20300101-B2-01"
        variant = first + "_v2_9x16_ARB"
        cfg = {"ledger_path": str(self.ledger), "material_id_pool_path": str(self.pool)}
        self.assertEqual(ledger.split_id(variant), (first, "ARB"))
        self.assertEqual(record.build(variant, [], project="K2", cfg=cfg)[1]["asset_id"], variant)
        for bad in (old, "K2-20300101--01", "K2-20300101-A_1-01", "K2-20300101-A1-1",
                    first + "_EN_JP", first + "_XX", first + "_v1_v2", first + "_JP_9x16"):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                ledger.split_id(bad)
            with self.assertRaises(record.RecordError):
                record.build(bad, [], cfg=cfg)

        self.cli("pool", "import", "00001", "00002", "00003")
        before = self.pool.read_bytes()
        self.assertIn("制作人代号", self.cli("pool", "assign", "--asset-id", old, "--type", "U", rc=2))
        self.assertIn("制作人代号", self.cli("record", "ledger", "--asset-id", old, rc=2))
        self.assertEqual(self.pool.read_bytes(), before)
        self.assertFalse(self.ledger.exists())

        legacy = dict(asset_id=old, variants=[old + "_EN"])
        self.ledger.write_text(json.dumps(dict(schema=ledger.SCHEMA, records=[legacy])), encoding="utf-8")
        usage = self.root / "mixed.jsonl"
        usage.write_text("".join(json.dumps(dict(asset_id=k)) + "\n" for k in (old, first, second)),
                         encoding="utf-8")
        def assign(key, *extra):
            return json.loads(self.cli("pool", "assign", "--asset-id", key, "--type", "U", "--json", *extra))

        a = assign(variant, "--usage-log", usage)
        b = assign(second + "_ARB")
        self.assertEqual((a["language"], b["language"]), ("ARB", "ARB"))
        self.assertNotEqual(a["material_id"], b["material_id"])
        self.assertEqual(self.ledger_row(old), legacy)
        rows = [json.loads(line) for line in usage.read_text(encoding="utf-8").splitlines()]
        self.assertEqual([r.get("material_id") for r in rows], [None, a["material_id"], None])
        self.assertEqual(assign(variant, "--language", "JP")["language"], "JP")
        self.assertEqual(len(pool.assigned_for(cfg, first)[1]), 2)
        self.assertEqual([e["language"] for e in pool.assigned_for(cfg, variant)[1]], ["ARB"])
        self.assertEqual([e["language"] for e in pool.assigned_for(cfg, variant, language="JP")[1]], ["JP"])

    def test_resume_only_registered_legacy_ledger_keys(self):
        from ue_mat_lib import pool
        from unittest.mock import patch
        key = "K2-20300101-01"
        variant = key + "_v2_9x16_ARB"
        cfg = json.loads(self.config.read_text(encoding="utf-8"))
        self.ledger.write_text(json.dumps(dict(schema=ledger.SCHEMA, records=[
            dict(asset_id=key, variants=[])])), encoding="utf-8")
        self.cli("pool", "import", "00001")
        before = self.pool.read_bytes(), self.ledger.read_bytes()
        for invalid in ("K2-20000101-01", "K2-20300101-02", "K1-20300101-01", "K2-20300230-01",
                        key + "_XX", key + "_JP_EN", key + "_v1_v2"):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                ledger.working_id(invalid, cfg)
        self.cli("pool", "assign", "--asset-id", variant, "--type", "U",
                 "--ledger", self.root / "other.json", rc=2)
        self.cli("record", "ledger", "--asset-id", "K2-20000101-01", rc=2)
        self.assertEqual((self.pool.read_bytes(), self.ledger.read_bytes()), before)

        shared = dict(cfg, nas_writable_index_root=str(self.root))
        with patch.object(ledger, "load", side_effect=AssertionError("不应读取此台账")):
            self.assertIsNone(ledger.working_id("K2-20300101-DEMO-01", shared)[1])
            with self.assertRaisesRegex(ValueError, "拒绝 NAS"):
                ledger.working_id(variant, shared)

        self.cli("record", "ledger", "--asset-id", variant)
        archive = self.root / "archive"
        self.cli("record", "build", "--asset-id", variant, "--project", "K2",
                 "--round", "layout=" + str(self.root), "--out-dir", archive)
        self.assertTrue((archive / (variant + "_制作档案.md")).is_file())
        usage = self.usage(variant)
        result = json.loads(self.cli("pool", "assign", "--asset-id", variant, "--type", "U",
                                     "--usage-log", usage, "--json"))
        self.assertEqual(result["asset_id"], key)
        self.assertEqual(self.ledger_row(key)["variants"], [variant])
        self.assertEqual(log.load_json(usage)["material_id"], result["material_id"])
        self.assertEqual(pool.assigned_for(cfg, variant)[1][0]["material_id"], result["material_id"])
        with self.assertRaisesRegex(ValueError, "制作人代号"):
            pool.assigned_for(dict(cfg, ledger_path=str(self.root / "other.json")), variant)
        self.cli("log", "check", "--input", usage)
        self.cli("log", "sync", "--dry-run", "--input", usage)

    def test_explicit_ledger_follows_legacy_work_through_export(self):
        key = "K2-20300101-01"
        other = self.root / "in-progress.json"
        other.write_text(json.dumps(dict(schema=ledger.SCHEMA, records=[
            dict(asset_id=key, variants=[])])), encoding="utf-8")
        self.cli("pool", "import", "00001")
        usage = self.usage(key)
        args = ("--asset-id", key, "--ledger", other)
        result = json.loads(self.cli("pool", "assign", *args, "--type", "U",
                                     "--usage-log", usage, "--json"))
        self.cli("log", "check", "--input", usage, "--ledger", other)
        self.cli("log", "sync", "--dry-run", "--input", usage, "--ledger", other)
        content = self.root / "Content"
        content.mkdir()
        (self.root / "Demo.uproject").write_text('{"FileVersion":3}', encoding="utf-8")
        (content / "Map.umap").write_bytes(b"fixture")
        cameras = {}
        for aspect in ("9x16", "16x9", "1x1"):
            cameras["70_CAM/CAM_" + aspect] = "/Game/Seq" + aspect
            (content / ("Seq" + aspect + ".uasset")).write_bytes(b"fixture")
        (self.root / "ue_mat_cameras.json").write_text(
            json.dumps(dict(map="/Game/Map", cameras=cameras)), encoding="utf-8")
        out = self.root / "export"
        text = self.cli("render", "sizes", "--dry-run", "--from-pool", *args,
                        "--project-dir", self.root, "--output-root", out)
        self.assertIn(result["material_id"], text)
        self.cli("record", "build", *args, "--round", "layout=" + str(content), "--out-dir", out)
        self.assertTrue((out / (key + "_制作档案.md")).is_file())
        self.assertFalse(self.ledger.exists())

    def test_numeric_import_requires_confirmed_type(self):
        out = self.cli("pool", "import", "19431", "19432", "19351A01", "PROJ_00001U01")
        self.assertIn("19431", out)
        before = self.pool.read_bytes()
        msg = self.cli("pool", "assign", "--asset-id", "K2-20261223-DEMO-01", rc=2)
        self.assertIn("必须确认素材类型", msg)
        self.assertIn("U AI拟真的玩法", msg)
        self.assertIn("不要替制作人猜类型", msg)
        self.assertEqual(self.pool.read_bytes(), before)
        self.assertIn("不能作为素材类型字母", self.cli("pool", "assign", "--asset-id", "K2-20261223-DEMO-01", "--type", "X", rc=2))
        self.assertIn("不在字典内", self.cli("pool", "assign", "--asset-id", "K2-20261223-DEMO-01", "--type", "I", rc=2))
        self.assertEqual(self.pool.read_bytes(), before)

    def test_type_and_version_compose_official_id(self):
        self.cli("pool", "import", "19431")
        out = json.loads(self.cli("pool", "assign", "--asset-id", "K2-20261223-DEMO-01", "--type", "U", "--version-no", "01",
                                  "--project", "PROJ", "--creator", "CREATOR", "--date", "20261229",
                                  "--producer", "VENDOR", "--description", "TAG1^TAG2", "--json"))
        self.assertEqual(out["material_id"], "19431U01")
        self.assertEqual(out["files"]["9x16"], "PROJ_19431U01_916_EN_CREATOR_20261229_VENDOR_TAG1^TAG2.mp4")
        again = json.loads(self.cli("pool", "assign", "--asset-id", "K2-20261223-DEMO-01", "--json"))
        self.assertTrue(again["reused"])
        self.assertEqual(again["material_id"], "19431U01")
        nxt = json.loads(self.cli("pool", "assign", "--asset-id", "K2-20261223-DEMO-01", "--type", "U",
                                  "--version-no", "02", "--json"))
        self.assertEqual(nxt["material_id"], "19431U02")
        row = self.ledger_row()
        self.assertEqual([o["material_id"] for o in row["official"]], ["19431U01", "19431U02"])
        self.cli("pool", "release", "--id", "19431U02", "--reason", "迭代取消")
        versions = {v["material_id"]: v["status"] for v in self.pool_data()["entries"][0]["versions"]}
        self.assertEqual(versions["19431U02"], "released")
        self.assertEqual(versions["19431U01"], "assigned")

    def test_pa_template_pixel_size_and_language_whitelist(self):
        self.cli("pool", "import", "19432", "19433")
        pa = json.loads(self.cli("pool", "assign", "--asset-id", "K2-20261229-DEMO-02", "--type", "P",
                                 "--channel", "Applovin", "--date", "20261229", "--language", "ARB", "--project", "PROJ",
                                 "--creator", "AA^BB", "--producer", "VENDOR", "--description", "TAG1^TAG2", "--json"))
        self.assertEqual(pa["material_id"], "19432P01")
        self.assertEqual(pa["files"]["pa"], "PROJ_19432P01_ARB_AA^BB_20261229_VENDOR_Applovin_TAG1^TAG2")
        pix = json.loads(self.cli("pool", "assign", "--asset-id", "K2-20261229-DEMO-03", "--type", "A",
                                  "--language", "CN", "--ratio", "19201080", "--ratio", "480480",
                                  "--size-style", "pixel", "--json"))
        self.assertEqual(pix["files"]["16x9"], "KOA_19433A01_19201080_CN.mp4")
        self.assertEqual(pix["files"]["1x1"], "KOA_19433A01_480480_CN.mp4")
        self.assertIn("语言不在白名单", self.cli("pool", "assign", "--asset-id", "K2-20261229-DEMO-04", "--language", "XX", rc=2))

    def test_existing_suffixed_id_keeps_its_type(self):
        self.cli("pool", "import", "19351A01")
        out = json.loads(self.cli("pool", "assign", "--asset-id", "K2-20261223-DEMO-01", "--json"))
        self.assertEqual(out["material_id"], "19351A01")
        self.assertIn("不一致", self.cli("pool", "assign", "--asset-id", "K2-20261223-DEMO-01", "--type", "U", rc=2))


class PrefixedTypeImportTest(PoolTest):
    def test_project_prefix_and_prebound_type_need_confirmation(self):
        out = self.cli("pool", "import", "PROJ_19011", "PROJ_19012", "--type", "U")
        self.assertIn("19011", out)
        entries = {e["material_id"]: e for e in self.pool_data()["entries"]}
        self.assertEqual(entries["19011"]["material_type"], "U")
        self.assertEqual(entries["19012"]["status"], "available")
        msg = self.cli("pool", "assign", "--asset-id", "K2-20261229-DEMO-01", rc=2)
        self.assertIn("预先登记的素材类型是 U - AI拟真的玩法", msg)
        self.assertIn("UE管线/AI管线常用", msg)
        self.assertIn("E 商店图", msg)
        confirmed = json.loads(self.cli("pool", "assign", "--asset-id", "K2-20261229-DEMO-01", "--type", "U", "--json"))
        self.assertEqual(confirmed["material_id"], "19011U01")
        override = json.loads(self.cli("pool", "assign", "--asset-id", "K2-20261229-DEMO-02", "--type", "A", "--json"))
        self.assertEqual(override["material_id"], "19012A01")
