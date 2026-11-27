"""Close the blocked static preflight. No Blender or external actions."""
import hashlib
import json
from pathlib import Path
from datetime import datetime, timedelta, timezone

W = Path(r"C:\Users\Administrator\k2_replica\K2_006A01_cache_dynamic_r1_20261117_1726")
SESSION = "01a1e8e5-aa44-7650-b61f-6355d81e7619"
ZONE = timezone(timedelta(hours=8))
STAGE = "G1_FLAIL_CACHE_DYNAMIC_r1"
REASON = "A_ISOLATION_UNPROVEN_SOURCE_WRITABLE"


def now():
    return datetime.now(ZONE).isoformat()


def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def read(relative):
    return json.loads((W / relative).read_text(encoding="utf-8-sig"))


def write_text(relative, text):
    path = W / relative
    path.resolve().relative_to(W.resolve())
    if "\r" in text:
        raise ValueError("CR is forbidden in new products")
    with path.open("x", encoding="utf-8", newline="\n") as stream:
        stream.write(text)


def write_json(relative, value):
    write_text(relative, json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def measure(path):
    before = path.stat()
    value = {"path": str(path), "sha256": sha(path), "bytes": before.st_size,
             "mtime_ns": before.st_mtime_ns}
    after = path.stat()
    if (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
        raise RuntimeError(f"File changed during final hashing: {path}")
    return value


def main():
    manifest = read("input_manifest.json")
    isolation = read("qa/isolation_review.json")
    package = read("qa/package_identity.json")
    frozen = read("qa/frozen_identity.json")
    environment = read("qa/environment_paths.json")
    if isolation["verdict"] != "ASK":
        raise RuntimeError("Closeout is specifically for the recorded isolation ASK")

    end_rows = []
    differences = []
    for baseline in manifest["files"]:
        row = {"relative_path": baseline["relative_path"]}
        for side in ("source", "copy"):
            actual = measure(Path(baseline[side]["path"]))
            changed = [key for key in ("sha256", "bytes", "mtime_ns") if actual[key] != baseline[side][key]]
            row[side] = actual
            row[side + "_changed_fields"] = changed
            if changed:
                differences.append({"side": side, "path": actual["path"], "changed_fields": changed})
        end_rows.append(row)
    expected_names = {Path(row["relative_path"]).name for row in manifest["files"][1:]}
    sets = []
    for side in ("source", "copy"):
        directory = Path(manifest["files"][1][side]["path"]).parent
        actual_names = {path.name for path in directory.iterdir()}
        item = {"side": side, "path": str(directory), "count": len(actual_names),
                "missing": sorted(expected_names - actual_names), "extra": sorted(actual_names - expected_names)}
        sets.append(item)
        if item["missing"] or item["extra"]:
            differences.append(item)
    frozen_end = []
    for item in frozen["checks"]:
        actual = measure(Path(item["measured"]["path"]))
        changed = [key for key in ("sha256", "bytes", "mtime_ns") if actual[key] != item["measured"][key]]
        frozen_end.append({"expected_sha256": item["expected_sha256"], "measured": actual, "changed_fields": changed})
        if changed:
            differences.append({"path": actual["path"], "changed_fields": changed})
    end = {"session": SESSION, "checked_at": now(), "baseline": "input_manifest.json",
           "comparison_fields": ["sha256", "bytes", "mtime_ns"], "cache_sets": sets,
           "files": end_rows, "frozen_inputs": frozen_end, "differences": differences,
           "source_unchanged": not any(row["source_changed_fields"] for row in end_rows) and not sets[0]["missing"] and not sets[0]["extra"],
           "copy_unchanged": not any(row["copy_changed_fields"] for row in end_rows) and not sets[1]["missing"] and not sets[1]["extra"],
           "verdict": "PASS" if not differences else "ASK",
           "scope": "end_state_comparison_only", "proves_no_intermediate_writes": False}
    write_json("end_of_run_manifest.json", end)

    header = {"session": SESSION, "model": "gpt-6-astra", "effort": "ultra", "speed": "default",
              "speed_basis": "Runner command line -Speed default. HEADER speed=not_in_header.",
              "header_ok_at": "2026-11-17T17:46:27+08:00", "deadline": "2026-11-17T19:16:27+08:00",
              "runner_started_at": "2026-11-17T17:45:26.2977994+08:00", "hop": 1, "try": 1,
              "header_file": "logs/HEADER_CACHE_DYNAMIC_r1.txt", "header_sha256_at_review": sha(W / "logs/HEADER_CACHE_DYNAMIC_r1.txt"),
              "runner_pid": 48844, "codex_wrapper_pid": 51128, "blender_pid": None,
              "lock_ownership": "Current runner 48844, explicitly recognized by user", "agent_lock_edits": 0,
              "pid_snapshot_source": "One Win32_Process snapshot, tool output ending 2026-11-17T17:46:15.5385499+08:00",
              "pid_snapshot": [{"pid": 48844, "name": "powershell.exe", "parent_pid": 51552, "role": "current_runner"},
                               {"pid": 51128, "name": "cmd.exe", "parent_pid": 48844, "role": "current_codex_wrapper"},
                               {"pid": 51668, "name": "ChatGPT.exe", "parent_pid": 44424, "role": "reused_pid_of_unrelated_app"}],
              "snapshot_absent_requested_pids": [49804, 48168], "snapshot_blender_count": 0,
              "process_polling_calls": 0, "verdict": "HEADER_OK"}
    write_json("qa/header_pid.json", header)

    preflight = {"session": SESSION, "stage": STAGE, "checked_at": now(), "verdict": "ASK", "all_pass": False,
                 "stop_reason": REASON, "commands": "qa/commands.json", "header": "qa/header_pid.json",
                 "checks": [
                     {"check": "frozen_identifiers", "expected": "User SHA pins, blend/cache identifiers cross-checked with frozen r10 EXIT", "measured": "All matched", "verdict": "PASS", "evidence": "qa/frozen_identity.json"},
                     {"check": "copy_inventory", "expected": "One blend and exactly 270 cache files matching both frozen inventories", "measured": "271 copied files, matching SHA/bytes/mtime_ns, no extra or missing cache", "verdict": manifest["verdict"], "evidence": "input_manifest.json"},
                     {"check": "package_and_executable", "expected": {"version": "5.2.4 LTS", "build": "cd5dc428cce1", "zip_sha256": package["expected_package_sha256"]}, "measured": {"zip_sha256": package["package"]["sha256"], "exe_sha256": package["executable"]["sha256"], "exe_matches_zip_member": package["exe_matches_package_member"], "build_ascii_present": package["expected_build_ascii_present"]}, "verdict": package["verdict"], "evidence": "qa/package_identity.json"},
                     {"check": "existing_isolation", "expected": "Existing mechanism confines persistent writes to W and protects source without changes", "measured": "Administrator FullControl on source, danger-full-access runner, no confinement in reviewed launch chain", "verdict": "ASK", "evidence": "qa/isolation_review.json"},
                     {"check": "temp_and_persistence", "expected": "Necessary I/O works within existing W confinement", "measured": environment, "verdict": "ASK", "process_temp_adjustments": []},
                     {"check": "autoexec_drivers_callbacks_link_dependencies", "expected": "Complete static evidence before loading", "measured": "Current launch chain reviewed. No complete verified static project/config dependency record is available in reviewed inputs.", "verdict": "unverified", "further_inspection": "Stopped at isolation ASK. No project loaded or script execution semantics changed."},
                     {"check": "end_state", "expected": "Source and copy blend plus all caches match A baseline", "measured": {"differences": differences}, "verdict": end["verdict"], "evidence": "end_of_run_manifest.json"}
                 ], "path_semantics": manifest["path_semantics"],
                 "source_instruction_read_only": True, "source_os_write_protection_proven": False,
                 "all_persistence_confined_to_W_proven": False, "necessary_io_unblocked_proven": False,
                 "B": {"status": "not_run", "reason": REASON, "new_host_count": 0, "load_count": 0, "f2_count": 0},
                 "production_r10_result": "ASK", "internal_cause": "unknown"}
    write_json("preflight.json", preflight)

    commands = {"session": SESSION, "recorded_at": now(), "entries": [
        {"operation": "Read current instructions", "command": "Get-Content -Encoding UTF8 -Raw for BRIEF.md, K2.md, PLAN and the two supplied skills; extract AGENTS section 6 only"},
        {"operation": "Current session header", "command": "Get-Content logs/codex_CACHE_DYNAMIC_r1_try.log -TotalCount 24; Get-Content logs/HEADER_CACHE_DYNAMIC_r1.txt", "scope": "Current session only"},
        {"operation": "One process ownership snapshot", "command": "Get-CimInstance Win32_Process then filter requested PIDs, current W command lines and blender names", "snapshot_time": "2026-11-17T17:46:15+08:00", "repeat_count": 0},
        {"operation": "Existing launch and ACL review", "command": "Static file reads, Get-Acl, Get-Item, WindowsIdentity.GetCurrent, WindowsPrincipal.IsInRole", "evidence": "qa/isolation_review.json"},
        {"operation": "Text search fallback", "command": "rg was unavailable; Select-String -LiteralPath current runner -Pattern ask/validation/speed/HEADER fields -Context 3,4"},
        {"operation": "Environment", "command": "Environment.GetEnvironmentVariable for TEMP, TMP, APPDATA, LOCALAPPDATA, USERPROFILE, selected BLENDER_USER/SYSTEM variables", "evidence": "qa/environment_paths.json"},
        {"operation": "Reviewed A static copy", "command": "C:/Users/Administrator/AppData/Local/Programs/Python/Python312/python.exe -B qa/static_copy_preflight.py", "review": "qa/script_review.json", "exit_code": 0, "completed_at": "2026-11-17T17:51:24.944195+08:00"},
        {"operation": "Reviewed closeout", "command": "C:/Users/Administrator/AppData/Local/Programs/Python/Python312/python.exe -B qa/closeout.py", "review": "qa/closeout_review.json"},
        {"operation": "Blender dynamic command", "status": "not_run", "reason": REASON}
    ], "writes": "New products under W only", "python_encoding": "PYTHONIOENCODING=utf-8 for the script process output", "blender_environment_adjustments": []}
    write_json("qa/commands.json", commands)

    not_run = {"session": SESSION, "sequence": 0, "time": now(), "record_type": "not_run",
               "reason": REASON, "load_count": 0, "f2_count": 0, "blender_pid": None}
    write_text("S0S1.jsonl", json.dumps(not_run, ensure_ascii=False) + "\n")
    write_text("logs/blender.stdout.log", "not_run\nreason=A_ISOLATION_UNPROVEN_SOURCE_WRITABLE\n")
    write_text("logs/blender.stderr.log", "not_run\nreason=A_ISOLATION_UNPROVEN_SOURCE_WRITABLE\n")
    write_json("qa/dynamic_script_status.json", {"session": SESSION, "status": "not_run", "script_created": False,
               "reason": REASON, "reviewed_static_script": "qa/static_copy_preflight.py", "review": "qa/script_review.json"})

    ask = {"result": "ASK", "state": "waiting_ask", "session": SESSION, "stage": STAGE,
           "ask": [{"id": "K2_006A01-CACHE_DYNAMIC_r1-1", "title": "隔离门未通过，如何处置本阶段", "facts": "源工程ACL授予当前Administrator FullControl；现有runner未证明写入限W。工程及270缓存核验通过，加载/F2均为0。证据见preflight.json与qa/isolation_review.json。",
                    "options": ["保持ASK，补齐经审定的隔离方案及授权后，用新BRIEF开启新会话", "结束本轮诊断，保留现有证据及r10 ASK"], "recommend": 0, "after": "新会话按 BRIEF"}]}
    ask_text = json.dumps(ask, ensure_ascii=False, separators=(",", ":"))
    write_text("ASK_CACHE_DYNAMIC_r1.json", ask_text)
    write_text("qa/ASK_CACHE_DYNAMIC_r1.before_runner.json", ask_text)
    write_json("qa/runner_handoff.json", {"session": SESSION, "state": "waiting_ask", "lock_owner_pid": 48844,
               "agent_lock_modifications": 0, "validator": "_runner/validate_exit.ps1", "validator_sha256": sha(W / "_runner/validate_exit.ps1"),
               "validation_status": "pending_official_runner_after_session_exit", "validation_path": "EXIT_CACHE_DYNAMIC_r1.validation.json",
               "ask_backup": "qa/ASK_CACHE_DYNAMIC_r1.before_runner.json", "ask_backup_sha256": sha(W / "qa/ASK_CACHE_DYNAMIC_r1.before_runner.json"),
               "box_recycle": {"status": "not_run", "pc_root": str(W), "box_root": "/workspace/tasks/K2_006A01/greybox_g1_flail_cache_dynamic_r1/", "reason": "Current session output is restricted to W and uploading/external messages are forbidden."}})

    completed = now()
    timeline = [
        {"time": header["runner_started_at"], "event": "runner_started", "pid": 48844},
        {"time": header["header_ok_at"], "event": "HEADER_OK", "deadline": header["deadline"]},
        {"time": isolation["observed_at"], "event": "source_acl_and_launch_review", "result": "ASK"},
        {"time": manifest["started_at"], "event": "reviewed_static_copy_started"},
        {"time": manifest["completed_at"], "event": "271_input_files_copied_and_verified"},
        {"time": package["checked_at"], "event": "package_and_executable_mapping_verified"},
        {"time": end["checked_at"], "event": "full_end_inventory_completed", "differences": len(differences)},
        {"time": completed, "event": "ASK_closeout", "new_host_count": 0, "load_count": 0, "f2_count": 0}
    ]
    write_text("timeline.jsonl", "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in timeline))

    evidence_paths = ["input_manifest.json", "end_of_run_manifest.json", "preflight.json", "qa/frozen_identity.json",
                      "qa/package_identity.json", "qa/isolation_review.json", "qa/environment_paths.json", "qa/header_pid.json",
                      "qa/commands.json", "qa/static_copy_preflight.py", "qa/script_review.json", "qa/closeout.py",
                      "qa/closeout_review.json", "qa/dynamic_script_status.json", "qa/runner_handoff.json",
                      "qa/ASK_CACHE_DYNAMIC_r1.before_runner.json", "timeline.jsonl", "S0S1.jsonl",
                      "logs/blender.stdout.log", "logs/blender.stderr.log"]
    evidence = [{"check": Path(relative).stem, "path": relative, "sha256": sha(W / relative)} for relative in evidence_paths]
    lines = ["# K2_006A01 有限动态观察收口", "", "## 当前", "",
             "本阶段结果为 ASK，状态为 waiting_ask。A 阶段隔离前提未成立，B 标记为 not_run。",
             f"会话 `{SESSION}`，模型 `gpt-6-astra`，推理强度 `ultra`，速度 `default`，hop=1，try=1。",
             f"HEADER_OK 为 2026-11-17 17:46:27+08:00，截止为 19:16:27+08:00，收口为 {completed}。",
             "", "## 事实", "",
             "- 冻结 r10 的 EXIT、cache_reopened、工程、validation、ASK 及指定 PLAN/技能 SHA 均匹配。",
             "- 新 W 已复制工程及全部 270 个缓存。文件集合、SHA、长度、mtime_ns 与源及两份冻结缓存清单逐项一致。",
             "- 副本保留 blend 基名、缓存名、索引及 work 相对布局，文件普通可写。",
             "- 官方 ZIP SHA 匹配，实际 exe 的 SHA 与 ZIP 内 blender.exe 一致，静态可见指定 build 字符串。",
             "- 当前 Administrator 对源工程及已核源目录具有 FullControl，启动链使用 danger-full-access。",
             "- TEMP/TMP 位于用户临时目录，现有启动链未证明持久写入均受 W 范围约束。",
             f"- 末端源工程、源 270 缓存及副本全量复核差异数为 {len(differences)}。",
             "- 本会话 Blender 新宿主、加载及 F2 调用次数均为 0，S0S1 与 Blender 输出日志明确记录 not_run。",
             "", "## 解释与未知", "",
             "缓存冻结记录为 use_external=false、filepath 为空。副本位置使缓存绝对路径改变，该差异已写入清单。",
             "末端文件一致只能支持本次末端比较。internal_cause 保持 unknown，production_r10_result 保持 ASK。",
             "自动执行、驱动、回调和链接依赖的完整静态证明仍缺失，必要自然 I/O 条件尚待核实。运行时 bpy 版本核验未执行。",
             "", "## 下一步", "",
             "ASK 已落盘。需按 ASK 处置隔离缺口，再依据新的 BRIEF 决定后续。当前会话按阻塞条件退出。",
             "官方 runner 将在会话退出后调用现有独立 validator，EXIT_CACHE_DYNAMIC_r1.validation.json 当前待生成。",
             "", "## 软注", "",
             "RUNNING.lock 由本次 runner 48844 持有，agent 修改次数为 0。waiting_ask 通过最终 ask 块交由 runner 收口。",
             "静态复制脚本在执行前经审核修正了基线冻结 SHA 复核，旧稿已备份，实际执行使用已记录的最终 SHA。",
             "PC 到 box 的目标映射已记录，本轮回收状态为 not_run。",
             "", "## 证据", ""]
    lines.extend(f"- `{row['path']}` SHA256 `{row['sha256']}`" for row in evidence)
    write_text("STATUS.md", "\n".join(lines) + "\n")
    evidence.append({"check": "STATUS", "path": "STATUS.md", "sha256": sha(W / "STATUS.md")})
    exit_record = {"result": "ASK", "state": "waiting_ask", "session": SESSION, "stage": STAGE,
                   "scope": "limited_dynamic_observation", "production_r10_result": "ASK", "internal_cause": "unknown",
                   "hop": 1, "try": 1, "completed_at": completed, "header_ok_at": header["header_ok_at"], "deadline": header["deadline"],
                   "new_host_count": 0, "load_count": 0, "f2_count": 0, "actual_load_count": 0, "actual_f2_count": 0,
                   "stop_reason": REASON, "preflight_all_pass": False, "dynamic_status": "not_run",
                   "source_unchanged_at_end": end["source_unchanged"], "copy_unchanged_at_end": end["copy_unchanged"],
                   "end_differences": differences, "validation_status": "pending_official_runner_after_session_exit",
                   "evidence": evidence}
    write_json("EXIT_CACHE_DYNAMIC_r1.json", exit_record)
    print(json.dumps({"result": "ASK", "state": "waiting_ask", "end_differences": len(differences),
                      "evidence_count": len(evidence), "completed_at": completed}))


if __name__ == "__main__":
    main()
