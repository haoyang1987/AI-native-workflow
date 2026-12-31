"""AI 自制素材默认厂商及含 & 文件名的回归测试。"""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SKILL))
from ue_mat_lib import deliver, ledger, pool


class ProducerDefaultTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.config = self.root / "local.config.json"
        self.ledger = self.root / "ledger.json"
        self.cfg = dict(ledger_path=str(self.ledger), material_id_pool_path=str(self.root / "pool.json"))
        self.save()
        self.cli("pool", "import", "00001U01", "00002U01", "00003")

    def save(self, **extra):
        self.cfg.update(extra)
        self.config.write_text(json.dumps(self.cfg, ensure_ascii=False), encoding="utf-8")

    def cli(self, *args, rc=0):
        env = dict(os.environ, PYTHONUTF8="1", UE_MAT_CONFIG=str(self.config), PYTHONDONTWRITEBYTECODE="1",
                   HOME=str(self.root), USERPROFILE=str(self.root))
        p = subprocess.run([sys.executable, "-B", str(SKILL / "ue_mat.py"), *map(str, args)],
                           cwd=self.root, env=env, capture_output=True, encoding="utf-8", stdin=subprocess.DEVNULL)
        self.assertEqual(p.returncode, rc, p.stdout + p.stderr)
        return p.stdout if not rc else p.stdout + p.stderr

    def assign(self, mid="00001U01", asset=1, *extra, rc=0):
        out = self.cli("pool", "assign", "--asset-id", "K2-20300101-DEMO-%02d" % asset,
                       "--id", mid, "--creator", "CREATOR", "--date", "20300101",
                       "--description", "示例", "--json", *extra, rc=rc)
        return json.loads(out) if not rc else out

    def test_default_video_copy_ledger_delivery_and_csv_import(self):
        finals = self.root / "finals"
        finals.mkdir()
        for ratio in ("9x16", "16x9", "1x1"):
            (finals / ("final_" + ratio + ".mp4")).write_bytes(b"video")
        out = self.assign("00001U01", 1, "--rename-dir", finals)
        self.assertTrue(out["name_complete"])
        for size, ratio in (("916", "9x16"), ("169", "16x9"), ("11", "1x1")):
            name = "KOA_00001U01_%s_EN_CREATOR_20300101_AI&agent_示例.mp4" % size
            self.assertEqual(out["files"][ratio], name)
            self.assertTrue((finals / "00001U01" / name).is_file())
            deliver.parse_name(name, "00001U01")
        entry = ledger.load(self.ledger)["records"][0]["official"][0]
        self.assertEqual(entry["files"], out["files"])
        from unittest.mock import patch
        with patch.object(deliver.video_size, "enforce"):
            files = deliver.select_files(
                type("Args", (), dict(file=None, material_id="00001U01", source_dir=str(finals / "00001U01")))(), self.cfg, entry)
        self.assertEqual(len(files), 3)
        csv_file = self.root / "ids.csv"
        csv_file.write_text("material_id\n" + out["files"]["9x16"].replace("00001U01", "00004U01") + "\n", encoding="utf-8")
        self.assertIn("新增：00004U01", self.cli("pool", "import", "--file", csv_file))
        txt = self.root / "ids.txt"
        txt.write_text(out["files"]["9x16"].replace("00001U01", "00005U01") + "\n", encoding="utf-8")
        self.assertIn("新增：00005U01", self.cli("pool", "import", "--file", txt))

    def test_default_pa_and_image(self):
        pa = self.assign("00003", 1, "--type", "R", "--channel", "Applovin")
        self.assertTrue(pa["name_complete"])
        self.assertEqual(pa["files"]["pa"], "KOA_00003R01_EN_CREATOR_20300101_AI&agent_Applovin_示例")
        image = pool.official_names("00006V01", ["9x16"], "EN",
                                    dict(creator="CREATOR", date="20300101", producer=pool.DEFAULT_PRODUCER,
                                         description="示例"), "V")
        self.assertEqual(image[0]["9x16"], "KOA_00006V01_916_EN_CREATOR_20300101_AI&agent_示例.jpg")

    def test_config_defaults_legacy_fp_and_explicit_overrides(self):
        example = json.loads((SKILL / "config.example.json").read_text(encoding="utf-8"))
        self.assertEqual(example["material_name_producer"], "AI&agent")
        from types import SimpleNamespace
        args = SimpleNamespace(creator="CREATOR", producer=None, description="示例", date="20300101")
        for value in (None, "", "   ", "<producer_code_optional>", "FP", "AI&agent"):
            with self.subTest(value=value):
                self.assertEqual(pool.naming_fields(args, {"material_name_producer": value})["producer"], "AI&agent")
        self.assertEqual(pool.naming_fields(args, {"material_name_producer": "VENDOR"})["producer"], "VENDOR")
        self.save(material_name_producer="FP")
        out = self.assign()
        self.assertIn("_AI&agent_", out["files"]["9x16"])
        self.assertEqual(json.loads(self.config.read_text(encoding="utf-8"))["material_name_producer"], "FP")
        self.save(material_name_producer="VENDOR")
        other = self.assign("00002U01", 2)
        self.assertIn("_VENDOR_", other["files"]["9x16"])
        explicit = self.assign("00003", 3, "--type", "U", "--producer", "AI&agent")
        self.assertIn("_AI&agent_", explicit["files"]["9x16"])
        deliver.parse_name(explicit["files"]["9x16"], "00003U01")

    def test_existing_legacy_assignments_keep_names(self):
        old = self.assign("00001U01", 1, "--producer", "FP")
        self.save(material_name_producer="FP")
        again = self.assign("00001U01", 1)
        self.assertTrue(again["reused"])
        self.assertEqual(again["files"], old["files"])
        deliver.parse_name(old["files"]["9x16"], "00001U01")

        numeric = self.assign("00003", 3, "--type", "U", "--producer", "FP")
        self.assertEqual(self.assign("00003U01", 3)["files"], numeric["files"])

        bare = json.loads(self.cli("pool", "assign", "--asset-id", "K2-20300101-DEMO-01", "--json"))
        self.assertEqual(bare["files"], old["files"])

    def test_legacy_pa_and_incomplete_assignment(self):
        pa = self.assign("00003", 1, "--type", "P", "--channel", "Applovin", "--producer", "FP")
        again = self.assign("00003P01", 1, "--channel", "Applovin")
        self.assertEqual(again["files"], pa["files"])
        partial = json.loads(self.cli("pool", "assign", "--asset-id", "K2-20300101-DEMO-02",
                                      "--id", "00002U01", "--json"))
        self.assertFalse(partial["name_complete"])
        completed = self.assign("00002U01", 2)
        self.assertTrue(completed["name_complete"])
        self.assertIn("_AI&agent_", completed["files"]["9x16"])

    def test_invalid_characters_still_rejected(self):
        for bad in ("OTHER&VENDOR", "AI&amp;agent", "AI/agent", "AI_agent", "AI&agent;echo"):
            with self.subTest(value=bad):
                self.assign("00001U01", 1, "--producer", bad, rc=2)
                if "_" not in bad:
                    with self.assertRaises(ValueError):
                        deliver.parse_name("KOA_00001U01_916_EN_CREATOR_20300101_%s_示例.mp4" % bad, "00001U01")
        self.assign("00001U01", 1, "--creator", "AI&agent", rc=2)
        with self.assertRaises(ValueError):
            deliver.parse_name("KOA_00001U01_916_EN_AI&agent_20300101_AI&agent_示例.mp4", "00001U01")


if __name__ == "__main__":
    unittest.main()
