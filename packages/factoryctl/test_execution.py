"""Offline contracts and execution checks with synthetic files and an isolated DB."""
from contextlib import closing
import importlib.machinery
import importlib.util
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import admission
import control
import identity
import lanes
from validation import validate

CLI = control.HERE / "factoryctl"
loader = importlib.machinery.SourceFileLoader("controller", str(CLI))
controller = importlib.util.module_from_spec(importlib.util.spec_from_loader("controller", loader))
loader.exec_module(controller)


class Execution(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="execution-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.db = self.root/"isolated/jobs.sqlite"
        db_patch = patch.object(control, "DB", self.db)
        db_patch.start()
        self.addCleanup(db_patch.stop)
        # Pin the canonical path to the isolated fixture. No provider process runs.
        production = patch.object(identity, "PRODUCTION_DB", self.db)
        production.start()
        self.addCleanup(production.stop)
        self.data = self.root/"本地.json"
        self.data.write_text('{"测试":[1,2,3]}', encoding="utf-8")
        self.aggregate = {"kind":"aggregate", "inputs":{"files":[str(self.data)]}}
        self.matrix = dict(kind="matrix", inputs={"ignis":"4x4s-draft-once"},
                           project="synthetic", business_scope="offline fixture",
                           actions=["ignis"], authorization="fixture-approval")
        self.args = SimpleNamespace(key="fixture-key", contract=self.root/"task.json")
        self.save(self.aggregate)

    def test_staging_unchanged_mtime_does_not_bypass_review(self):
        root = control.job_dir('sample') / 'staging'
        root.mkdir(parents=True)
        video = root/'synthetic.bin'
        video.write_bytes(b'good')
        stat = video.stat()
        gallery, detail = root/'staging_contact_sheet.html', root/'matrix.json'
        gallery.write_bytes(b'sample')
        detail.write_bytes(b'{}')
        media = root/'media-index.json'
        media.write_bytes(json.dumps([dict(path=video.name, bytes=stat.st_size,
            mtime_ns=stat.st_mtime_ns, sha256=control.content_sha(video))]).encode())
        index = [dict(path=str(f), bytes=f.stat().st_size, sha256=control.content_sha(f))
                 for f in (gallery, detail, media)]
        (root/'READY_FOR_REVIEW.json').write_bytes(json.dumps(dict(
            job_id='sample', batch_id='sample', staging_only=True, gallery=gallery.name,
            detail=detail.name, media_index=media.name, index=index)).encode())
        control.receipt('sample')
        video.write_bytes(b'edit')
        os.utime(video, ns=(stat.st_atime_ns, stat.st_mtime_ns))
        with self.assertRaisesRegex(ValueError, 'media hash'):
            control.receipt('sample')

    def save(self, contract):
        self.args.contract.write_text(json.dumps(contract), encoding="utf-8")

    def cli(self, *args, expected=0):
        env = dict(os.environ, FACTORYCTL_DB=str(self.db), PATH="")
        result = subprocess.run([sys.executable, "-B", "-X", "utf8", CLI, *args],
                                capture_output=True, env=env, timeout=10)
        self.assertEqual(result.returncode, expected, (result.stdout, result.stderr))
        return json.loads(result.stdout)

    def grant(self, **changes):
        info = identity.identify(self.matrix)
        model, unit = identity.SERVICES["ignis"]
        pricing = {"ignis": dict(reference="synthetic", model=model, unit=unit, currency="CNY",
                                 valid_until=4102444800, ceiling_minor=100)}
        approval = dict(source=self.matrix["authorization"], project=self.matrix["project"], pricing=pricing,
                        business_scope=self.matrix["business_scope"], actions=["ignis"],
                        currency="CNY", budget_minor=400, max_unit_minor={"ignis":100},
                        scope_sha256=info["scope_sha256"])
        approval.update(changes)
        directory = self.db.parent/"authorizations"
        directory.mkdir(parents=True, exist_ok=True)
        (directory/(self.matrix["authorization"]+".json")).write_text(json.dumps(approval))
        return info

    def test_local_without_media_or_db(self):
        out = self.root/"checked"
        planned = self.cli("plan", "--contract", self.args.contract)
        done = self.cli("local", "--contract", self.args.contract, "--out", out)
        self.assertEqual(planned["identity"], done["identity"])
        self.assertEqual(done["preflight"]["checks"]["paths"]["executables"], {})
        self.assertEqual(done["external_calls"], 0)
        self.assertTrue(json.loads((out/"shadow.json").read_bytes())["ok"])
        self.assertEqual(json.loads((out/"aggregate.json").read_bytes())["numeric"]["/测试/~array"]["sum"], 6)
        self.assertEqual(json.loads((out/"execution.json").read_bytes()), done)
        self.assertFalse(self.db.parent.exists())

    def test_no_db_creation_or_silent_recovery(self):
        for cmd in ("status", "artifacts"):
            self.cli(cmd, "unknown", expected=1)
        self.assertFalse(self.db.parent.exists())
        with closing(control.connect()) as con:
            con.execute("INSERT INTO jobs(id,idem,digest,contract,status,stage,created) "
                        "VALUES('q','task','hash','{}','queued','queued',1)")
            self.assertEqual(self.cli("status", "q")["status"], "queued")  # live WAL
            with closing(control.inspect_db()) as ro:
                with self.assertRaises(sqlite3.OperationalError):
                    ro.execute("UPDATE jobs SET status='cancelled'")
            with patch.object(lanes, "ensure_scheduler") as ensure:
                controller.recover(con, control.lookup(con, "q"))
                ensure.assert_called_once_with(con)
        def snapshot():
            return {p.name: (p.stat().st_mtime_ns, p.read_bytes()) for p in self.db.parent.iterdir()}
        before = snapshot()
        for cmd in ("status", "artifacts"):
            self.assertEqual(self.cli(cmd, "q")["status"], "queued")
            self.assertEqual(self.cli(cmd, "--", "q")["status"], "queued")
        self.assertEqual(before, snapshot())

    def test_content_replay_and_code_drift(self):
        with closing(control.connect()) as con, patch.object(lanes, "ensure_scheduler") as ensure:
            first = controller.submit(con, self.args)
            self.assertEqual(first["status"], "queued")
            self.assertTrue(controller.submit(con, self.args)["replay"])
            ensure.assert_called_once()
            with patch.object(identity, "versions", return_value=("changed","spec")):
                with self.assertRaisesRegex(ValueError, "another execution"):
                    controller.submit(con, self.args)
            with patch.object(identity, "fingerprint", return_value="tool changed"):
                with self.assertRaisesRegex(ValueError, "another execution"):
                    controller.submit(con, self.args)
            self.data.write_text('{"changed":true}')
            with self.assertRaisesRegex(ValueError, "another execution"):
                controller.submit(con, self.args)
            self.assertEqual(con.execute("SELECT COUNT(*) FROM jobs").fetchone()[0], 1)

    def test_profiles_and_local_matrix(self):
        self.assertEqual(admission.options({"kind":"matrix","inputs":{}}),
                         ["--offline","--profile","matrix"])
        self.assertNotIn("--agy", admission.options(self.matrix))
        self.assertIn("--ignis", admission.options(self.matrix))
        self.assertEqual(admission.profile(dict(kind="aggregate", inputs={"files":["a.MP4"]})), "probe")
        from pipelines import run
        job = self.root
        local = dict(kind="matrix", inputs={})
        self.assertIsNone(run.creative(local, job))
        entries = [dict(master=n//4, rig=n%2, lang=n%4//2, path=f"{n}.mp4", qa=f"{n}.json")
                   for n in range(48)]
        with patch.object(run, "review_matrix") as review, patch.object(run, "stage"), \
                patch.object(run, "run") as dispatch, \
                patch.object(run, "read", return_value={"ok":True, "items":entries}):
            self.assertEqual(run.matrix(local,job,job), ("matrix.json","human_required"))
            self.assertEqual(dispatch.call_count, 2)
            review.assert_not_called()
        self.assertEqual(len(json.loads((job/"reviews.json").read_bytes())["items"]), 48)

    def test_hook_bytes_bound_to_identity(self):
        clip = self.root/"clip.mp4"
        clip.write_bytes(b"fixture")
        self.data.write_text(json.dumps([dict(id="H1",path=str(clip),source="local"),None,None,None]))
        task = dict(kind="matrix", inputs={"hooks":str(self.data)})
        first = identity.identify(task)
        clip.write_bytes(b"changed")
        self.assertNotEqual(identity.identify(task)["execution_sha256"], first["execution_sha256"])

    def test_unknown_fee_wrong_scope_and_no_implicit_external(self):
        validate(self.matrix)
        with self.assertRaises(ValueError):
            identity.identify({**self.matrix, "actions":[]})
        with self.assertRaises(ValueError):
            identity.identify({**self.aggregate, "actions":["aesthetic"]})
        with self.assertRaises(ValueError):
            identity.approval(self.matrix, identity.identify(self.matrix))
        for changes in [dict(budget_minor=399), dict(currency=""), dict(project="other"),
                        dict(max_unit_minor={"ignis":None}), dict(max_unit_minor={"ignis":0}),
                        dict(actions=["aesthetic"]), dict(scope_sha256="0"*64), dict(pricing={})]:
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                identity.approval(self.matrix, self.grant(**changes))
        info = self.grant()
        with patch.object(identity.time, "time", return_value=4102444801), self.assertRaisesRegex(ValueError, "expired"):
            identity.approval(self.matrix, info)
        for other in (self.db.with_name("second.sqlite"), self.root/"sibling"/self.db.name):
            with patch.object(control, "DB", other), self.assertRaisesRegex(ValueError, "canonical"):
                identity.approval(self.matrix, info)
            with patch.object(control, "DB", other), self.assertRaisesRegex(ValueError, "canonical"):
                identity.charge("ignis", "seedance-2-5-draft")

    def test_debit_bound_to_worker_and_single_approval(self):
        self.save(self.matrix)
        self.grant()
        with closing(control.connect()) as con, patch.object(lanes, "ensure_scheduler"), \
                patch.object(admission, "preflight", return_value=(True,{})):
            job = controller.submit(con, self.args)["job_id"]
            self.assertTrue(controller.submit(con, self.args)["replay"])
            self.args.key = "different"
            with self.assertRaisesRegex(ValueError, "already reserved"):
                controller.submit(con, self.args)
            con.execute("UPDATE jobs SET pid=123,status='running'")
            with patch.dict(os.environ, FACTORYCTL_JOB_ID=job), patch.object(os, "getpgrp", return_value=123, create=True):
                model = identity.SERVICES["ignis"][0]
                with self.assertRaises(ValueError):
                    identity.charge("creative", identity.SERVICES["creative"][0])
                with self.assertRaisesRegex(ValueError, "unapproved"):
                    identity.charge("ignis", "different-model")
                self.grant(budget_minor=500)
                with self.assertRaisesRegex(ValueError, "changed approval"):
                    identity.charge("ignis", model, 4)
                self.grant()
                identity.charge("ignis", model, 4)
                with self.assertRaisesRegex(ValueError, "exceeds reservation"):
                    identity.charge("ignis", model, 1)
            used = con.execute("SELECT used FROM external_reservations").fetchone()[0]
            self.assertEqual(json.loads(used), {"ignis":4})
            con.execute("UPDATE jobs SET status='failed_verify',pid=NULL")
            self.matrix["authorization"] = "new-approval"
            self.save(self.matrix)
            info = self.grant()
            with self.assertRaisesRegex(ValueError, "missing or invalid"):
                controller.submit(con, self.args)
            recon = self.db.parent/"reconciliations"
            recon.mkdir()
            (recon/(job+".json")).write_text(json.dumps(dict(job=job, currency="CNY", outcome="settled",
                                               scope_sha256=info["scope_sha256"], actual_minor=250)))
            self.assertNotEqual(controller.submit(con, self.args)["job_id"], job)


if __name__ == "__main__":
    unittest.main()
