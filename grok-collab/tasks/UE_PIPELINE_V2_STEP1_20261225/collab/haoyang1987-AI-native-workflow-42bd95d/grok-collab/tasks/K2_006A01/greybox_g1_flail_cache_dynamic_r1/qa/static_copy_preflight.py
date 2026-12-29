"""Stage A only. Read frozen inputs and copy the blend plus 270 cache files."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import stat
from datetime import datetime, timezone, timedelta
import zipfile

W = Path(r"C:\Users\Administrator\k2_replica\K2_006A01_cache_dynamic_r1_20261117_1726")
SOURCE = Path(r"C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r10")
SESSION = "01a1e8e5-aa44-7650-b61f-6355d81e7619"
BLEND = Path("work/K2_006A01_greybox_g1_flail.blend")
CACHE = Path("work/blendcache_K2_006A01_greybox_g1_flail")
ZONE = timezone(timedelta(hours=8))
EXPECTED = {
    "EXIT_G1_FLAIL_r10.json": "d075157b1ce2c9858fd943f3405bfb5cb4774c834a87fb9eb463bd18fefd271a",
    "qa/cache_reopened.json": "6dcf2f7c5e7e64e8a710f89f53225b36175a8404904c5f07b2b38a0df1f467ab",
    BLEND.as_posix(): "16f6627be1a01c2941d1824fd63d0773867688a6db290d3351fa7f402900d6a8",
    "EXIT_G1_FLAIL_r10.validation.json": "1fa47b8390ef448a4cbb9be3557d38c010ce65c126b60998f228f8c9efd86304",
    "ASK_G1_FLAIL_r10.json": "39c15693d193fe27896bb6ed1e6d2ab6c29782c8bd6189b45894872d4f28a1ea",
}
RULES = {
    "_rules/PLAN_CACHE_DYNAMIC_r1.md": "ca8d3b4430a96c8991771e40a6a7390ef543c325085e5d1e1649393571ae58fb",
    "_rules/PLAN_CACHE_DYNAMIC_r1.html": "2941dda9f3051a04c73e2b4f7476ef9c0586223b7505571f94d7b19b8cfa81b1",
    "_rules/codex-dispatch.md": "6b440d7188acec76b7b943e0a634e0bfda7e2d40054f931c2f96f93901aa6e3b",
    "_rules/blender-greybox-delivery.md": "e33af2a4fa7441e30ad2fb15f8691abc033ddaff962a5c2e48c918288158f16e",
}


def timestamp():
    return datetime.now(ZONE).isoformat()


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def measure(path):
    before = path.stat()
    sha = digest(path)
    after = path.stat()
    if (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
        raise RuntimeError(f"Input changed during hashing: {path}")
    return {"path": str(path), "sha256": sha, "bytes": after.st_size,
            "mtime_ns": after.st_mtime_ns, "attributes": after.st_file_attributes}


def write_new(relative, value):
    path = W / relative
    path.resolve().relative_to(W.resolve())
    with path.open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2)
        stream.write("\n")


def main():
    started = timestamp()
    checks = []
    for root, expected_files in ((W, RULES), (SOURCE, EXPECTED)):
        for relative, expected in expected_files.items():
            actual = measure(root / relative)
            checks.append({"expected_sha256": expected, "measured": actual,
                           "expected_source": "current_user_request", "matches": actual["sha256"] == expected})
    write_new("qa/frozen_identity.json", {"session": SESSION, "checked_at": timestamp(), "checks": checks})
    if not all(check["matches"] for check in checks):
        raise RuntimeError("Frozen SHA mismatch. No copy performed.")

    source_exit = json.loads((SOURCE / "EXIT_G1_FLAIL_r10.json").read_text(encoding="utf-8-sig"))
    exit_evidence = {row["path"].replace("\\", "/"): row["sha256"] for row in source_exit["evidence"]}
    for relative in (BLEND.as_posix(), "qa/cache_reopened.json"):
        if exit_evidence[relative] != EXPECTED[relative]:
            raise RuntimeError(f"Frozen identifier disagrees with source EXIT: {relative}")
    if source_exit["result"] != "ASK":
        raise RuntimeError("Source production result mismatch")

    reopened = json.loads((SOURCE / "qa/cache_reopened.json").read_text(encoding="utf-8-sig"))
    inventories = {}
    for key in ("cache_inventory_before", "cache_inventory_after"):
        records = reopened[key]
        mapped = {}
        for row in records:
            relative = Path(row["path"]).relative_to(SOURCE)
            if relative.parent != CACHE or relative.name in mapped:
                raise RuntimeError(f"Unexpected or duplicate cache path: {relative}")
            mapped[relative.name] = row
        if len(mapped) != 270:
            raise RuntimeError(f"Expected 270 unique cache files: {key}")
        inventories[key] = mapped
    source_entries = list((SOURCE / CACHE).iterdir())
    measured_names = {item.name for item in source_entries}
    expected_names = set(inventories["cache_inventory_before"])
    if measured_names != expected_names or measured_names != set(inventories["cache_inventory_after"]):
        raise RuntimeError("Source cache set mismatch")

    relative_paths = [BLEND] + [CACHE / name for name in sorted(measured_names)]
    source_baseline = []
    for relative in relative_paths:
        path = SOURCE / relative
        if path.is_symlink() or path.stat().st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT:
            raise RuntimeError(f"Unexpected reparse input: {path}")
        actual = measure(path)
        if relative == BLEND and actual["sha256"] != EXPECTED[BLEND.as_posix()]:
            raise RuntimeError("Source blend differs from frozen SHA at baseline capture")
        if relative != BLEND:
            for inventory in inventories.values():
                expected = inventory[relative.name]
                if any(actual[key] != expected[key] for key in ("sha256", "bytes", "mtime_ns")):
                    raise RuntimeError(f"Source cache differs from frozen inventory: {path}")
        source_baseline.append({"relative_path": relative.as_posix(), "measured": actual})

    if (W / "work").exists():
        raise RuntimeError("W/work already exists. Refusing reuse or overwrite.")
    (W / CACHE).mkdir(parents=True)
    copies = []
    for record in source_baseline:
        relative = Path(record["relative_path"])
        target = W / relative
        target.resolve().relative_to(W.resolve())
        shutil.copy2(SOURCE / relative, target)
        copied = measure(target)
        original = record["measured"]
        if any(copied[key] != original[key] for key in ("sha256", "bytes", "mtime_ns")):
            raise RuntimeError(f"Copy identity mismatch: {target}")
        copies.append({"relative_path": relative.as_posix(), "source": original, "copy": copied,
                       "matches": True, "readonly_attribute": bool(copied["attributes"] & stat.FILE_ATTRIBUTE_READONLY),
                       "os_access_write": os.access(target, os.W_OK)})
    if {item.name for item in (W / CACHE).iterdir()} != expected_names:
        raise RuntimeError("Copied cache set mismatch")
    copy_writable = all(not row["readonly_attribute"] and row["os_access_write"] for row in copies)
    if not copy_writable:
        raise RuntimeError("Copy is not ordinarily writable")
    manifest = {
        "session": SESSION, "stage": "G1_FLAIL_CACHE_DYNAMIC_r1", "started_at": started,
        "completed_at": timestamp(), "source_root": str(SOURCE), "copy_root": str(W),
        "source_exit_sha256": EXPECTED["EXIT_G1_FLAIL_r10.json"], "production_r10_result": source_exit["result"],
        "inventory_authority": {"path": str(SOURCE / "qa/cache_reopened.json"),
                                "sha256": EXPECTED["qa/cache_reopened.json"],
                                "fields": ["cache_inventory_before", "cache_inventory_after"]},
        "cache_expected_count": 270, "cache_source_count": len(source_entries), "cache_copy_count": len(copies) - 1,
        "cache_missing": [], "cache_extra": [], "comparison_fields": ["sha256", "bytes", "mtime_ns"],
        "all_items_match_both_frozen_inventories": True, "copy_ordinarily_writable": copy_writable,
        "write_access_check_scope": "Windows file attributes and os.access, no write attempt on source or copy inputs",
        "cache_settings_from_frozen_report": {key: reopened["entry_status"][key] for key in
                                              ("name", "filepath", "index", "use_external", "use_disk_cache", "frame_start", "frame_end")},
        "path_semantics": {"blend_basename_preserved": True, "relative_cache_layout_preserved": True,
                           "cache_absolute_path_changed": True, "in_place_replay": False,
                           "source_cache_directory": str(SOURCE / CACHE), "copy_cache_directory": str(W / CACHE),
                           "basis": "Frozen report has use_external=false and filepath empty. Copied location changes derived absolute cache path."},
        "files": copies, "verdict": "PASS", "verdict_scope": "frozen_input_identity_and_copy_only",
    }
    write_new("input_manifest.json", manifest)

    version_path = SOURCE / "qa/blender_version.json"
    version_record = measure(version_path)
    if version_record["sha256"] != exit_evidence["qa/blender_version.json"]:
        raise RuntimeError("Version report differs from source EXIT")
    version = json.loads(version_path.read_text(encoding="utf-8-sig"))
    executable = Path(version["path"])
    package = executable.parent.parent / "blender-5.2.4-windows-x64.zip"
    package_actual = measure(package)
    exe_actual = measure(executable)
    expected_package = "bbd78f8931dc940444da4ff2983374930f9f5c092ae0e330588e9760bb9d967c"
    if package_actual["sha256"] != expected_package:
        raise RuntimeError("Official package SHA mismatch")
    with zipfile.ZipFile(package) as archive:
        member = "blender-5.2.4-windows-x64/blender.exe"
        with archive.open(member) as stream:
            packaged_exe_sha = hashlib.file_digest(stream, "sha256").hexdigest()
    executable_bytes = executable.read_bytes()
    package_report = {
        "session": SESSION, "checked_at": timestamp(), "expected_version": "5.2.4 LTS",
        "expected_build": "cd5dc428cce1", "expected_package_sha256": expected_package,
        "expected_source": "current_user_request", "package": package_actual, "executable": exe_actual,
        "zip_member": member, "zip_member_sha256": packaged_exe_sha,
        "exe_matches_package_member": packaged_exe_sha == exe_actual["sha256"],
        "expected_build_ascii_present": b"cd5dc428cce1" in executable_bytes,
        "build_string_semantics": "Static byte-string presence only. Runtime bpy identity has not been observed.",
        "frozen_version_report": version_record, "historical_version": version,
        "bpy_check": {"status": "not_run", "reason": "Stage A isolation is unproven. Blender was not launched."},
        "verdict": "PASS" if packaged_exe_sha == exe_actual["sha256"] else "ASK",
        "verdict_scope": "frozen_package_sha_and_installed_executable_mapping_only",
    }
    write_new("qa/package_identity.json", package_report)
    print(json.dumps({"copy_verdict": manifest["verdict"], "cache_files": 270, "copied_total": len(copies),
                      "package_verdict": package_report["verdict"], "blender_hosts_started": 0, "completed_at": timestamp()}))


if __name__ == "__main__":
    main()
