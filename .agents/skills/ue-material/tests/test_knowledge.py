"""离线团队包及独立安装回归。"""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

SKILL = Path(__file__).resolve().parents[1]
ROOT = SKILL.parents[2]
sys.path.insert(0, str(SKILL))
from ue_mat_lib import doctor, rules


class KnowledgeTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.pack = self.root / "team pack"
        self.skill = self.pack / ".agents/skills/ue-material"
        self.skill.mkdir(parents=True)
        shutil.copytree(ROOT / "knowledge", self.pack / "knowledge")
        lines = self.pack / "workflow/lines"
        lines.mkdir(parents=True)
        for name in ("ue.md", "ue-spec-card.md", "ue-ai-review.md"):
            shutil.copyfile(ROOT / "workflow/lines" / name, lines / name)

    def test_package_takes_priority_and_cannot_mix_versions(self):
        cfg = {"repo_root": str(ROOT)}
        with patch.object(rules, "HERE", self.skill):
            self.assertEqual(rules.knowledge_dir(cfg), self.pack / "knowledge")
            self.assertEqual(doctor.knowledge_check(cfg)[0], "PASS")
            for file in ("knowledge/creative-playbook.md", "knowledge/ue-production-lessons.md",
                         "knowledge/project-snapshots/K2.md", "workflow/lines/ue-spec-card.md"):
                with self.subTest(file=file):
                    path = self.pack / file
                    path.write_text("", encoding="utf-8")
                    status, _, detail = doctor.knowledge_check(cfg)
                    self.assertEqual(status, "FAIL")
                    self.assertIn(path.name, detail)
                    shutil.copyfile(ROOT / file, path)
            (self.pack / "knowledge").rename(self.pack / "missing")
            self.assertEqual(doctor.knowledge_check(cfg)[0], "FAIL")
            self.assertIn("CP-02", rules.catalog(cfg, ROOT / "knowledge"))

    @unittest.skipUnless(shutil.which("powershell") or shutil.which("pwsh"), "需要 PowerShell")
    def test_standalone_install_and_update(self):
        for name in ("install_or_update.ps1", "SKILL.md", "ue_mat.py", "config.example.json"):
            shutil.copyfile(SKILL / name, self.skill / name)
        shutil.copytree(SKILL / "ue_mat_lib", self.skill / "ue_mat_lib", ignore=shutil.ignore_patterns("__pycache__"))
        topic = Path("topics/ue-asset-library/README.md")
        (self.pack / topic).parent.mkdir(parents=True)
        shutil.copyfile(ROOT / topic, self.pack / topic)
        cfg = {"material_id_pool_path": str(self.root / "pool.json")}
        for key in ("local_temp_project_dir", "nas_readonly_source", "nas_writable_index_root"):
            (self.root / key).mkdir()
            cfg[key] = str(self.root / key)
        config = self.skill / "local.config.json"
        config.write_text(json.dumps(cfg), encoding="utf-8")
        dest = self.root / "skills"
        installed = dest / self.skill.name
        local = installed / config.name
        cmd = [shutil.which("powershell") or shutil.which("pwsh"), "-NoProfile", "-ExecutionPolicy", "Bypass",
               "-File", str(self.skill / "install_or_update.ps1"), "-DestRoot", str(dest)]
        subprocess.run(cmd, check=True, cwd=self.root, stdout=subprocess.PIPE)
        self.assertEqual(local.read_bytes(), config.read_bytes())
        cfg["member_alias"] = "TEST"
        local.write_text(json.dumps(cfg), encoding="utf-8")
        subprocess.run([*cmd, "-SourceDir", str(self.pack)], check=True, cwd=self.root, stdout=subprocess.PIPE)
        self.assertEqual(json.loads(local.read_text(encoding="utf-8")), cfg)
        self.pack.rename(self.root / "unavailable")
        self.assertEqual(list(dest.iterdir()), [installed])
        self.assertIn("](workflow/lines/ue.md)", (installed / "SKILL.md").read_text(encoding="utf-8-sig"))
        ue = installed / "workflow/lines/ue.md"
        self.assertIn("](../../SKILL.md)", ue.read_text(encoding="utf-8-sig"))
        output = subprocess.check_output(
            [sys.executable, "-B", "-X", "utf8", str(installed / "ue_mat.py"), "doctor", "--json", "--non-interactive"],
            cwd=self.root, env=dict(os.environ, UE_MAT_CONFIG=str(local)), encoding="utf-8")
        row = next(r for r in json.loads(output)["items"] if r["item"] == "知识包可读")
        self.assertEqual(row["status"], "PASS")
        self.assertIn(str(installed / "knowledge"), row["detail"])
