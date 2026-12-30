"""制作人对 AI 看片建议的采纳记录、脱敏和周汇总。"""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SKILL = Path(__file__).resolve().parents[1]
ROOT = SKILL.parents[2]
sys.path.insert(0, str(SKILL))

import sync_usage_log as log
from ue_mat_lib import review
from ue_mat_lib.usage_weekly import weekly_summary


def entry(rule="CP-02", status="adopted", mode="layout", reason=None):
    out = {"rule_id": rule, "mode": mode, "status": status}
    if reason is not None:
        out["reason"] = reason
    return out


def draft(**changes):
    rec = log.load_json(SKILL / "usage_log_template.json")
    rec.update(member_alias="Artist", date="2026-12-29", asset_id="K2-20261229-DEMO-01", review_adoptions=[])
    rec.update(changes)
    return rec


class AdoptionTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.logs = self.root / "logs"
        self.logs.mkdir()
        self.draft = self.logs / "record.json"
        self.write(self.draft, draft())
        self.card = self.root / "card.md"
        self.make_card("layout")

    @staticmethod
    def write(path, data):
        path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")

    def make_card(self, mode):
        knowledge = ROOT / "knowledge"
        rules = review.parse_rules(knowledge)
        data = {
            "mode": mode, "project": "K1", "clip": "example.mp4", "spec": "10 秒",
            "works": {"text": "开头清楚。"}, "retell": "看到双方。",
            "items": [
                {"time": "00:01", "seen": "主体不清楚。", "rule_id": "CP-02", "fix": "拉远镜头。"},
                {"time": "00:03", "seen": "数字被挡住。", "rule_id": "CP-04", "fix": "移开遮挡。"},
                {"time": "00:05", "seen": "切换太快。", "rule_id": "CP-03", "fix": "多留一拍。"},
                {"time": "00:07", "seen": "目标不清楚。", "rule_id": "CP-02", "fix": "让目标同框。"},
            ],
        }
        self.card.write_text(review.render_markdown(data, rules, review.load_snapshot(knowledge, "K1")),
                             encoding="utf-8")

    def cli(self, *args, ok=True):
        env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
        env.pop("UE_MAT_CONFIG", None)
        p = subprocess.run([sys.executable, str(SKILL / "ue_mat.py"), *map(str, args)], cwd=self.root,
                           capture_output=True, text=True, encoding="utf-8", env=env)
        if ok:
            self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        else:
            self.assertNotEqual(p.returncode, 0, p.stdout + p.stderr)
        return p

    def test_card_checkboxes_and_overrides_are_recorded(self):
        text = self.card.read_text(encoding="utf-8")
        text = text.replace("### [ ] 1.", "### [x] 1.").replace("### [ ] 2.", "### [~] 2.").replace("### [ ] 3.", "### [-] 3.")
        self.card.write_text(text, encoding="utf-8")
        p = self.cli("review", "adopt", "--card", self.card, "--knowledge", ROOT / "knowledge",
                     "--usage-log", self.draft, "--reason", "3=这里需要保持快节奏")
        self.assertIn("第 4 条未标记", p.stderr)
        saved = log.load_json(self.draft)
        self.assertEqual(saved["review_adoptions"], [
            entry("CP-02", "adopted"),
            entry("CP-04", "partial"),
            entry("CP-03", "skipped", reason="这里需要保持快节奏"),
        ])
        self.assertEqual(saved["asset_id"], draft()["asset_id"])

        self.make_card("final")
        self.cli("review", "adopt", "--card", self.card, "--knowledge", ROOT / "knowledge",
                 "--set", "1=部分采纳", "--reason", "1=只调整了镜头", "--usage-log", self.draft)
        out = self.root / "checked.json"
        self.cli("log", "check", "--input", self.draft, "--out", out)
        checked = log.load_json(out)
        self.assertEqual(len(checked["review_adoptions"]), 4)
        self.assertEqual(checked["review_adoptions"][-1],
                         entry("CP-02", "partial", "final", "只调整了镜头"))

    def test_unmarked_card_does_not_block_or_invent_decisions(self):
        before = self.draft.read_bytes()
        self.cli("review", "adopt", "--card", self.card, "--knowledge", ROOT / "knowledge",
                 "--usage-log", self.draft)
        self.assertEqual(self.draft.read_bytes(), before)
        old = draft()
        old.pop("review_adoptions")
        rec, errs, hits = log.check_draft(old, {})
        self.assertFalse(errs)
        self.assertFalse(hits)
        self.assertNotIn("review_adoptions", rec)

    def test_invalid_adoptions_are_rejected(self):
        bad_values = [
            "adopted",
            ["CP-02"],
            [entry(status="maybe")],
            [entry(status=[])],
            [entry(rule="CP-2")],
            [entry(rule="AB-02")],
            [entry(rule="UE-15")],
            [entry(mode="schematic")],
            [dict(entry(), extra="x")],
            [{"rule_id": "CP-02", "mode": "layout"}],
            [entry(reason="长" * 201)],
            [entry(reason="第一行\n第二行")],
            [entry(reason=3)],
        ]
        for value in bad_values:
            with self.subTest(value=value):
                self.assertTrue(log.check_draft(draft(review_adoptions=value), {})[1])
        cfg = {"repo_root": str(ROOT)}
        self.assertFalse(log.check_draft(draft(review_adoptions=[entry()]), cfg)[1])
        self.assertTrue(log.check_draft(draft(review_adoptions=[entry(rule="CP-999")]), cfg)[1])

        before = self.draft.read_bytes()
        for args in (("--set", "1=不知道"), ("--set", "9=采纳"), ("--reason", "1=没有选择")):
            self.cli("review", "adopt", "--card", self.card, "--knowledge", ROOT / "knowledge",
                     "--usage-log", self.draft, *args, ok=False)
            self.assertEqual(self.draft.read_bytes(), before)

    def test_sensitive_reasons_are_blocked(self):
        reasons = [
            "参考 https:" + "//example.com/a",
            "花费 300 元",
            "文件在 " + "\\\\" + "server" + "\\" + "share" + "\\a",
            "参考 " + "Z:" + "/project/a",
            "参考 /workspace/project",
            "token=example",
        ]
        before = self.draft.read_bytes()
        for reason in reasons:
            with self.subTest(reason=reason):
                self.write(self.draft, draft(review_adoptions=[entry(status="skipped", reason=reason)]))
                p = self.cli("log", "check", "--input", self.draft, ok=False)
                self.assertNotEqual(p.returncode, 0)
                self.draft.write_bytes(before)
                self.cli("review", "adopt", "--card", self.card, "--knowledge", ROOT / "knowledge",
                         "--set", "1=未采纳", "--reason", "1=" + reason,
                         "--usage-log", self.draft, ok=False)
                self.assertEqual(self.draft.read_bytes(), before)
                self.write(self.draft, draft(review_adoptions=[entry(status="skipped", reason=reason)]))
                _, errs, hits = log.check_draft(log.load_json(self.draft), {})
                self.assertTrue(errs or hits)
                self.draft.write_bytes(before)

    def test_weekly_counts_adoption_per_rule(self):
        first = draft(ai_rule_ids=[], qc_rule_ids=[], review_adoptions=[
            entry("CP-02", "adopted"),
            entry("CP-02", "partial", reason="只改了镜头 | 保留构图"),
            entry("CP-04", "adopted"),
        ])
        second = draft(asset_id="K2-20261230-DEMO-01", date="2026-12-30", review_adoptions=[
            entry("CP-02", "skipped", "final", "场景本身已能看清"),
        ])
        outside = draft(date="2026-12-21", review_adoptions=[entry("CP-03", "skipped")])
        old = draft(date="2026-12-28")
        old.pop("review_adoptions")
        for i, rec in enumerate((first, second, outside, old)):
            self.write(self.logs / ("r%d.json" % i), rec)
        report = self.cli("log", "weekly-summary", "--input", self.logs, "--week", "2026-W53").stdout
        section = report.split("## AI 看片建议采纳情况", 1)[1].split("## skill 修订建议", 1)[0]
        self.assertIn("| 规则 | 采纳 | 部分采纳 | 未采纳 | 已记录 | layout / final | 部分采纳或未采纳的原因 |", section)
        self.assertIn("| CP-02 | 1 | 1 | 1 | 3 | 2 / 1 |", section)
        self.assertIn("未采纳：场景本身已能看清", section)
        self.assertIn("只改了镜头 \\| 保留构图", section)
        self.assertIn("| CP-04 | 1 | 0 | 0 | 1 | 1 / 0 | — |", section)
        self.assertNotIn("CP-03", section)
        empty = weekly_summary([log.normalize(old, {})], "2026-W53")
        self.assertIn("本周没有记录采纳情况。", empty)


if __name__ == "__main__":
    unittest.main()
