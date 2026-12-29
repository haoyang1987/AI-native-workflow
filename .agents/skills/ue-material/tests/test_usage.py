"""使用记录与分路回归。所有网络动作均拦截。"""
import contextlib
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch, call

SKILL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SKILL))

import sync_usage_log as log
from ue_mat_lib import VERSION

HOST = "https://" + ".".join(("github", "com"))


def sample():
    rec = log.load_json(SKILL / "usage_log_template.json")
    return dict(rec, member_alias="Artist", date="2026-12-29", asset_id="K2-20261229-DEMO-01")


def result(code=0, stdout="", stderr=""):
    return subprocess.CompletedProcess([], code, stdout, stderr)


class UsageLogTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.logs = self.root / "usage-logs" / "Artist"
        self.logs.mkdir(parents=True)
        self.draft = self.logs / "record.json"
        self.write(self.draft, sample())

    @staticmethod
    def write(path, rec):
        path.write_text(json.dumps(rec, ensure_ascii=False), encoding="utf-8")

    def cli(self, *args):
        env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
        env.pop("UE_MAT_CONFIG", None)
        p = subprocess.run([sys.executable, str(SKILL / "ue_mat.py"), "log", *args], cwd=self.root,
                           capture_output=True, text=True, encoding="utf-8", env=env)
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        return p.stdout

    def test_v1_json_and_text_keep_original_fields(self):
        data = log.parse_text_draft("""
        member_alias: Artist
        asset_id: K1-01
        project: K1
        date: 2026-12-30
        outcome: pass
        rounds: layout=2
        assets_used: scene:K-SCN-001
        skill_version: legacy
        """)
        rec = log.normalize(data, {})
        self.assertFalse(log.validate(rec))
        self.assertEqual(rec["rounds"], {"layout": 2})
        self.assertEqual(rec["skill_version"], "legacy")
        self.assertEqual(set(rec), set(log.V1_FIELDS))
        self.assertEqual(rec, log.normalize(rec, {}))
        self.write(self.logs / "v1.json", rec)
        self.assertIn("使用记录 2 条", self.cli("weekly-summary", "--input", self.logs, "--week", "2026-W53"))

    def test_check_preserves_v2_and_ignores_stale_config(self):
        config = self.root / "settings.json"
        self.write(config, {"skill_version": "old"})
        out = self.root / "checked.json"
        self.cli("check", "--config", config, "--input", self.draft, "--out", out)
        rec = log.load_json(out)
        self.assertEqual(rec["skill_version"], VERSION)
        self.assertEqual(rec["material_id"], "")
        self.assertEqual(rec["confirmation_nodes"], sample()["confirmation_nodes"])
        self.assertEqual(rec["tested_hypothesis"], sample()["tested_hypothesis"])
        self.assertNotIn("_comment", rec)
        self.assertEqual(rec, log.normalize(rec, {}))

    def test_v2_field_validation(self):
        for bad in ({"schema_version": 1}, {"tested_hypothesis": ""}, {"material_id": "hand-filled"},
                    {"qc_rule_ids": ["unknown"]}, {"ai_rule_ids": "CP-02"}, {"confirmation_nodes": []},
                    {"referenced_rule_ids": ["UE-1"]}, {"asset_id": "../bad"}, {"project": "K1"},
                    {"asset_id": "K2-20260229-DEMO-01"}, {"asset_id": "K2-20300101-DEMO-01_JP_EN"},
                    {"asset_id": "K2-20300101-DEMO-01_XX"}):
            with self.subTest(bad=bad):
                self.assertTrue(log.validate(log.normalize(dict(sample(), **bad), {})))
        for bad in ({"reason_category": "未知"}, {"selected_suggestions": ["未给出的建议"]},
                    {"actual_changes": [{"param": "x", "new_value": 1}]}, {"stage": []}):
            data = sample()
            data["confirmation_nodes"][0].update(bad)
            with self.subTest(bad=bad):
                self.assertTrue(log.validate(log.normalize(data, {})))

    def test_historical_ids_are_preserved_but_new_submissions_require_a_producer(self):
        old = dict(sample(), asset_id="K2-20300101-01_JP")
        cfg = {"ledger_path": str(self.root / "missing.json")}
        config = self.root / "settings.json"
        self.write(config, cfg)
        self.write(self.draft, old)
        self.assertEqual(next(log.checked_logs(self.draft))["asset_id"], old["asset_id"])
        self.assertTrue(log.check_draft(old, cfg)[1])
        self.assertFalse(log.check_draft(dict(old, asset_id="K2-20300101-DEMO-01_v2_9x16_ARB"), cfg)[1])
        v1 = {k: v for k, v in old.items() if k in log.V1_FIELDS}
        self.write(self.draft, v1)
        with contextlib.redirect_stdout(io.StringIO()), patch.object(log, "push_record") as push:
            args = ["--input", str(self.draft), "--config", str(config)]
            self.assertEqual(log.main(["--check", *args]), 0)
            preview = self.root / "legacy-preview.json"
            self.assertEqual(log.main(["--check", "--out", str(preview), *args]), 0)
            self.assertEqual(log.load_json(preview)["asset_id"], old["asset_id"])
            self.assertEqual(log.main(["--push", *args]), 1)
            push.assert_not_called()

    def test_secret_or_amount_stops_before_preview_and_write(self):
        out = self.root / "checked.json"
        for content in ("详情见" + HOST, "=".join(("authorization", "example")), str(1) + "元的例子"):
            data = sample()
            data["confirmation_nodes"][0]["actual_changes"][0]["new_value"] = content
            self.write(self.draft, data)
            with contextlib.redirect_stdout(io.StringIO()) as stream, patch.object(log, "push_record") as push:
                rc = log.main(["--push", "--input", str(self.draft), "--out", str(out)])
            self.assertEqual(rc, 1)
            self.assertNotIn(content, stream.getvalue())
            self.assertFalse(out.exists())
            push.assert_not_called()

    def test_pre_normalization_and_split_amounts(self):
        amount = 123
        currency = "u" + "sd"
        path = "D" + ":" + os.sep + "private"
        change = sample()["confirmation_nodes"][0]
        change["actual_changes"] = [{"param": "cost_" + currency, "old_value": amount, "new_value": 0}]
        for fields in [
            {"assets_used": path},
            {"assets_used": ["scene:kit", path]},
            {"rounds": {currency: amount}},
            {"rounds": {"花费（元）": str(amount)}},
            {"qc_summary": currency.upper() + "：" + str(amount)},
            {"lesson_learned": str(amount) + "，" + currency},
            {"confirmation_nodes": [change]},
        ]:
            rec, errors, hits = log.check_draft(dict(sample(), **fields), {})
            self.assertFalse(errors)
            self.assertTrue(hits)
            self.assertNotIn(str(amount), str(hits))
        rec, errors, hits = log.check_draft(dict(sample(), assets_used="scene:kit"), {})
        self.assertEqual(rec["assets_used"], [{"type": "scene", "id": "kit"}])
        self.assertFalse(errors or hits)

    def test_v2_catalog_optional_and_historical_ids_preserved(self):
        rec = dict(sample(), qc_rule_ids=["UE-999"])
        with patch.object(log.rules, "catalog", return_value={"CP-02": "标题", "UE-16": "标题"}):
            self.assertTrue(log.check_draft(rec, {})[1])
            self.assertFalse(log.check_draft(sample(), {})[1])
            self.write(self.draft, rec)
            self.assertEqual(next(log.checked_logs(self.draft))["qc_rule_ids"], ["UE-999"])
        with patch.object(log.rules, "catalog", side_effect=FileNotFoundError):
            self.assertFalse(log.check_draft(rec, {})[1])

    def test_rule_counts_feedback_privacy_and_iso_week_boundary(self):
        self.write(self.draft, dict(sample(), qc_rule_ids=["UE-16", "UE-16", "UE-06"],
                                    ai_rule_ids=["CP-02", "CP-04"]))
        self.write(self.logs / "old.json", dict(sample(), date="2026-12-27"))
        feedback = self.root / "feedback.csv"
        feedback.write_text("创建时间,问题,严重度,制作人\n"
                            "2027/01/03 23:59,UE-16 同一条 UE-16,P0 阻塞,NameRedacted\n"
                            "2026-12-30,CP-02 画面不清楚,P1 影响效率,NameRedacted\n"
                            "2027-01-04,CP-04,P2 体验建议,NameRedacted\n", encoding="utf-8-sig")
        out = self.root / "report.md"
        text = self.cli("weekly-summary", "--week", "2026-W53", "--input", self.logs.parent,
                        "--feedback", feedback, "--out", out)
        self.assertEqual(text, out.read_text(encoding="utf-8"))
        self.assertIn("| UE-16 | 1 | 2 | 0 | 1 | 3 |", text)
        self.assertIn("| CP-02 | 1 | 0 | 1 | 1 | 2 |", text)
        self.assertIn("使用记录 1 条", text)
        self.assertIn("问题反馈 2 条", text)
        self.assertEqual(text.count("\n- "), 3)
        self.assertNotIn("NameRedacted", text)
        self.assertNotIn("画面不清楚", text)

    def test_routes_dry_run_are_offline(self):
        for route, a, b in (("auto", True, True), ("fork", False, True), ("direct", True, False)):
            args = ["--dry-run", "--route", route, "--input", str(self.draft)]
            text = self.cli("sync", *args)
            self.assertEqual("路径 A" in text, a)
            self.assertEqual("路径 B" in text, b)
            self.assertIn(log.BRANCH, text)
            with patch.object(log.subprocess, "run") as command, contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(log.main(args), 0)
                command.assert_not_called()

    def test_json_feedback_numbers_and_redaction(self):
        feedback = self.root / "issues.json"
        self.write(feedback, [{"date": "2026-12-28", "rule_ids": ["UE-16"], "问题": "CP-03 仅作对比"},
                              {"date": "2026-12-29", "问题": "未知原因"}])
        text = self.cli("weekly-summary", "--week", "2026-W53", "--input", self.draft,
                        "--feedback", feedback)
        self.assertIn("| UE-16 | 1 | 1 | 0 | 1 | 2 |", text)
        self.assertIn("未标规则 1", text)
        self.assertNotIn("CP-03", text)
        self.assertNotIn("未知原因", text)

    def test_feedback_timezone_converted_before_week_filter(self):
        feedback = self.root / "issues.json"
        self.write(feedback, [
            {"创建时间": "2026-12-27T16:00:00Z", "rule_id": "UE-16"},
            {"创建时间": "2027-01-03T23:30:00+07:00", "rule_id": "CP-04"},
            {"创建时间": "2027-01-04T00:30:00+09:00", "rule_id": "UE-06"},
        ])
        text = self.cli("weekly-summary", "--week", "2026-W53", "--input", self.draft,
                        "--feedback", feedback)
        self.assertIn("问题反馈 2 条", text)
        self.assertIn("| UE-16 | 1 | 1 | 0 | 1 | 2 |", text)
        self.assertIn("| UE-06 |", text)
        self.assertNotIn("CP-04", text)


class PublishTest(unittest.TestCase):
    def setUp(self):
        stream = contextlib.redirect_stdout(io.StringIO())
        stream.__enter__()
        self.addCleanup(stream.__exit__, None, None, None)

    def test_sync_confines_commit_to_one_sanitized_file(self):
        rec = log.normalize(dict(sample(), extra_private_notes="local-only"), {})
        rel = "usage-logs/Artist/2026-12-29_K2-20261229-DEMO-01.json"

        def fake_git(args, cwd, check=True):
            if args[:2] == ["remote", "get-url"]:
                return result(stdout=HOST + "/" + log.UPSTREAM + ".git")
            if args[0] == "add":
                self.assertEqual(args, ["add", "--", rel])
                self.assertEqual(log.load_json(Path(cwd) / rel), rec)
                self.assertNotIn("extra_private_notes", rec)
            return result(code=int(args[0] == "diff"))

        with tempfile.TemporaryDirectory() as root, patch.object(log, "git", side_effect=fake_git) as git:
            self.assertEqual(log.push_record(rec, root, "origin", log.BRANCH), rel)
            actions = [item.args[0] for item in git.call_args_list]
            self.assertEqual([a for a in actions if a[0] == "push"],
                             [["push", "origin", "HEAD:refs/heads/ue-usage-logs"]])
            self.assertEqual([a for a in actions if a[0] == "add"], [["add", "--", rel]])
            self.assertEqual(actions[-1][:2], ["worktree", "remove"])

    def test_auto_fork_only_for_permission_failures(self):
        for error, route, forked in [
            ("Permission to repository denied to user.", "auto", True),
            ("Write access to repository not granted.", "auto", True),
            ("returned error: 403", "direct", False),
            ("Could not resolve host", "auto", False),
        ]:
            with self.subTest(reason=error), patch.object(log, "fork_pr") as fork, \
                    patch.object(log, "git", return_value=result(1, stderr=error)):
                if forked:
                    log.publish("work", "origin", route)
                    fork.assert_called_once_with("work")
                else:
                    with self.assertRaises(RuntimeError):
                        log.publish("work", "origin", route)
                    fork.assert_not_called()

    def test_push_race_retries_once_without_forcing(self):
        with patch.object(log, "git", side_effect=[result(1, stderr="non-fast-forward"),
                                                 result(), result(), result()]) as git:
            log.publish("work", "origin", "auto")
            push = call(["push", "origin", "HEAD:refs/heads/ue-usage-logs"], cwd="work", check=False)
            self.assertEqual(git.call_args_list, [
                push, call(["fetch", "origin", "refs/heads/ue-usage-logs:refs/remotes/origin/ue-usage-logs"], cwd="work"),
                call(["rebase", "refs/remotes/origin/" + log.BRANCH], cwd="work"), push])

    def test_gh_targets_fork_and_only_usage_branch(self):
        with patch.object(log.shutil, "which", return_value="gh"), \
                patch.object(log, "git", side_effect=[result(stdout="a" * 40), result()]) as git, \
                patch.object(log.subprocess, "run", side_effect=[result(stdout="tester"), result(), result()]) as gh:
            log.fork_pr("work")
        self.assertIn("repo", gh.call_args_list[1].args[0])
        self.assertEqual(git.call_args.args[0], ["push", HOST + "/tester/AI-native-workflow.git",
                                                "HEAD:refs/heads/ue-log-aaaaaaaaaaaa"])
        pr = gh.call_args.args[0]
        self.assertEqual(pr[:3], ["gh", "pr", "create"])
        self.assertEqual(pr[pr.index("--base") + 1], "ue-usage-logs")
        self.assertEqual(pr[pr.index("--repo") + 1], log.UPSTREAM)
        self.assertEqual(pr[pr.index("--head") + 1], "tester:ue-log-aaaaaaaaaaaa")

    def test_no_gh_prints_manual_commands_and_fails_closed(self):
        with patch.object(log.shutil, "which", return_value=None), \
                patch.object(log, "git", return_value=result(stdout="a" * 40)), \
                contextlib.redirect_stdout(io.StringIO()) as stream, self.assertRaises(RuntimeError):
            log.fork_pr("work")
        self.assertIn("git push", stream.getvalue())
        self.assertIn("a" * 40 + ":refs/heads/", stream.getvalue())
        self.assertIn("/compare/ue-usage-logs...LOGIN:", stream.getvalue())


if __name__ == "__main__":
    unittest.main()
