"""Local synthetic files only. No team configuration or archive source required."""
import io
import json
import os
import stat
import sys
import tempfile
import unittest
import zipfile
from argparse import Namespace
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from ue_mat_lib import archives, storage
from ue_mat_lib.local import local_path


class Safety(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(dir=local_path(Path.cwd(), {}))
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        self.uid = "a" * 32
        self.root = self.base / (storage.PREFIX + self.uid)
        self.reg = self.root.with_suffix(".json")
        (self.root / "archive").mkdir(parents=True)
        (self.root / "project").mkdir()
        self.one = self.root / "project" / "one.txt"
        self.one.write_bytes(b"ours")
        self.reg.write_text(json.dumps(dict(schema=storage.REGISTRY, id=self.uid, directory=str(self.root),
                                            source="99999/a.zip", files=storage.snapshot(self.root))), encoding="utf8")

    def clean(self, **opts):
        args = Namespace(**dict(dict(id=None, kit=None, path=None, dry_run=False), **opts))
        with redirect_stdout(io.StringIO()):
            return storage.clean(args, {}, self.base)

    def test_empty_selector(self):
        for key in ("path", "id", "kit"):
            with self.assertRaises(ValueError):
                self.clean(**{key: ""})
        self.assertTrue(self.one.exists())

    def test_extra_file(self):
        (self.root / "other").write_bytes(b"unregistered")
        with self.assertRaises(ValueError):
            self.clean()
        self.assertEqual((self.root / "other").read_bytes(), b"unregistered")
        self.assertTrue(self.one.exists())

    def test_replaced_file(self):
        self.one.rename(self.base / "held")
        self.one.write_bytes(b"ours")
        with self.assertRaises(ValueError):
            self.clean()
        self.assertTrue(self.one.exists())

    def test_sibling_and_read_only(self):
        sibling = self.base / "other"
        sibling.write_bytes(b"keep")
        self.one.chmod(stat.S_IREAD)
        self.clean(id=self.uid)
        self.assertEqual(sibling.read_bytes(), b"keep")
        self.assertFalse(self.root.exists() or self.reg.exists())

    def test_manifest_outside(self):
        sibling = self.base / "other"
        sibling.write_bytes(b"keep")
        manifest = json.loads(self.reg.read_text(encoding="utf8"))
        manifest["files"]["../other"] = storage.identity(sibling)
        self.reg.write_text(json.dumps(manifest),encoding="utf8")
        with self.assertRaises(ValueError):
            self.clean()
        self.assertTrue(self.one.exists() and sibling.exists())

    def test_bad_paths_and_source_roots(self):
        for name in ("../child", "a/../../b", "/root", "\\root", "file:stream", "con.txt", "a. /z"):
            with self.assertRaises(ValueError, msg=name):
                storage.safe_name(name)
        for key in ("nas_readonly_source", "nas_writable_index_root"):
            with self.assertRaises(ValueError):
                local_path(self.one, {key: str(self.base)})

    def test_bad_zip(self):
        src = self.base / "bad.zip"
        for name in ("../leak", "link"):
            with zipfile.ZipFile(src,"w") as z:
                info = zipfile.ZipInfo(name)
                if name == "link":
                    info.external_attr = (stat.S_IFLNK | 0o777) << 16
                z.writestr(info, b"invalid")
            with self.assertRaises(ValueError):
                storage.layout(src, None)
        self.assertFalse((self.base / "leak").exists())

    def test_low_space(self):
        with patch("shutil.disk_usage",return_value=Namespace(free=5)), redirect_stdout(io.StringIO()):
            with self.assertRaises(ValueError):
                storage.check_space(self.base, 6)

    def test_index_errors_and_refresh(self):
        src = self.base / "source"
        src.mkdir()
        (src / "bad.zip").write_bytes(b"broken")
        (src / "unavailable.temp").touch()
        with zipfile.ZipFile(src / "sample.zip","w") as z:
            z.writestr("demo/Content/Maps/m.umap", b"")
            z.writestr("demo/Config/read.ini", b"")
        data = archives.generate(src)
        self.assertEqual(data["summary"]["types"], {"unknown": 1, "ue_project": 1})
        self.assertEqual(data["summary"]["failed"], 1)
        self.assertEqual(data["summary"]["skipped"], {"incomplete": 1})
        self.assertIn("BadZipFile",data["archives"][0]["error"])
        self.assertEqual(archives.generate(src,previous=data)["summary"]["reused"], 1)


if __name__ == "__main__":
    unittest.main()
