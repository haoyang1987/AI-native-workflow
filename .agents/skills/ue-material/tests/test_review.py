"""知识包依据版 AI 看片：规则分级、拒绝项和便于扫读的卡片。"""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
ROOT = SKILL.parents[2]
sys.path.insert(0, str(SKILL))
from ue_mat_lib import VERSION, review


def sample(items, mode="layout"):
    return {
        "mode": mode,
        "project": "K1",
        "clip": "clips/example_layout.mp4",
        "spec": "22 秒，540×960",
        "retell": "开场能看到双方和倍率门。",
        "works": {"text": "前 3 秒主体可读（CP-01）。"},
        "items": items,
        "notes": ["开火同步、受击反馈、打击感未评，交给 qc 事件检查。"],
    }


class ReviewTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.knowledge = ROOT / "knowledge"
        cls.rules = review.parse_rules(cls.knowledge)
        cls.snap = review.load_snapshot(cls.knowledge, "K1")

    def test_version_is_shared(self):
        self.assertEqual(VERSION, "0.4.4")
        self.assertIn("0.4.4", (SKILL / "SKILL.md").read_text(encoding="utf-8"))

    def test_catalog_reads_confidence_and_tiers(self):
        self.assertGreaterEqual(len(self.rules), 50)
        self.assertEqual(self.rules["CP-02"]["tier"], review.PRIORITY)
        self.assertTrue(self.rules["CP-02"]["confidence"].startswith("已定规则"))
        self.assertEqual(review.tier_of("L3 已验证"), review.PRIORITY)
        self.assertEqual(review.tier_of("L4"), review.PRIORITY)
        self.assertEqual(review.tier_of("L1 猜想"), review.REFERENCE)
        self.assertEqual(review.tier_of("L2"), review.REFERENCE)
        self.assertEqual(review.tier_of("已证伪"), review.EXCLUDED)
        self.assertEqual(review.tier_of("已废止"), review.EXCLUDED)
        for key in ("UE-15", "UE-16", "UE-17"):
            self.assertTrue(self.rules[key]["qc_owned"])

    def render(self, data):
        errors = review.validate_findings(data, self.rules)
        self.assertEqual(errors, [])
        return review.render_markdown(data, self.rules, self.snap)

    def test_card_puts_actions_before_details(self):
        text = self.render(sample([
            {
                "time": "00:19–00:21",
                "headline": "右侧蓝兵停在原地未增援",
                "seen": "右侧蓝兵停在原地。",
                "rule_id": "CP-02",
                "fix": "让这团蓝兵在红怪进入中路时增援。",
            },
            {
                "time": "00:08",
                "headline": "方向上的节奏参考",
                "seen": "节点之后画面变化不明显。",
                "rule_id": next(k for k, v in self.rules.items() if v["tier"] == review.REFERENCE and not v["qc_owned"]),
                "fix": "若这里需要让观众看到变化，可以补一拍结果。",
            },
        ]))
        self.assertIn("| 片子 | 时长 / 画幅 | 模式 | 项目快照 | 流程 |", text)
        self.assertIn("layout 并行参考", text)
        self.assertIn("制作人自决，不卡流程", text)
        self.assertLess(text.index("## 改动建议一览"), text.index("## 建议优先改"))
        self.assertIn("| # | 优先级 | 时间点 | 怎么改（一句话） | 依据 |", text)
        self.assertIn("CP-02 · 已定规则", text)
        self.assertIn("### [ ] 1. `00:19–00:21` 右侧蓝兵停在原地未增援", text)
        action = text.index("> **怎么改**：让这团蓝兵在红怪进入中路时增援。")
        seen = text.index("- **画面**：右侧蓝兵停在原地。")
        basis = text.index("- **依据**：`CP-02`")
        self.assertLess(action, seen)
        self.assertLess(seen, basis)
        self.assertIn("## 方向参考（制作人自决）", text)
        self.assertIn("<details>", text)
        self.assertLess(text.index("## 已经成立"), text.index("<summary>静音复述</summary>"))
        self.assertEqual(text.count("交给 qc 事件检查"), 1)
        self.assertNotIn("未发现。", text)

    def test_empty_reference_tier_is_omitted(self):
        text = self.render(sample([{
            "time": "00:20",
            "seen": "倍率被挡住。",
            "rule_id": "CP-04",
            "fix": "让倍率保持可读。",
        }]))
        self.assertNotIn("## 方向参考（制作人自决）", text)
        self.assertNotIn("未发现。", text)

    def test_rejects_qc_retired_manual_tier_missing_fields_and_too_many(self):
        base = {"time": "00:01", "seen": "画面", "rule_id": "CP-02", "fix": "改法"}
        qc = dict(base, rule_id="UE-15")
        errors = review.validate_findings(sample([qc]), self.rules)
        self.assertTrue(any("qc" in e for e in errors))

        retired_id = next((k for k, v in self.rules.items() if v["tier"] == review.EXCLUDED), None)
        rules = dict(self.rules)
        if retired_id is None:
            retired_id = "CP-99"
            rules[retired_id] = {"id": retired_id, "title": "示例", "confidence": "已证伪", "tier": review.EXCLUDED, "qc_owned": False}
        errors = review.validate_findings(sample([dict(base, rule_id=retired_id)]), rules)
        self.assertTrue(any("已证伪" in e or "已废止" in e for e in errors))

        errors = review.validate_findings(sample([dict(base, tier="建议优先改")]), self.rules)
        self.assertTrue(any("tier" in e for e in errors))

        missing = dict(base)
        missing["fix"] = ""
        errors = review.validate_findings(sample([missing]), self.rules)
        self.assertTrue(any("fix" in e for e in errors))

        errors = review.validate_findings(sample([base] * 6), self.rules)
        self.assertTrue(any("超过" in e for e in errors))

    def test_cli_render_and_reject(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            good = tmp / "good.json"
            good.write_text(json.dumps(sample([{
                "time": "00:20",
                "seen": "倍率被挡住。",
                "rule_id": "CP-04",
                "fix": "让倍率保持可读。",
            }]), ensure_ascii=False), encoding="utf-8")
            out = tmp / "card.md"
            proc = subprocess.run(
                [sys.executable, str(SKILL / "ue_mat.py"), "review", "render",
                 "--findings", str(good), "--knowledge", str(self.knowledge), "--out", str(out)],
                capture_output=True, text=True,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            self.assertIn("## 改动建议一览", out.read_text(encoding="utf-8"))

            bad = tmp / "bad.json"
            bad.write_text(json.dumps(sample([{
                "time": "00:01", "seen": "画面", "rule_id": "UE-16", "fix": "改法",
            }]), ensure_ascii=False), encoding="utf-8")
            proc = subprocess.run(
                [sys.executable, str(SKILL / "ue_mat.py"), "review", "render",
                 "--findings", str(bad), "--knowledge", str(self.knowledge), "--out", str(tmp / "bad.md")],
                capture_output=True, text=True,
            )
            self.assertEqual(proc.returncode, 2)
            self.assertIn("qc", proc.stderr)


if __name__ == "__main__":
    unittest.main()
