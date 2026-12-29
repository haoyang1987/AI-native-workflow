#!/usr/bin/env python3
# Generate remaining _pc_stage_g1_flail_r7 files from r6 pack + new BRIEF/TASK/AGENTS
# and the official r7 playback script already frozen by Jarvis.
# Never writes into _pc_stage_g1_flail_r6 or r1-r6 trees.
from __future__ import annotations
import hashlib, pathlib

SRC = pathlib.Path("/workspace/tasks/K2_006A01/_pc_stage_g1_flail_r6")
DST = pathlib.Path("/workspace/tasks/K2_006A01/_pc_stage_g1_flail_r7")
BRIEF_SRC = pathlib.Path("/workspace/tasks/K2_006A01/BRIEF_G1_FLAIL_r7.md")
TASK_SRC = pathlib.Path("/workspace/tasks/K2_006A01/TASK.md")
AGENTS_SRC = pathlib.Path("/workspace/tasks/_rules/AGENTS.md")
K2_SRC = pathlib.Path("/workspace/tasks/_rules/K2.md")
PB_SRC = DST / "run_live_playback.py"
DIFF_SRC = DST / "playback_path_diff.json"

EXP_BRIEF = "8e132d823cdb7d67c67601e69478968c6a80a769d61ff7e11e98e466ba4c17b5"
EXP_TASK = "515ec9274d06d92736e7402e9f0c79ff6cc766f143052c8d19cd3587a421cb08"
EXP_AGENTS = "d2b1993858b8baf4b8aa4027d0868ae471ca7c3ef298b973931657bbc3aeca96"
EXP_K2 = "6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505"
EXP_MCP_PY = "ddc0db416929faed6567b90f2b50a0dc07b7e6fb6cc7cc1951fcfb90e4c5482e"
EXP_MCP_CMD = "b0bd0554762aafc616b714048e4d7acdb2c9cc1145bac6b61bf403993b9fe0bf"
EXP_G5 = "e044c58fab514d34fcbe4f6d020d93edfc758444dfe2533bb0b3909bc3b9221c"
OLD_G5 = "a4e8169d0bf89d9f1c459af693d6fb0ece24d4bc067b1cad43d226115fb63d63"
EXP_R6_EXIT = "fde83189066359f536a37b08ce95fbe3984ca17e93cdae6feffaed5d0143c092"
EXP_R6_VAL = "2d6a0248ef141c4dd06ae3502f4c5fcecaca8c8524c91cde5f72769809cc88a4"
EXP_R6_BLEND = "c9e24c716adb8532ce81b53b30a459a81d1221a39993697183efcc21e81de466"
R6_SESS = "01a1e336-31dd-75d0-8d4d-93a63d65a9ee"
EXP_R2_BLEND = "d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2"

def sha256(p: pathlib.Path) -> str:
    h = hashlib.sha256(); h.update(p.read_bytes()); return h.hexdigest()

def write_bytes(p: pathlib.Path, data: bytes) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(data)

def read_text(p: pathlib.Path) -> str:
    b = p.read_bytes()
    if b.startswith(b"\xef\xbb\xbf"):
        b = b[3:]
    return b.decode("utf-8")

def simple_current_r6_to_r7(text: str) -> str:
    text = text.replace("K2_006A01_greybox_g1_flail_r6", "K2_006A01_greybox_g1_flail_r7")
    text = text.replace("run_codex_g1_flail_r6", "run_codex_g1_flail_r7")
    text = text.replace("prompt_G1_FLAIL_r6", "prompt_G1_FLAIL_r7")
    text = text.replace("HEADER_G1_FLAIL_r6", "HEADER_G1_FLAIL_r7")
    text = text.replace("setup_g1_flail_r6", "setup_g1_flail_r7")
    text = text.replace("_g1_flail_r6_stage", "_g1_flail_r7_stage")
    text = text.replace("G1_FLAIL_r6", "G1_FLAIL_r7")
    return text

DST.mkdir(parents=True, exist_ok=True)
if not PB_SRC.exists():
    raise SystemExit("OFFICIAL_PLAYBACK_MISSING")
if sha256(PB_SRC) != EXP_G5:
    raise SystemExit(f"OFFICIAL_PLAYBACK_SHA {sha256(PB_SRC)} != {EXP_G5}")
old_pb = (SRC / "run_live_playback.py").read_bytes()
if hashlib.sha256(old_pb).hexdigest() != OLD_G5:
    raise SystemExit("R6_PLAYBACK_SOURCE_CHANGED do not proceed")
rev = PB_SRC.read_bytes().replace(
    b"K2_006A01_greybox_g1_flail_r7",
    b"K2_006A01_greybox_g1_flail_r6",
)
if rev != old_pb:
    raise SystemExit("REVERSE_REPLACE_NOT_EQUAL_TO_R6_SCRIPT")
if not DIFF_SRC.exists():
    raise SystemExit("DIFF_JSON_MISSING")

pairs = {
    "AGENTS.md": (AGENTS_SRC, EXP_AGENTS),
    "K2.md": (K2_SRC, EXP_K2),
    "BRIEF.md": (BRIEF_SRC, EXP_BRIEF),
    "TASK.md": (TASK_SRC, EXP_TASK),
    "mcp_bg_host.py": (SRC / "mcp_bg_host.py", EXP_MCP_PY),
    "mcp_blender.cmd": (SRC / "mcp_blender.cmd", EXP_MCP_CMD),
}
for name, (src, exp) in pairs.items():
    data = src.read_bytes()
    got = hashlib.sha256(data).hexdigest()
    if got != exp:
        raise SystemExit(f"SOURCE_SHA_MISMATCH {src} {got} != {exp}")
    write_bytes(DST / name, data)
    if sha256(DST / name) != exp:
        raise SystemExit(f"COPY_SHA_MISMATCH {name}")

if sha256(DST / "run_live_playback.py") != EXP_G5:
    raise SystemExit("PLAYBACK_MUTATED")

for name in [
    "launch.ps1", "launch_if_free.ps1", "wait_header.ps1", "check_header.ps1",
    "post.ps1", "stop_host.ps1", "start_host.ps1",
]:
    t = simple_current_r6_to_r7(read_text(SRC / name))
    if "K2_006A01_greybox_g1_flail_r6" in t:
        raise SystemExit(f"{name} still has r6 W path")
    if name == "start_host.ps1":
        t = t.replace("do not reuse r5/r4/r3/r2 session/host or r1", "do not reuse r6/r5/r4/r3/r2 session/host or r1")
        t = t.replace("G1_FLAIL_r6 work copy", "G1_FLAIL_r7 work copy")
        if "blender-5.2.4-windows-x64\\blender.exe" not in t:
            raise SystemExit("start_host missing 5.2.4 path")
    write_bytes(DST / name, t.encode("utf-8"))

rt = read_text(SRC / "run_codex_g1_flail_r6.ps1")
rt = simple_current_r6_to_r7(rt)
old_ban = "do not resume r5 01a1ddee-e34e-7273-bcce-13f4c35cb4dc"
new_ban = "do not resume r6 01a1e336-31dd-75d0-8d4d-93a63d65a9ee, r5 01a1ddee-e34e-7273-bcce-13f4c35cb4dc"
if old_ban in rt:
    rt = rt.replace(old_ban, new_ban)
if R6_SESS not in rt:
    needle = "New session only, hop=1, "
    if needle not in rt:
        raise SystemExit("runner ban needle missing")
    rt = rt.replace(needle, "New session only, hop=1, do not resume r6 01a1e336-31dd-75d0-8d4d-93a63d65a9ee, ")
if "priority is not allowed" not in rt:
    raise SystemExit("runner missing priority ban")
if "K2_006A01_greybox_g1_flail_r6" in rt:
    raise SystemExit("runner still has r6 as Root")
write_bytes(DST / "run_codex_g1_flail_r7.ps1", rt.encode("utf-8"))

# ---------- setup ----------
st = read_text(SRC / "setup_g1_flail_r6.ps1")
st = st.replace("# Install G1_FLAIL_r6 tree from _g1_flail_r6_stage", "# Install G1_FLAIL_r7 tree from _g1_flail_r7_stage")
st = st.replace(
    "Never writes r5 K2_006A01_greybox_g1_flail_r5, r4 K2_006A01_greybox_g1_flail_r4, r3 K2_006A01_greybox_g1_flail_r3, r2 K2_006A01_greybox_g1_flail_r2, r1 K2_006A01_greybox_g1_flail, or greybox_g1_phys.",
    "Never writes r6 K2_006A01_greybox_g1_flail_r6, r5 K2_006A01_greybox_g1_flail_r5, r4 K2_006A01_greybox_g1_flail_r4, r3 K2_006A01_greybox_g1_flail_r3, r2 K2_006A01_greybox_g1_flail_r2, r1 K2_006A01_greybox_g1_flail, or greybox_g1_phys.",
)
st = st.replace("/ r5 greybox_g1_flail_r5 / stitch trees.", "/ r5 greybox_g1_flail_r5 / r6 greybox_g1_flail_r6 / stitch trees.")
st = st.replace("$Stage='C:\\Users\\Administrator\\k2_replica\\_g1_flail_r6_stage'", "$Stage='C:\\Users\\Administrator\\k2_replica\\_g1_flail_r7_stage'")
st = st.replace("$W='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r6'", "$W='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r7'")
if "$R6=" not in st:
    st = st.replace(
        "$R5='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r5'\n",
        "$R6='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r6'\n$R5='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r5'\n",
    )
st = st.replace(f"$expBrief='3996816ee6368b70cc36a03c472c886a1af4a076a1c808fca113442338ce5602'", f"$expBrief='{EXP_BRIEF}'")
st = st.replace(f"$expTask='86d328291aeff4ce00505c27be13f6612fba023b1897391fa15ce812f0e7bb29'", f"$expTask='{EXP_TASK}'")
# AGENTS already current in r6 setup; keep same value
st = st.replace(f"$expScript='a4e8169d0bf89d9f1c459af693d6fb0ece24d4bc067b1cad43d226115fb63d63'", f"$expScript='{EXP_G5}'")
if "$expR6exit=" not in st:
    st = st.replace(
        f"$expR5blend='{EXP_R2_BLEND}'\n",
        f"$expR5blend='{EXP_R2_BLEND}'\n"
        f"$expR6exit='{EXP_R6_EXIT}'\n"
        f"$expR6val='{EXP_R6_VAL}'\n"
        f"$expR6blend='{EXP_R6_BLEND}'\n",
    )
st = st.replace(
    "if ($W -eq $R1 -or $W -eq $R2 -or $W -eq $R3 -or $W -eq $R4 -or $W -eq $R5 -or $W -eq $G1P)",
    "if ($W -eq $R1 -or $W -eq $R2 -or $W -eq $R3 -or $W -eq $R4 -or $W -eq $R5 -or $W -eq $R6 -or $W -eq $G1P)",
)
if "if (Test-Path \"$R6\\RUNNING.lock\")" not in st:
    st = st.replace(
        "if (Test-Path \"$R5\\RUNNING.lock\") { Write-Output 'R5_LOCK_EXISTS'; exit 2 }\n",
        "if (Test-Path \"$R6\\RUNNING.lock\") { Write-Output 'R6_LOCK_EXISTS'; exit 2 }\n"
        "if (Test-Path \"$R5\\RUNNING.lock\") { Write-Output 'R5_LOCK_EXISTS'; exit 2 }\n",
    )
st = st.replace(
    "if ((Test-Path \"$W\\work\\K2_006A01_greybox_g1_flail.blend\") -or (Test-Path \"$W\\EXIT_G1_FLAIL_r6.json\") -or (Test-Path \"$W\\EXIT_G1_FLAIL_r5.json\")",
    "if ((Test-Path \"$W\\work\\K2_006A01_greybox_g1_flail.blend\") -or (Test-Path \"$W\\EXIT_G1_FLAIL_r7.json\") -or (Test-Path \"$W\\EXIT_G1_FLAIL_r6.json\") -or (Test-Path \"$W\\EXIT_G1_FLAIL_r5.json\")",
)
r6_rows = (
    "  @(\"$R5\\work\\K2_006A01_greybox_g1_flail.blend\",$expR5blend,'R5_BLEND'),\n"
    "  @(\"$R6\\EXIT_G1_FLAIL_r6.json\",$expR6exit,'R6_EXIT'),\n"
    "  @(\"$R6\\EXIT_G1_FLAIL_r6.validation.json\",$expR6val,'R6_VAL'),\n"
    "  @(\"$R6\\work\\K2_006A01_greybox_g1_flail.blend\",$expR6blend,'R6_BLEND'),\n"
)
if "@(\"$R6\\EXIT_G1_FLAIL_r6.json\"" not in st:
    st = st.replace(
        "  @(\"$R5\\work\\K2_006A01_greybox_g1_flail.blend\",$expR5blend,'R5_BLEND'),\n",
        r6_rows,
    )
st = st.replace("Copy-Stage 'run_codex_g1_flail_r6.ps1' \"$W\\_runner\\run_codex_g1_flail_r6.ps1\"", "Copy-Stage 'run_codex_g1_flail_r7.ps1' \"$W\\_runner\\run_codex_g1_flail_r7.ps1\"")
st = st.replace("Copy-Stage 'prompt_G1_FLAIL_r6.txt' \"$W\\logs\\prompt_G1_FLAIL_r6.txt\"", "Copy-Stage 'prompt_G1_FLAIL_r7.txt' \"$W\\logs\\prompt_G1_FLAIL_r7.txt\"")
st = st.replace(
    "if ($scriptTxt -notmatch 'K2_006A01_greybox_g1_flail_r6') { Write-Output 'G5_SCRIPT_W_PATH_NOT_R6'; exit 2 }\n"
    "if ($scriptTxt -match 'K2_006A01_greybox_g1_flail_r5') { Write-Output 'G5_SCRIPT_W_PATH_STILL_R5'; exit 2 }\n",
    "if ($scriptTxt -notmatch 'K2_006A01_greybox_g1_flail_r7') { Write-Output 'G5_SCRIPT_W_PATH_NOT_R7'; exit 2 }\n"
    "if ($scriptTxt -match 'K2_006A01_greybox_g1_flail_r6') { Write-Output 'G5_SCRIPT_W_PATH_STILL_R6'; exit 2 }\n"
    "if ($scriptTxt -match 'K2_006A01_greybox_g1_flail_r5') { Write-Output 'G5_SCRIPT_W_PATH_STILL_R5'; exit 2 }\n",
)
st = st.replace(
    "Write-Output (\"PROMPT_SHA=\" + (Get-Sha256 \"$W\\logs\\prompt_G1_FLAIL_r6.txt\"))\n"
    "Write-Output (\"RUNNER_SHA=\" + (Get-Sha256 \"$W\\_runner\\run_codex_g1_flail_r6.ps1\"))",
    "Write-Output (\"PROMPT_SHA=\" + (Get-Sha256 \"$W\\logs\\prompt_G1_FLAIL_r7.txt\"))\n"
    "Write-Output (\"RUNNER_SHA=\" + (Get-Sha256 \"$W\\_runner\\run_codex_g1_flail_r7.ps1\"))",
)
if "R6_EXIT_MUTATED_DURING_SETUP" not in st:
    st = st.replace(
        "$r5bNow=Get-Sha256 \"$R5\\work\\K2_006A01_greybox_g1_flail.blend\"\n"
        "if ($r5bNow -ne $expR5blend) { Write-Output \"R5_BLEND_MUTATED_DURING_SETUP $r5bNow\"; exit 2 }\n",
        "$r5bNow=Get-Sha256 \"$R5\\work\\K2_006A01_greybox_g1_flail.blend\"\n"
        "if ($r5bNow -ne $expR5blend) { Write-Output \"R5_BLEND_MUTATED_DURING_SETUP $r5bNow\"; exit 2 }\n"
        "$r6eNow=Get-Sha256 \"$R6\\EXIT_G1_FLAIL_r6.json\"\n"
        "if ($r6eNow -ne $expR6exit) { Write-Output \"R6_EXIT_MUTATED_DURING_SETUP $r6eNow\"; exit 2 }\n"
        "$r6vNow=Get-Sha256 \"$R6\\EXIT_G1_FLAIL_r6.validation.json\"\n"
        "if ($r6vNow -ne $expR6val) { Write-Output \"R6_VAL_MUTATED_DURING_SETUP $r6vNow\"; exit 2 }\n"
        "$r6bNow=Get-Sha256 \"$R6\\work\\K2_006A01_greybox_g1_flail.blend\"\n"
        "if ($r6bNow -ne $expR6blend) { Write-Output \"R6_BLEND_MUTATED_DURING_SETUP $r6bNow\"; exit 2 }\n",
    )
if "prompt_G1_FLAIL_r6" in st or "run_codex_g1_flail_r6" in st or "_g1_flail_r6_stage" in st:
    raise SystemExit("setup still has r6 current-tree tokens")
if "$W='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r6'" in st:
    raise SystemExit("setup W still r6")
if EXP_R6_EXIT not in st or EXP_BRIEF not in st or EXP_G5 not in st:
    raise SystemExit("setup missing new SHAs")
write_bytes(DST / "setup_g1_flail_r7.ps1", st.encode("utf-8"))

# ---------- pre: copy FROM r6 saved work + C18 + blendcache, never write r6 ----------
pr = read_text(SRC / "pre.ps1")
pr = pr.replace(
    "Runner PreScript (G1_FLAIL_r6): copy accepted r2 work copy into NEW r6 dir (never write r5/r4/r3/r2/r1/G1/G1_PHYS/G2/G3 trees).",
    "Runner PreScript (G1_FLAIL_r7): copy accepted r6 saved work copy (plus C18 and blendcache) into NEW r7 dir (never write r6/r5/r4/r3/r2/r1/G1/G1_PHYS/G2/G3 trees).",
)
pr = pr.replace(
    "Do not resume r5/r4/r3/r2 session or copy from r5 / r4 / r3 / G1_PHYS / r1. Do not use r3 work copy c92de9ee… or r4/r5 tree.",
    "Do not resume r6/r5/r4/r3/r2 session or write r6 / r5 / r4 / r3 / r2 / r1 / G1_PHYS. Start only from r6 saved work c9e24c71…; do not rebind from r2/r1–r5 / G1_PHYS.",
)
pr = pr.replace("$W='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r6'",
                "$W='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r7'")
if "$R6=" not in pr:
    pr = pr.replace(
        "$R5='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r5'\n",
        "$R6='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r6'\n$R5='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r5'\n",
    )
# start SHA is now r6 saved work
pr = pr.replace(f"$expSrc='{EXP_R2_BLEND}'", f"$expSrc='{EXP_R6_BLEND}'\n$expR2blend='{EXP_R2_BLEND}'")
if "$expR6exit=" not in pr:
    pr = pr.replace(
        f"$expR5blend='{EXP_R2_BLEND}'\n",
        f"$expR5blend='{EXP_R2_BLEND}'\n"
        f"$expR6exit='{EXP_R6_EXIT}'\n"
        f"$expR6val='{EXP_R6_VAL}'\n"
        f"$expR6blend='{EXP_R6_BLEND}'\n",
    )
pr = pr.replace(
    "if ($W -eq $R1 -or $W -eq $R2 -or $W -eq $R3 -or $W -eq $R4 -or $W -eq $R5 -or $W -eq $G1P)",
    "if ($W -eq $R1 -or $W -eq $R2 -or $W -eq $R3 -or $W -eq $R4 -or $W -eq $R5 -or $W -eq $R6 -or $W -eq $G1P)",
)
if "if (Test-Path \"$R6\\RUNNING.lock\")" not in pr:
    pr = pr.replace(
        "if (Test-Path \"$R5\\RUNNING.lock\") { Write-Output 'R5_LOCK_EXISTS_NOT_TOUCHING'; exit 2 }\n",
        "if (Test-Path \"$R6\\RUNNING.lock\") { Write-Output 'R6_LOCK_EXISTS_NOT_TOUCHING'; exit 2 }\n"
        "if (Test-Path \"$R5\\RUNNING.lock\") { Write-Output 'R5_LOCK_EXISTS_NOT_TOUCHING'; exit 2 }\n",
    )
r6_pre_checks = '''if (Test-Path "$R6\\EXIT_G1_FLAIL_r6.json") {
  $r6e=Get-Sha256 "$R6\\EXIT_G1_FLAIL_r6.json"
  if ($r6e -ne $expR6exit) { Write-Output "R6_EXIT_MUTATED_BEFORE_PRE $r6e"; exit 2 }
  Write-Output "R6_EXIT_FROZEN_OK $r6e"
} else { Write-Output 'R6_EXIT_MISSING'; exit 2 }
if (Test-Path "$R6\\EXIT_G1_FLAIL_r6.validation.json") {
  $r6v=Get-Sha256 "$R6\\EXIT_G1_FLAIL_r6.validation.json"
  if ($r6v -ne $expR6val) { Write-Output "R6_VAL_MUTATED_BEFORE_PRE $r6v"; exit 2 }
  Write-Output "R6_VAL_FROZEN_OK $r6v"
} else { Write-Output 'R6_VAL_MISSING'; exit 2 }
if (Test-Path "$R6\\work\\K2_006A01_greybox_g1_flail.blend") {
  $r6b=Get-Sha256 "$R6\\work\\K2_006A01_greybox_g1_flail.blend"
  if ($r6b -ne $expR6blend) { Write-Output "R6_BLEND_MUTATED_BEFORE_PRE $r6b"; exit 2 }
  Write-Output "R6_BLEND_FROZEN_UNTOUCHED $r6b"
} else { Write-Output 'R6_BLEND_MISSING'; exit 2 }
'''
if "R6_EXIT_MUTATED_BEFORE_PRE" not in pr:
    pr = pr.replace(
        "$src=\"$R2\\work\\K2_006A01_greybox_g1_flail.blend\"\n",
        r6_pre_checks + "$src=\"$R6\\work\\K2_006A01_greybox_g1_flail.blend\"\n",
    )
# r2 source checks that used $src/$expSrc for r2 must now use explicit r2 path
# After we changed $src to r6, the existing "R2_COPY_*" messages need renaming, and r2 blend should still be frozen separately.
pr = pr.replace("R2_COPY_MISSING", "R6_SRC_MISSING")
pr = pr.replace("R2_COPY_SHA_MISMATCH", "R6_SRC_SHA_MISMATCH")
pr = pr.replace("G1_FLAIL_R6_COPY_SHA_MISMATCH", "G1_FLAIL_R7_COPY_SHA_MISMATCH")
pr = pr.replace("R2_SRC_MUTATED_DURING_COPY", "R6_SRC_MUTATED_DURING_COPY")
pr = pr.replace("R2_SRC_MUTATED_AFTER_C18", "R6_SRC_MUTATED_AFTER_C18")
pr = pr.replace("R2_SRC_MUTATED_END_PRE", "R6_SRC_MUTATED_END_PRE")
pr = pr.replace("# Never write under r5 / r4 / r3 / r2 / r1 / old G1 / G1_PHYS / G2 / G3 trees. Never copy from r5 / r4 / r3 work blend.",
                "# Never write under r6 / r5 / r4 / r3 / r2 / r1 / old G1 / G1_PHYS / G2 / G3 trees. Copy from r6 saved work only; never write back.")
# C18 from r6
pr = pr.replace(
    "$c18Cands=@(\"$R2\\work\\assets\\C18\",\"$R2\\work\\assets\\assets\\C18\")",
    "$c18Cands=@(\"$R6\\work\\assets\\C18\",\"$R6\\work\\assets\\assets\\C18\")",
)
pr = pr.replace("C18_MISSING_FROM_R2", "C18_MISSING_FROM_R6")
# modules from r6 first
pr = pr.replace(
    "$r2mod=\"$R2\\work\\K2_SCN01_modules_v3e_r9.blend\"\n"
    "if (Test-Path $r2mod) { Copy-Item -LiteralPath $r2mod -Destination $cm -Force }",
    "$r6mod=\"$R6\\work\\K2_SCN01_modules_v3e_r9.blend\"\n"
    "if (Test-Path $r6mod) { Copy-Item -LiteralPath $r6mod -Destination $cm -Force }\n"
    "elseif (Test-Path \"$R2\\work\\K2_SCN01_modules_v3e_r9.blend\") { Copy-Item -LiteralPath \"$R2\\work\\K2_SCN01_modules_v3e_r9.blend\" -Destination $cm -Force }",
)
# after C18, copy blendcache and re-hash r6 source
cache_block = '''$cacheSrc="$R6\\work\\blendcache_K2_006A01_greybox_g1_flail"
$cacheDest="$W\\work\\blendcache_K2_006A01_greybox_g1_flail"
if (-not (Test-Path -LiteralPath $cacheSrc)) { Write-Output "R6_BLENDCACHE_MISSING $cacheSrc"; exit 2 }
if (Test-Path -LiteralPath $cacheDest) { Remove-Item -LiteralPath $cacheDest -Recurse -Force }
Copy-Item -LiteralPath $cacheSrc -Destination $cacheDest -Recurse -Force
if (-not (Test-Path -LiteralPath $cacheDest)) { Write-Output "BLENDCACHE_DEST_MISSING"; exit 2 }
Write-Output ("BLENDCACHE_COPIED from=" + $cacheSrc)
$srcAfterCache=Get-Sha256 $src
if ($srcAfterCache -ne $expSrc) { Write-Output "R6_SRC_MUTATED_AFTER_BLENDCACHE $srcAfterCache"; exit 2 }
$got3=Get-Sha256 $ca
if ($got3 -ne $expSrc) { Write-Output "BLEND_SHA_CHANGED_AFTER_BLENDCACHE $got3"; exit 2 }
'''
if "BLENDCACHE_COPIED" not in pr:
    pr = pr.replace(
        "if ($srcAfter2 -ne $expSrc) { Write-Output \"R6_SRC_MUTATED_AFTER_C18 $srcAfter2\"; exit 2 }\n",
        "if ($srcAfter2 -ne $expSrc) { Write-Output \"R6_SRC_MUTATED_AFTER_C18 $srcAfter2\"; exit 2 }\n" + cache_block,
    )
# r2 film still frozen; also freeze r2 blend explicitly if we still hash r2 film
# add r2 blend freeze using expR2blend if not already
if "R2_BLEND_FROZEN" not in pr and "$expR2blend=" in pr:
    pr = pr.replace(
        "$r2film=\"$R2\\out\\K2_006A01_g1_flail_L7.mp4\"\n",
        "if (Test-Path \"$R2\\work\\K2_006A01_greybox_g1_flail.blend\") {\n"
        "  $r2b=Get-Sha256 \"$R2\\work\\K2_006A01_greybox_g1_flail.blend\"\n"
        "  if ($r2b -ne $expR2blend) { Write-Output \"R2_BLEND_MUTATED_BEFORE_PRE $r2b\"; exit 2 }\n"
        "  Write-Output \"R2_BLEND_FROZEN_OK $r2b\"\n"
        "} else { Write-Output 'R2_BLEND_MISSING'; exit 2 }\n"
        "$r2film=\"$R2\\out\\K2_006A01_g1_flail_L7.mp4\"\n",
    )
# end-of-pre reconfirm r6
if "R6_EXIT_MUTATED_DURING_PRE" not in pr:
    pr = pr.replace(
        "$r5b2=Get-Sha256 \"$R5\\work\\K2_006A01_greybox_g1_flail.blend\"\n"
        "if ($r5b2 -ne $expR5blend) { Write-Output \"R5_BLEND_MUTATED_DURING_PRE $r5b2\"; exit 2 }\n",
        "$r5b2=Get-Sha256 \"$R5\\work\\K2_006A01_greybox_g1_flail.blend\"\n"
        "if ($r5b2 -ne $expR5blend) { Write-Output \"R5_BLEND_MUTATED_DURING_PRE $r5b2\"; exit 2 }\n"
        "$r6e2=Get-Sha256 \"$R6\\EXIT_G1_FLAIL_r6.json\"\n"
        "if ($r6e2 -ne $expR6exit) { Write-Output \"R6_EXIT_MUTATED_DURING_PRE $r6e2\"; exit 2 }\n"
        "$r6v2=Get-Sha256 \"$R6\\EXIT_G1_FLAIL_r6.validation.json\"\n"
        "if ($r6v2 -ne $expR6val) { Write-Output \"R6_VAL_MUTATED_DURING_PRE $r6v2\"; exit 2 }\n"
        "$r6b2=Get-Sha256 \"$R6\\work\\K2_006A01_greybox_g1_flail.blend\"\n"
        "if ($r6b2 -ne $expR6blend) { Write-Output \"R6_BLEND_MUTATED_DURING_PRE $r6b2\"; exit 2 }\n",
    )
# json field r2_src may remain; add r6_src note by leaving structure, but path now r6 via $src
pr = pr.replace("r2_src=$src; r2_src_sha=$srcSha; copy_assembled_path=$ca; copy_assembled_sha_at_start=$got2",
                "r6_src=$src; r6_src_sha=$srcSha; r2_untouched=$true; copy_assembled_path=$ca; copy_assembled_sha_at_start=$got3")
# $got3 only exists if cache block ran; if cache block failed to insert, this would break.
# Use a safer field: copy_assembled_sha_at_start=$(Get-Sha256 $ca)
pr = pr.replace("copy_assembled_sha_at_start=$got3", "copy_assembled_sha_at_start=$(Get-Sha256 $ca)")
pr = pr.replace("MOTHER_OK R2_COPY_OK copy=$got2", "MOTHER_OK R6_COPY_OK copy=$(Get-Sha256 $ca)")
if "$W='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r6'" in pr:
    raise SystemExit("pre W still r6")
if "$src=\"$R6\\work\\K2_006A01_greybox_g1_flail.blend\"" not in pr and '$src="$R6\\work\\K2_006A01_greybox_g1_flail.blend"' not in pr:
    # check actual
    if '$src="$R6\\work\\K2_006A01_greybox_g1_flail.blend"' not in pr and "$src=\"$R6\\work\\K2_006A01_greybox_g1_flail.blend\"" not in pr:
        if 'K2_006A01_greybox_g1_flail.blend"' not in pr.split('$src=')[1][:120] if '$src=' in pr else True:
            pass
if "$src=\"$R2\\work\\K2_006A01_greybox_g1_flail.blend\"" in pr:
    raise SystemExit("pre still copies from r2 as start")
if EXP_R6_BLEND not in pr or EXP_R6_EXIT not in pr:
    raise SystemExit("pre missing r6 freeze/start SHA")
if "BLENDCACHE_COPIED" not in pr:
    raise SystemExit("pre missing blendcache copy")
write_bytes(DST / "pre.ps1", pr.encode("utf-8"))

# ---------- validate ----------
va = read_text(SRC / "validate_exit.ps1")
va = va.replace("# K2_006A01 G1_FLAIL_r6 EXIT machine gate.", "# K2_006A01 G1_FLAIL_r7 EXIT machine gate.")
va = va.replace(
    "# Rewrites EXIT_G1_FLAIL_r6.json to FAIL if any check fails. Never overwrite r5 EXIT_G1_FLAIL_r5.json, r4 EXIT_G1_FLAIL_r4.json, r3 EXIT_G1_FLAIL_r3.json, r2 EXIT_G1_FLAIL_r2.json or r1 EXIT_G1_FLAIL.json.",
    "# Rewrites EXIT_G1_FLAIL_r7.json to FAIL if any check fails. Never overwrite r6 EXIT_G1_FLAIL_r6.json, r5 EXIT_G1_FLAIL_r5.json, r4 EXIT_G1_FLAIL_r4.json, r3 EXIT_G1_FLAIL_r3.json, r2 EXIT_G1_FLAIL_r2.json or r1 EXIT_G1_FLAIL.json.",
)
va = va.replace(
    "# Never writes into greybox_g1 / greybox_g1_phys / r1 greybox_g1_flail / r2 greybox_g1_flail_r2 / r3 greybox_g1_flail_r3 / r4 greybox_g1_flail_r4 / r5 greybox_g1_flail_r5 or other old trees.",
    "# Never writes into greybox_g1 / greybox_g1_phys / r1 greybox_g1_flail / r2 greybox_g1_flail_r2 / r3 greybox_g1_flail_r3 / r4 greybox_g1_flail_r4 / r5 greybox_g1_flail_r5 / r6 greybox_g1_flail_r6 or other old trees.",
)
va = va.replace(
    f"# script_sha256_before/after = {OLD_G5} (r6 W path only vs r5 8132bc64c30e6684f1d965edc301a7f9efe76d4b7398b03ce0ff8680c51c2ee3; no -autoexit; timing unchanged). Rules AGENTS={EXP_AGENTS}; K2={EXP_K2}.",
    f"# script_sha256_before/after = {EXP_G5} (r7 W path only vs r6 {OLD_G5}; no -autoexit; timing unchanged). Rules AGENTS={EXP_AGENTS}; K2={EXP_K2}.",
)
va = va.replace(
    "if (-not $Root) { $Root = 'C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r6' }\n"
    "if (-not $Phase) { $Phase = 'G1_FLAIL_r6' }",
    "if (-not $Root) { $Root = 'C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r7' }\n"
    "if (-not $Phase) { $Phase = 'G1_FLAIL_r7' }",
)
va = va.replace(f"$expScript='{OLD_G5}'", f"$expScript='{EXP_G5}'")
if "$expR6exit=" not in va:
    va = va.replace(
        f"$expR5blend='{EXP_R2_BLEND}'\n",
        f"$expR5blend='{EXP_R2_BLEND}'\n"
        f"$expR6exit='{EXP_R6_EXIT}'\n"
        f"$expR6val='{EXP_R6_VAL}'\n"
        f"$expR6blend='{EXP_R6_BLEND}'\n",
    )
if "$r6root=" not in va:
    va = va.replace(
        "$r5root='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r5'\n",
        "$r5root='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r5'\n"
        "$r6root='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r6'\n",
    )
if R6_SESS not in va:
    va = va.replace(
        "  '01a1ddee-e34e-7273-bcce-13f4c35cb4dc'\n)",
        "  '01a1ddee-e34e-7273-bcce-13f4c35cb4dc',\n"
        f"  '{R6_SESS}'\n)",
    )
va = va.replace(
    "    'C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r5\\',\n"
    "    'C:\\Users\\Administrator\\k2_scn01\\v3e_r9_build\\'\n",
    "    'C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r5\\',\n"
    "    'C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r6\\',\n"
    "    'C:\\Users\\Administrator\\k2_scn01\\v3e_r9_build\\'\n",
)
# required evidence: wall_impact instead of cache_probe
va = va.replace(
    "  @{check='cache_probe'; path='qa\\cache_probe.json'},\n",
    "  @{check='wall_impact'; path='qa\\wall_impact.json'},\n",
)
va = va.replace(
    "if (-not $j.stage -or ([string]$j.stage -ne 'G1_FLAIL_r6')) { [void]$fails.Add(\"EXIT stage=$($j.stage) != G1_FLAIL_r6\") }",
    "if (-not $j.stage -or ([string]$j.stage -ne 'G1_FLAIL_r7')) { [void]$fails.Add(\"EXIT stage=$($j.stage) != G1_FLAIL_r7\") }",
)
if "r6 FAIL EXIT" not in va:
    va = va.replace(
        "Check-Frozen (Join-Path $r5root 'work\\K2_006A01_greybox_g1_flail.blend') $expR5blend 'r5 work blend'\n",
        "Check-Frozen (Join-Path $r5root 'work\\K2_006A01_greybox_g1_flail.blend') $expR5blend 'r5 work blend'\n"
        "Check-Frozen (Join-Path $r6root 'EXIT_G1_FLAIL_r6.json') $expR6exit 'r6 FAIL EXIT'\n"
        "Check-Frozen (Join-Path $r6root 'EXIT_G1_FLAIL_r6.validation.json') $expR6val 'r6 validation'\n"
        "Check-Frozen (Join-Path $r6root 'work\\K2_006A01_greybox_g1_flail.blend') $expR6blend 'r6 work blend'\n",
    )
# furniture visual flags
visual = '''
    $vvis = $fj.visual_verification_completed
    $vland = $fj.all_fragments_landed_verified
    if ($null -eq $vvis) { [void]$fails.Add('furniture_break missing visual_verification_completed') }
    elseif (-not ([bool]$vvis -or [string]$vvis -eq 'true')) { [void]$fails.Add("visual_verification_completed=$vvis (must be true)") }
    if ($null -eq $vland) { [void]$fails.Add('furniture_break missing all_fragments_landed_verified') }
    elseif (-not ([bool]$vland -or [string]$vland -eq 'true')) { [void]$fails.Add("all_fragments_landed_verified=$vland (must be true)") }
    [void]$checked.Add("furniture_break visual_verification_completed=$vvis all_fragments_landed_verified=$vland")
'''
if "visual_verification_completed" not in va:
    va = va.replace(
        "    [void]$checked.Add(\"furniture_break hits=$fhits\")\n",
        "    [void]$checked.Add(\"furniture_break hits=$fhits\")\n" + visual,
    )

if "if (-not $Root) { $Root = 'C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r7' }" not in va:
    raise SystemExit("validate Root not r7")
if "if (-not $Phase) { $Phase = 'G1_FLAIL_r7' }" not in va:
    raise SystemExit("validate Phase not r7")
if EXP_G5 not in va:
    raise SystemExit("validate missing new script SHA")
if f"$expScript='{OLD_G5}'" in va:
    raise SystemExit("validate expScript still old")
if EXP_R6_EXIT not in va or R6_SESS not in va:
    raise SystemExit("validate missing r6 freeze/session")
if "persistent_disk_cache_verification_completed" not in va or "saved_work_reopen_verified" not in va:
    raise SystemExit("validate dropped persistence gates")
if "qa\\wall_impact.json" not in va:
    raise SystemExit("validate missing wall_impact")
if "visual_verification_completed" not in va:
    raise SystemExit("validate missing furniture visual flags")
if "!= G1_FLAIL_r6" in va or "$Phase = 'G1_FLAIL_r6'" in va:
    raise SystemExit("validate still current-phase r6")
write_bytes(DST / "validate_exit.ps1", b"\xef\xbb\xbf" + va.encode("utf-8"))
vb = (DST / "validate_exit.ps1").read_bytes()
if not vb.startswith(b"\xef\xbb\xbf"):
    raise SystemExit("validate missing BOM after write")
print("PACK_CORE_OK")
