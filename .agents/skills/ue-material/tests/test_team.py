"""团队包本地回归。以临时目录模拟只读源、共享状态目录与制作人工作区。"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

SKILL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SKILL))
from ue_mat_lib import VERSION, doctor, qc_rules, rules


class TeamTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.share = self.root / "share"
        self.table = self.share / "asset_status.json"
        self.source = self.root / "source"
        self.local = self.root / "local"
        for path in self.share, self.source, self.local:
            path.mkdir()
        self.config = self.root / "local.config.json"
        self.save_config(self.share)

    def save_config(self, share):
        cfg = dict(nas_readonly_source=str(self.source), nas_writable_index_root=str(share),
                   local_temp_project_dir=str(self.local), material_id_pool_path=str(self.root / "pool.json"),
                   member_alias="artist", skill_version="obsolete")
        self.config.write_text(json.dumps(cfg), encoding="utf-8")

    def cli(self, *args, rc=0, skill=SKILL):
        env = dict(os.environ, PYTHONUTF8="1", UE_MAT_CONFIG=str(self.config), PYTHONDONTWRITEBYTECODE="1")
        p = subprocess.run([sys.executable, "-B", str(skill / "ue_mat.py"), *args], cwd=self.root,
                           env=env, capture_output=True, encoding="utf-8")
        self.assertEqual(p.returncode, rc, p.stdout + p.stderr)
        return p.stdout if not rc else p.stdout + p.stderr

    def test_doctor_reads_installed_skill_even_with_stale_config(self):
        self.assertEqual(self.cli("--version").strip(), "ue-mat " + VERSION)
        with patch.object(doctor, "_tool_version", return_value=("tool", "")):
            self.assertEqual(doctor.run({"material_id_pool_path": str(self.root / "pool.json")}, None, "", "")[0][0], "PASS")
        other = self.root / "skill"
        shutil.copytree(SKILL, other, ignore=shutil.ignore_patterns("local.config.json", "__pycache__"))
        doc = other / "SKILL.md"
        doc.write_text(doc.read_text(encoding="utf-8").replace(VERSION, "0.0.1"), encoding="utf-8")
        data = self.cli("doctor", "--json", "--non-interactive", skill=other, rc=1)
        self.assertIn('"status": "FAIL"', data)
        self.assertIn("团队包重新更新", data)
        self.assertEqual(doctor.version_check(other / "missing")[0], "FAIL")

    def test_fill_every_reference_and_detect_drift(self):
        table = rules.catalog({})
        self.assertEqual(set(qc_rules.BUILTIN_QUESTIONS), set(qc_rules.RULE_IDS))
        self.assertFalse(set(qc_rules.RULE_IDS.values()) - table.keys())
        card, out = self.root / "card.md", self.root / "out.md"
        draft = "引用 CP-02、UE-16\n| CP-02 | 时长不变 |\n"
        card.write_text(draft, encoding="utf-8")
        self.cli("rule", "fill", "--input", card, "--out", out)
        expanded = out.read_text(encoding="utf-8")
        self.assertEqual(expanded.count("CP-02：让观众能说出「做了什么、哪件事因此变得可行」"), 2)
        self.assertIn(self.cli("rule", "show", "UE-16").strip(), expanded)
        self.assertIn("PASS", self.cli("rule", "check", "--input", out))
        self.assertEqual(expanded, rules.expand(expanded, table))
        self.assertEqual(card.read_text(encoding="utf-8"), draft)
        self.assertIn("第 1 行", self.cli("rule", "check", "--input", card, rc=2))
        for bad in ("UE-16：旧原文", "`CP-02`：过期原文", "UE-999"):
            with self.assertRaises(ValueError):
                rules.expand(bad, table)

    def test_missing_explicit_config_must_not_fall_back(self):
        bad = self.root / "missing.json"
        self.assertIn("--config", self.cli("--config", bad, "log", "sync", "--dry-run", rc=2))
        self.assertIn("--config", self.cli("--config", bad, "doctor", "--non-interactive", rc=1))

    def test_duplicate_heading_rejected(self):
        for name in rules.FILES:
            (self.root / name).write_text("### UE-16 重复\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "重复"):
            rules.catalog({}, self.root)

    def test_status_round_trip_and_archive_visibility(self):
        def set_status(kind, state, *args):
            self.cli("asset", "status", "set", "--kit", "KOA_123", "--kind", kind, "--status", state, *args)

        self.assertIn("未核验", self.cli("asset", "status", "get", "--kit", "KOA_123", rc=1))
        self.assertFalse(self.table.exists())
        set_status("scene", "complete")
        set_status("character", "incomplete", "--missing", "挂点", "--missing", "跑步",
                   "--notes", "等补齐", "--date", "2026-12-29")
        rows = json.loads(self.cli("asset", "status", "list", "--json"))
        self.assertEqual(len(rows), 2)
        row, = json.loads(self.cli("asset", "status", "get", "--kit", "koa_123", "--kind", "character", "--json"))
        self.assertEqual((row["missing"], row["verifier"], row["date"], row["notes"]),
                         (["挂点", "跑步"], "artist", "2026-12-29", "等补齐"))
        idx = self.local / "index.json"
        idx.write_text(json.dumps({"schema": 1, "archives": [
            dict(relative_path=k + "/kit.zip", uprojects=[], ue_versions=[], scenes=[], characters=[])
            for k in ("KOA_123", "KOA_1234")]}), encoding="utf-8")
        results = json.loads(self.cli("asset", "list", "--index", idx, "--json"))
        self.assertEqual(len(results[0]["kit_status"]), 2)
        self.assertEqual(results[1]["kit_status"], [])
        self.cli("asset", "status", "set", "--kit", "1234", "--kind", "scene", "--status", "complete")
        updated = json.loads(self.cli("asset", "list", "--index", idx, "--kit", "1234", "--json"))
        self.assertEqual(updated[0]["kit_status"], [])  # 搜索短号，不能误套核验状态
        set_status("character", "complete", "--verifier", "artist2")
        changed = json.loads(self.table.read_text(encoding="utf-8"))["records"]
        self.assertEqual(len(changed), 3)
        self.assertEqual(changed[1]["missing"], [])
        self.assertEqual(changed[1]["verifier"], "artist2")
        self.assertEqual(list(self.share.iterdir()), [self.table])
        self.assertEqual(list(self.source.iterdir()), [])

    def test_inconsistent_or_concurrent_updates_never_overwrite(self):
        args = ("asset", "status", "set", "--kit", "kit", "--kind", "scene", "--status")
        for bad in [("incomplete",), ("complete", "--missing", "灯光"), ("complete", "--date", "2026-02-31")]:
            self.cli(*args, *bad, rc=2)
        self.assertFalse(self.table.exists())
        self.table.write_text("{}", encoding="utf-8")
        self.assertIn("拒绝覆盖", self.cli(*args, "complete", rc=2))
        self.assertEqual(self.table.read_text(encoding="utf-8"), "{}")
        self.table.with_suffix(".json.lock").touch()
        self.assertIn("被锁定", self.cli(*args, "complete", rc=2))
        self.save_config(self.source)
        self.assertIn("只读", self.cli(*args, "complete", rc=2))
        self.assertEqual(list(self.source.iterdir()), [])

    def test_no_manual_number_even_on_existing_ledger(self):
        path = self.local / "ledger.json"
        args = ("record", "ledger", "--asset-id", "K1-20261229-DEMO-01", "--ledger", path)
        self.cli(*args)
        before = path.read_bytes()
        self.assertIsNone(json.loads(before)["records"][0]["material_id"])
        self.assertIn("自动回填", self.cli(*args, "--material-id", "manual", rc=2))
        self.assertEqual(path.read_bytes(), before)


if __name__ == "__main__":
    unittest.main()
