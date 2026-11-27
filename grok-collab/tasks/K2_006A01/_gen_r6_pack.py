#!/usr/bin/env python3
# Generate remaining _pc_stage_g1_flail_r6 files from r5 pack + new BRIEF/TASK/AGENTS
# and the official r6 playback script already frozen by Jarvis.
# Never writes into _pc_stage_g1_flail_r5 or r1-r5 trees.
from __future__ import annotations
import hashlib, pathlib, shutil

SRC = pathlib.Path("/workspace/tasks/K2_006A01/_pc_stage_g1_flail_r5")
DST = pathlib.Path("/workspace/tasks/K2_006A01/_pc_stage_g1_flail_r6")
BRIEF_SRC = pathlib.Path("/workspace/tasks/K2_006A01/BRIEF_G1_FLAIL_r6.md")
TASK_SRC = pathlib.Path("/workspace/tasks/K2_006A01/TASK.md")
AGENTS_SRC = pathlib.Path("/workspace/tasks/_rules/AGENTS.md")
K2_SRC = pathlib.Path("/workspace/tasks/_rules/K2.md")
PB_SRC = DST / "run_live_playback.py"
DIFF_SRC = DST / "playback_path_diff.json"

EXP_BRIEF = "3996816ee6368b70cc36a03c472c886a1af4a076a1c808fca113442338ce5602"
EXP_TASK = "86d328291aeff4ce00505c27be13f6612fba023b1897391fa15ce812f0e7bb29"
EXP_AGENTS = "d2b1993858b8baf4b8aa4027d0868ae471ca7c3ef298b973931657bbc3aeca96"
EXP_K2 = "6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505"
EXP_MCP_PY = "ddc0db416929faed6567b90f2b50a0dc07b7e6fb6cc7cc1951fcfb90e4c5482e"
EXP_MCP_CMD = "b0bd0554762aafc616b714048e4d7acdb2c9cc1145bac6b61bf403993b9fe0bf"
EXP_G5 = "a4e8169d0bf89d9f1c459af693d6fb0ece24d4bc067b1cad43d226115fb63d63"
OLD_G5 = "8132bc64c30e6684f1d965edc301a7f9efe76d4b7398b03ce0ff8680c51c2ee3"
EXP_R5_EXIT = "fe624357adc61e5ef32c97c3d711c69f4786ba508a98ac5ae2178f33e38f7aec"
EXP_R5_VAL = "611ebb29c3ebde246dedceb4cf71007c59d6c8e156352577506822899ad79e02"
EXP_R5_CRASH = "5b8685f0adc904396e29986ff0c9cd5e63c605d38296aa260267b2785d538ca9"
EXP_R5_BLEND = "d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2"
R5_SESS = "01a1ddee-e34e-7273-bcce-13f4c35cb4dc"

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

def simple_current_r5_to_r6(text: str) -> str:
    text = text.replace("K2_006A01_greybox_g1_flail_r5", "K2_006A01_greybox_g1_flail_r6")
    text = text.replace("run_codex_g1_flail_r5", "run_codex_g1_flail_r6")
    text = text.replace("prompt_G1_FLAIL_r5", "prompt_G1_FLAIL_r6")
    text = text.replace("HEADER_G1_FLAIL_r5", "HEADER_G1_FLAIL_r6")
    text = text.replace("setup_g1_flail_r5", "setup_g1_flail_r6")
    text = text.replace("_g1_flail_r5_stage", "_g1_flail_r6_stage")
    text = text.replace("G1_FLAIL_r5", "G1_FLAIL_r6")
    return text

# --- preserve official playback + diff ---
DST.mkdir(parents=True, exist_ok=True)
if not PB_SRC.exists():
    raise SystemExit("OFFICIAL_PLAYBACK_MISSING")
if sha256(PB_SRC) != EXP_G5:
    raise SystemExit(f"OFFICIAL_PLAYBACK_SHA {sha256(PB_SRC)} != {EXP_G5}")
# reverse check vs r5 official
old_pb = (SRC / "run_live_playback.py").read_bytes()
if hashlib.sha256(old_pb).hexdigest() != OLD_G5:
    raise SystemExit("R5_PLAYBACK_SOURCE_CHANGED do not proceed")
rev = PB_SRC.read_bytes().replace(
    b"K2_006A01_greybox_g1_flail_r6",
    b"K2_006A01_greybox_g1_flail_r5",
)
if rev != old_pb:
    raise SystemExit("REVERSE_REPLACE_NOT_EQUAL_TO_R5_SCRIPT")
if not DIFF_SRC.exists():
    raise SystemExit("DIFF_JSON_MISSING")

# Exact copies of rules / brief / task / mcp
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

# Do not rewrite official playback
if sha256(DST / "run_live_playback.py") != EXP_G5:
    raise SystemExit("PLAYBACK_MUTATED")

# simple helper scripts (only current W / phase names)
for name in [
    "launch.ps1",
    "launch_if_free.ps1",
    "wait_header.ps1",
    "check_header.ps1",
    "post.ps1",
    "stop_host.ps1",
    "start_host.ps1",
]:
    t = simple_current_r5_to_r6(read_text(SRC / name))
    if "K2_006A01_greybox_g1_flail_r5" in t:
        raise SystemExit(f"{name} still has r5 W path")
    if "K2_006A01_greybox_g1_flail_r6" not in t and name not in ("post.ps1",):
        # post only has path in stop_host invocation
        pass
    if name == "start_host.ps1":
        if "do not reuse r4/r3/r2" in t:
            t = t.replace("do not reuse r4/r3/r2 session/host or r1", "do not reuse r5/r4/r3/r2 session/host or r1")
        if "G1_FLAIL_r6 work copy" not in t and "G1_FLAIL_r5 work copy" in t:
            t = t.replace("G1_FLAIL_r5 work copy", "G1_FLAIL_r6 work copy")
        if "blender-5.2.4-windows-x64\\blender.exe" not in t:
            raise SystemExit("start_host missing 5.2.4 path")
    write_bytes(DST / name, t.encode("utf-8"))

# runner
rt = read_text(SRC / "run_codex_g1_flail_r5.ps1")
rt = simple_current_r5_to_r6(rt)
# after simple replace, comments may have lost r5 session; add ban of r5 session
old_ban = "do not resume r4 01a1dd77-909c-7e80-86d5-d4fd4776feae"
new_ban = "do not resume r5 01a1ddee-e34e-7273-bcce-13f4c35cb4dc, r4 01a1dd77-909c-7e80-86d5-d4fd4776feae"
if old_ban in rt:
    rt = rt.replace(old_ban, new_ban)
# if simple_replace already changed 'G1_FLAIL r5 runner' etc that's fine
if "01a1ddee-e34e-7273-bcce-13f4c35cb4dc" not in rt:
    # insert into comment line 2-ish
    needle = "New session only, hop=1, "
    if needle not in rt:
        raise SystemExit("runner ban needle missing")
    rt = rt.replace(needle, "New session only, hop=1, do not resume r5 01a1ddee-e34e-7273-bcce-13f4c35cb4dc, ")
if "priority is not allowed" not in rt:
    raise SystemExit("runner missing priority ban")
if "K2_006A01_greybox_g1_flail_r5" in rt:
    raise SystemExit("runner still has r5 as Root")
if "G1_FLAIL_r6" not in rt and "greybox G1_FLAIL_r6" not in rt:
    # lock task name should be r6
    raise SystemExit("runner missing r6 task name")
write_bytes(DST / "run_codex_g1_flail_r6.ps1", rt.encode("utf-8"))

# ---------- setup ----------
st = read_text(SRC / "setup_g1_flail_r5.ps1")
# comments: keep r5 as a frozen tree, change current W
st = st.replace(
    "# Install G1_FLAIL_r5 tree from _g1_flail_r5_stage",
    "# Install G1_FLAIL_r6 tree from _g1_flail_r6_stage",
)
st = st.replace(
    "Never writes r4 K2_006A01_greybox_g1_flail_r4, r3 K2_006A01_greybox_g1_flail_r3, r2 K2_006A01_greybox_g1_flail_r2, r1 K2_006A01_greybox_g1_flail, or greybox_g1_phys.",
    "Never writes r5 K2_006A01_greybox_g1_flail_r5, r4 K2_006A01_greybox_g1_flail_r4, r3 K2_006A01_greybox_g1_flail_r3, r2 K2_006A01_greybox_g1_flail_r2, r1 K2_006A01_greybox_g1_flail, or greybox_g1_phys.",
)
st = st.replace(
    "/ r4 greybox_g1_flail_r4 / stitch trees.",
    "/ r4 greybox_g1_flail_r4 / r5 greybox_g1_flail_r5 / stitch trees.",
)
st = st.replace("$Stage='C:\\Users\\Administrator\\k2_replica\\_g1_flail_r5_stage'", "$Stage='C:\\Users\\Administrator\\k2_replica\\_g1_flail_r6_stage'")
st = st.replace("$W='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r5'", "$W='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r6'")
if "$R5=" not in st:
    st = st.replace(
        "$R4='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r4'\n",
        "$R5='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r5'\n$R4='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r4'\n",
    )
st = st.replace("$expBrief='df70d2dbb48d3dc7d399f13d6ee7974915e58b317341064e8c1b2229c9d0ed0d'", f"$expBrief='{EXP_BRIEF}'")
st = st.replace("$expAgents='0b557dc3de500a39318b863997141d89a509b2423734806f58363bfa5723acfc'", f"$expAgents='{EXP_AGENTS}'")
st = st.replace("$expTask='86cd1dced4f2ed49f2e2892ae450e8ea2527d06a09879ea1fc338657dc603574'", f"$expTask='{EXP_TASK}'")
st = st.replace("$expScript='8132bc64c30e6684f1d965edc301a7f9efe76d4b7398b03ce0ff8680c51c2ee3'", f"$expScript='{EXP_G5}'")
if "$expR5exit=" not in st:
    st = st.replace(
        "$expR4blend='d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2'\n",
        "$expR4blend='d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2'\n"
        f"$expR5exit='{EXP_R5_EXIT}'\n"
        f"$expR5val='{EXP_R5_VAL}'\n"
        f"$expR5crash='{EXP_R5_CRASH}'\n"
        f"$expR5blend='{EXP_R5_BLEND}'\n",
    )
st = st.replace(
    "if ($W -eq $R1 -or $W -eq $R2 -or $W -eq $R3 -or $W -eq $R4 -or $W -eq $G1P)",
    "if ($W -eq $R1 -or $W -eq $R2 -or $W -eq $R3 -or $W -eq $R4 -or $W -eq $R5 -or $W -eq $G1P)",
)
if "if (Test-Path \"$R5\\RUNNING.lock\")" not in st:
    st = st.replace(
        "if (Test-Path \"$R4\\RUNNING.lock\") { Write-Output 'R4_LOCK_EXISTS'; exit 2 }\n",
        "if (Test-Path \"$R5\\RUNNING.lock\") { Write-Output 'R5_LOCK_EXISTS'; exit 2 }\n"
        "if (Test-Path \"$R4\\RUNNING.lock\") { Write-Output 'R4_LOCK_EXISTS'; exit 2 }\n",
    )
st = st.replace(
    "if ((Test-Path \"$W\\work\\K2_006A01_greybox_g1_flail.blend\") -or (Test-Path \"$W\\EXIT_G1_FLAIL_r5.json\") -or (Test-Path \"$W\\EXIT_G1_FLAIL_r4.json\")",
    "if ((Test-Path \"$W\\work\\K2_006A01_greybox_g1_flail.blend\") -or (Test-Path \"$W\\EXIT_G1_FLAIL_r6.json\") -or (Test-Path \"$W\\EXIT_G1_FLAIL_r5.json\") -or (Test-Path \"$W\\EXIT_G1_FLAIL_r4.json\")",
)
# frozen rows: add r5 after r4 blend row
r5_rows = (
    "  @(\"$R4\\work\\K2_006A01_greybox_g1_flail.blend\",$expR4blend,'R4_BLEND'),\n"
    "  @(\"$R5\\EXIT_G1_FLAIL_r5.json\",$expR5exit,'R5_EXIT'),\n"
    "  @(\"$R5\\EXIT_G1_FLAIL_r5.validation.json\",$expR5val,'R5_VAL'),\n"
    "  @(\"$R5\\logs\\blender_5.2.4_r5_access_violation.crash.txt\",$expR5crash,'R5_CRASH'),\n"
    "  @(\"$R5\\work\\K2_006A01_greybox_g1_flail.blend\",$expR5blend,'R5_BLEND'),\n"
)
if "@(\"$R5\\EXIT_G1_FLAIL_r5.json\"" not in st:
    st = st.replace(
        "  @(\"$R4\\work\\K2_006A01_greybox_g1_flail.blend\",$expR4blend,'R4_BLEND'),\n",
        r5_rows,
    )
st = st.replace("Copy-Stage 'run_codex_g1_flail_r5.ps1' \"$W\\_runner\\run_codex_g1_flail_r5.ps1\"", "Copy-Stage 'run_codex_g1_flail_r6.ps1' \"$W\\_runner\\run_codex_g1_flail_r6.ps1\"")
st = st.replace("Copy-Stage 'prompt_G1_FLAIL_r5.txt' \"$W\\logs\\prompt_G1_FLAIL_r5.txt\"", "Copy-Stage 'prompt_G1_FLAIL_r6.txt' \"$W\\logs\\prompt_G1_FLAIL_r6.txt\"")
# optional diff json
if "playback_path_diff.json" not in st:
    st = st.replace(
        "Copy-Stage 'run_live_playback.py' \"$W\\ref\\run_live_playback.py\" $expScript\n",
        "Copy-Stage 'run_live_playback.py' \"$W\\ref\\run_live_playback.py\" $expScript\n"
        "Copy-Stage 'playback_path_diff.json' \"$W\\ref\\playback_path_diff.json\"\n",
    )
st = st.replace(
    "if ($scriptTxt -notmatch 'K2_006A01_greybox_g1_flail_r5') { Write-Output 'G5_SCRIPT_W_PATH_NOT_R5'; exit 2 }\n"
    "if ($scriptTxt -match 'K2_006A01_greybox_g1_flail_r4') { Write-Output 'G5_SCRIPT_W_PATH_STILL_R4'; exit 2 }\n"
    "if ($scriptTxt -match 'K2_006A01_greybox_g1_flail_r3') { Write-Output 'G5_SCRIPT_W_PATH_STILL_R3'; exit 2 }",
    "if ($scriptTxt -notmatch 'K2_006A01_greybox_g1_flail_r6') { Write-Output 'G5_SCRIPT_W_PATH_NOT_R6'; exit 2 }\n"
    "if ($scriptTxt -match 'K2_006A01_greybox_g1_flail_r5') { Write-Output 'G5_SCRIPT_W_PATH_STILL_R5'; exit 2 }\n"
    "if ($scriptTxt -match 'K2_006A01_greybox_g1_flail_r4') { Write-Output 'G5_SCRIPT_W_PATH_STILL_R4'; exit 2 }\n"
    "if ($scriptTxt -match 'K2_006A01_greybox_g1_flail_r3') { Write-Output 'G5_SCRIPT_W_PATH_STILL_R3'; exit 2 }",
)
st = st.replace(
    "Write-Output (\"PROMPT_SHA=\" + (Get-Sha256 \"$W\\logs\\prompt_G1_FLAIL_r5.txt\"))\n"
    "Write-Output (\"RUNNER_SHA=\" + (Get-Sha256 \"$W\\_runner\\run_codex_g1_flail_r5.ps1\"))",
    "Write-Output (\"PROMPT_SHA=\" + (Get-Sha256 \"$W\\logs\\prompt_G1_FLAIL_r6.txt\"))\n"
    "Write-Output (\"RUNNER_SHA=\" + (Get-Sha256 \"$W\\_runner\\run_codex_g1_flail_r6.ps1\"))",
)
# reconfirm r5 after copies
if "R5_EXIT_MUTATED_DURING_SETUP" not in st:
    st = st.replace(
        "$r4bNow=Get-Sha256 \"$R4\\work\\K2_006A01_greybox_g1_flail.blend\"\n"
        "if ($r4bNow -ne $expR4blend) { Write-Output \"R4_BLEND_MUTATED_DURING_SETUP $r4bNow\"; exit 2 }\n",
        "$r4bNow=Get-Sha256 \"$R4\\work\\K2_006A01_greybox_g1_flail.blend\"\n"
        "if ($r4bNow -ne $expR4blend) { Write-Output \"R4_BLEND_MUTATED_DURING_SETUP $r4bNow\"; exit 2 }\n"
        "$r5eNow=Get-Sha256 \"$R5\\EXIT_G1_FLAIL_r5.json\"\n"
        "if ($r5eNow -ne $expR5exit) { Write-Output \"R5_EXIT_MUTATED_DURING_SETUP $r5eNow\"; exit 2 }\n"
        "$r5vNow=Get-Sha256 \"$R5\\EXIT_G1_FLAIL_r5.validation.json\"\n"
        "if ($r5vNow -ne $expR5val) { Write-Output \"R5_VAL_MUTATED_DURING_SETUP $r5vNow\"; exit 2 }\n"
        "$r5cNow=Get-Sha256 \"$R5\\logs\\blender_5.2.4_r5_access_violation.crash.txt\"\n"
        "if ($r5cNow -ne $expR5crash) { Write-Output \"R5_CRASH_MUTATED_DURING_SETUP $r5cNow\"; exit 2 }\n"
        "$r5bNow=Get-Sha256 \"$R5\\work\\K2_006A01_greybox_g1_flail.blend\"\n"
        "if ($r5bNow -ne $expR5blend) { Write-Output \"R5_BLEND_MUTATED_DURING_SETUP $r5bNow\"; exit 2 }\n",
    )
# leftover current-tree tokens
if "prompt_G1_FLAIL_r5" in st or "run_codex_g1_flail_r5" in st or "_g1_flail_r5_stage" in st:
    raise SystemExit("setup still has r5 current-tree tokens")
if "$W='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r5'" in st:
    raise SystemExit("setup W still r5")
if EXP_R5_EXIT not in st or "blender-5.2.4-windows-x64\\blender.exe" not in st:
    raise SystemExit("setup missing r5 freeze or blender path")
if EXP_AGENTS not in st or EXP_BRIEF not in st or EXP_G5 not in st:
    raise SystemExit("setup missing new SHAs")
if "0b557dc3de500a39318b863997141d89a509b2423734806f58363bfa5723acfc" in st:
    raise SystemExit("setup still expects old AGENTS")
write_bytes(DST / "setup_g1_flail_r6.ps1", st.encode("utf-8"))

# ---------- pre ----------
pr = read_text(SRC / "pre.ps1")
pr = pr.replace("Runner PreScript (G1_FLAIL_r5): copy accepted r2 work copy into NEW r5 dir (never write r4/r3/r2/r1/G1/G1_PHYS/G2/G3 trees).",
                "Runner PreScript (G1_FLAIL_r6): copy accepted r2 work copy into NEW r6 dir (never write r5/r4/r3/r2/r1/G1/G1_PHYS/G2/G3 trees).")
pr = pr.replace("Do not resume r4/r3/r2 session or copy from r4 / r3 / G1_PHYS / r1. Do not use r3 work copy c92de9ee… or r4 tree.",
                "Do not resume r5/r4/r3/r2 session or copy from r5 / r4 / r3 / G1_PHYS / r1. Do not use r3 work copy c92de9ee… or r4/r5 tree.")
pr = pr.replace("$W='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r5'",
                "$W='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r6'")
if "$R5=" not in pr:
    pr = pr.replace(
        "$R4='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r4'\n",
        "$R5='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r5'\n$R4='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r4'\n",
    )
if "$expR5exit=" not in pr:
    pr = pr.replace(
        "$expR4blend='d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2'\n",
        "$expR4blend='d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2'\n"
        f"$expR5exit='{EXP_R5_EXIT}'\n"
        f"$expR5val='{EXP_R5_VAL}'\n"
        f"$expR5crash='{EXP_R5_CRASH}'\n"
        f"$expR5blend='{EXP_R5_BLEND}'\n",
    )
pr = pr.replace(
    "if ($W -eq $R1 -or $W -eq $R2 -or $W -eq $R3 -or $W -eq $R4 -or $W -eq $G1P)",
    "if ($W -eq $R1 -or $W -eq $R2 -or $W -eq $R3 -or $W -eq $R4 -or $W -eq $R5 -or $W -eq $G1P)",
)
if "if (Test-Path \"$R5\\RUNNING.lock\")" not in pr:
    pr = pr.replace(
        "if (Test-Path \"$R4\\RUNNING.lock\") { Write-Output 'R4_LOCK_EXISTS_NOT_TOUCHING'; exit 2 }\n",
        "if (Test-Path \"$R5\\RUNNING.lock\") { Write-Output 'R5_LOCK_EXISTS_NOT_TOUCHING'; exit 2 }\n"
        "if (Test-Path \"$R4\\RUNNING.lock\") { Write-Output 'R4_LOCK_EXISTS_NOT_TOUCHING'; exit 2 }\n",
    )
r5_pre_checks = '''if (Test-Path "$R5\\EXIT_G1_FLAIL_r5.json") {
  $r5e=Get-Sha256 "$R5\\EXIT_G1_FLAIL_r5.json"
  if ($r5e -ne $expR5exit) { Write-Output "R5_EXIT_MUTATED_BEFORE_PRE $r5e"; exit 2 }
  Write-Output "R5_EXIT_FROZEN_OK $r5e"
} else { Write-Output 'R5_EXIT_MISSING'; exit 2 }
if (Test-Path "$R5\\EXIT_G1_FLAIL_r5.validation.json") {
  $r5v=Get-Sha256 "$R5\\EXIT_G1_FLAIL_r5.validation.json"
  if ($r5v -ne $expR5val) { Write-Output "R5_VAL_MUTATED_BEFORE_PRE $r5v"; exit 2 }
  Write-Output "R5_VAL_FROZEN_OK $r5v"
} else { Write-Output 'R5_VAL_MISSING'; exit 2 }
if (Test-Path "$R5\\logs\\blender_5.2.4_r5_access_violation.crash.txt") {
  $r5c=Get-Sha256 "$R5\\logs\\blender_5.2.4_r5_access_violation.crash.txt"
  if ($r5c -ne $expR5crash) { Write-Output "R5_CRASH_MUTATED_BEFORE_PRE $r5c"; exit 2 }
  Write-Output "R5_CRASH_FROZEN_OK $r5c"
} else { Write-Output 'R5_CRASH_MISSING'; exit 2 }
if (Test-Path "$R5\\work\\K2_006A01_greybox_g1_flail.blend") {
  $r5b=Get-Sha256 "$R5\\work\\K2_006A01_greybox_g1_flail.blend"
  if ($r5b -ne $expR5blend) { Write-Output "R5_BLEND_MUTATED_BEFORE_PRE $r5b"; exit 2 }
  Write-Output "R5_BLEND_FROZEN_UNTOUCHED $r5b"
} else { Write-Output 'R5_BLEND_MISSING'; exit 2 }
'''
if "R5_EXIT_MUTATED_BEFORE_PRE" not in pr:
    pr = pr.replace(
        "$src=\"$R2\\work\\K2_006A01_greybox_g1_flail.blend\"\n",
        r5_pre_checks + "$src=\"$R2\\work\\K2_006A01_greybox_g1_flail.blend\"\n",
    )
pr = pr.replace("G1_FLAIL_R5_COPY_SHA_MISMATCH", "G1_FLAIL_R6_COPY_SHA_MISMATCH")
pr = pr.replace("# Never write under r3 / r2 / r1 / old G1 / G1_PHYS / G2 / G3 trees. Never copy from r3 work blend.",
                "# Never write under r5 / r4 / r3 / r2 / r1 / old G1 / G1_PHYS / G2 / G3 trees. Never copy from r5 / r4 / r3 work blend.")
# end-of-pre reconfirm r5
if "R5_EXIT_MUTATED_DURING_PRE" not in pr:
    pr = pr.replace(
        "$r4b2=Get-Sha256 \"$R4\\work\\K2_006A01_greybox_g1_flail.blend\"\n"
        "if ($r4b2 -ne $expR4blend) { Write-Output \"R4_BLEND_MUTATED_DURING_PRE $r4b2\"; exit 2 }\n",
        "$r4b2=Get-Sha256 \"$R4\\work\\K2_006A01_greybox_g1_flail.blend\"\n"
        "if ($r4b2 -ne $expR4blend) { Write-Output \"R4_BLEND_MUTATED_DURING_PRE $r4b2\"; exit 2 }\n"
        "$r5e2=Get-Sha256 \"$R5\\EXIT_G1_FLAIL_r5.json\"\n"
        "if ($r5e2 -ne $expR5exit) { Write-Output \"R5_EXIT_MUTATED_DURING_PRE $r5e2\"; exit 2 }\n"
        "$r5v2=Get-Sha256 \"$R5\\EXIT_G1_FLAIL_r5.validation.json\"\n"
        "if ($r5v2 -ne $expR5val) { Write-Output \"R5_VAL_MUTATED_DURING_PRE $r5v2\"; exit 2 }\n"
        "$r5c2=Get-Sha256 \"$R5\\logs\\blender_5.2.4_r5_access_violation.crash.txt\"\n"
        "if ($r5c2 -ne $expR5crash) { Write-Output \"R5_CRASH_MUTATED_DURING_PRE $r5c2\"; exit 2 }\n"
        "$r5b2=Get-Sha256 \"$R5\\work\\K2_006A01_greybox_g1_flail.blend\"\n"
        "if ($r5b2 -ne $expR5blend) { Write-Output \"R5_BLEND_MUTATED_DURING_PRE $r5b2\"; exit 2 }\n",
    )
if "$W='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r5'" in pr:
    raise SystemExit("pre W still r5")
if "Copy-Item -LiteralPath $src -Destination $ca -Force" not in pr:
    raise SystemExit("pre missing r2 copy")
if EXP_R5_EXIT not in pr:
    raise SystemExit("pre missing r5 freeze")
write_bytes(DST / "pre.ps1", pr.encode("utf-8"))

# ---------- validate_exit.ps1 (UTF-8 BOM) ----------
va = read_text(SRC / "validate_exit.ps1")
va = va.replace(
    "# K2_006A01 G1_FLAIL_r5 EXIT machine gate.",
    "# K2_006A01 G1_FLAIL_r6 EXIT machine gate.",
)
va = va.replace(
    "# Rewrites EXIT_G1_FLAIL_r5.json to FAIL if any check fails. Never overwrite r4 EXIT_G1_FLAIL_r4.json, r3 EXIT_G1_FLAIL_r3.json, r2 EXIT_G1_FLAIL_r2.json or r1 EXIT_G1_FLAIL.json.",
    "# Rewrites EXIT_G1_FLAIL_r6.json to FAIL if any check fails. Never overwrite r5 EXIT_G1_FLAIL_r5.json, r4 EXIT_G1_FLAIL_r4.json, r3 EXIT_G1_FLAIL_r3.json, r2 EXIT_G1_FLAIL_r2.json or r1 EXIT_G1_FLAIL.json.",
)
va = va.replace(
    "# Never writes into greybox_g1 / greybox_g1_phys / r1 greybox_g1_flail / r2 greybox_g1_flail_r2 / r3 greybox_g1_flail_r3 / r4 greybox_g1_flail_r4 or other old trees.",
    "# Never writes into greybox_g1 / greybox_g1_phys / r1 greybox_g1_flail / r2 greybox_g1_flail_r2 / r3 greybox_g1_flail_r3 / r4 greybox_g1_flail_r4 / r5 greybox_g1_flail_r5 or other old trees.",
)
va = va.replace(
    "# script_sha256_before/after = 8132bc64c30e6684f1d965edc301a7f9efe76d4b7398b03ce0ff8680c51c2ee3 (r5 W path only vs r4 6fd0c55999ce09cf561c4f27699f5eab061b8d585af0b12a95144a26208ef97d; no -autoexit; timing unchanged).",
    f"# script_sha256_before/after = {EXP_G5} (r6 W path only vs r5 {OLD_G5}; no -autoexit; timing unchanged). Rules AGENTS={EXP_AGENTS}; K2={EXP_K2}.",
)
va = va.replace(
    "if (-not $Root) { $Root = 'C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r5' }\n"
    "if (-not $Phase) { $Phase = 'G1_FLAIL_r5' }",
    "if (-not $Root) { $Root = 'C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r6' }\n"
    "if (-not $Phase) { $Phase = 'G1_FLAIL_r6' }",
)
va = va.replace("$expScript='8132bc64c30e6684f1d965edc301a7f9efe76d4b7398b03ce0ff8680c51c2ee3'", f"$expScript='{EXP_G5}'")
if "$expR5exit=" not in va:
    va = va.replace(
        "$expR4blend='d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2'\n",
        "$expR4blend='d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2'\n"
        f"$expR5exit='{EXP_R5_EXIT}'\n"
        f"$expR5val='{EXP_R5_VAL}'\n"
        f"$expR5crash='{EXP_R5_CRASH}'\n"
        f"$expR5blend='{EXP_R5_BLEND}'\n"
        f"$expAgents='{EXP_AGENTS}'\n"
        f"$expK2='{EXP_K2}'\n",
    )
if "$r5root=" not in va:
    va = va.replace(
        "$r4root='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r4'\n",
        "$r4root='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r4'\n"
        "$r5root='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r5'\n",
    )
if R5_SESS not in va:
    va = va.replace(
        "  '01a1dd77-909c-7e80-86d5-d4fd4776feae'\n)",
        "  '01a1dd77-909c-7e80-86d5-d4fd4776feae',\n"
        f"  '{R5_SESS}'\n)",
    )
if "K2_006A01_greybox_g1_flail_r5\\" not in va.split("function Assert-SafeTarget")[1][:2000] if False else "":
    pass
# add r5 to forbidden write list
if "'C:\\\\Users\\\\Administrator\\\\k2_replica\\\\K2_006A01_greybox_g1_flail_r5\\\\'" not in va.replace("'", "'"):
    va = va.replace(
        "    'C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r4\\',\n"
        "    'C:\\Users\\Administrator\\k2_scn01\\v3e_r9_build\\'\n",
        "    'C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r4\\',\n"
        "    'C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r5\\',\n"
        "    'C:\\Users\\Administrator\\k2_scn01\\v3e_r9_build\\'\n",
    )
# required evidence: add cache_probe
if "qa\\cache_probe.json" not in va:
    va = va.replace(
        "  @{check='flail_bake'; path='qa\\flail_bake.json'},\n",
        "  @{check='flail_bake'; path='qa\\flail_bake.json'},\n"
        "  @{check='cache_probe'; path='qa\\cache_probe.json'},\n",
    )
va = va.replace(
    "if (-not $j.stage -or ([string]$j.stage -ne 'G1_FLAIL_r5')) { [void]$fails.Add(\"EXIT stage=$($j.stage) != G1_FLAIL_r5\") }",
    "if (-not $j.stage -or ([string]$j.stage -ne 'G1_FLAIL_r6')) { [void]$fails.Add(\"EXIT stage=$($j.stage) != G1_FLAIL_r6\") }",
)
# frozen r5 checks
if "r5 FAIL EXIT" not in va:
    va = va.replace(
        "Check-Frozen (Join-Path $r4root 'work\\K2_006A01_greybox_g1_flail.blend') $expR4blend 'r4 work blend'\n",
        "Check-Frozen (Join-Path $r4root 'work\\K2_006A01_greybox_g1_flail.blend') $expR4blend 'r4 work blend'\n"
        "Check-Frozen (Join-Path $r5root 'EXIT_G1_FLAIL_r5.json') $expR5exit 'r5 FAIL EXIT'\n"
        "Check-Frozen (Join-Path $r5root 'EXIT_G1_FLAIL_r5.validation.json') $expR5val 'r5 validation'\n"
        "Check-Frozen (Join-Path $r5root 'logs\\blender_5.2.4_r5_access_violation.crash.txt') $expR5crash 'r5 crash log'\n"
        "Check-Frozen (Join-Path $r5root 'work\\K2_006A01_greybox_g1_flail.blend') $expR5blend 'r5 work blend'\n",
    )
# rules SHA in W
if "W _rules AGENTS" not in va and "rules AGENTS sha" not in va:
    insert = (
        "\n# This-round rules in W must be the current official copies\n"
        "$agentsFile = Join-Path $Root '_rules\\AGENTS.md'\n"
        "$k2file = Join-Path $Root '_rules\\K2.md'\n"
        "if (-not (Test-Path -LiteralPath $agentsFile)) { [void]$fails.Add('W _rules\\AGENTS.md missing') }\n"
        "else {\n"
        "  $ag = Get-Sha256 $agentsFile\n"
        "  if ($ag -ne $expAgents) { [void]$fails.Add(\"W _rules\\AGENTS.md sha=$ag != $expAgents\") }\n"
        "  else { [void]$checked.Add(\"W AGENTS $ag\") }\n"
        "}\n"
        "if (-not (Test-Path -LiteralPath $k2file)) { [void]$fails.Add('W _rules\\K2.md missing') }\n"
        "else {\n"
        "  $k2s = Get-Sha256 $k2file\n"
        "  if ($k2s -ne $expK2) { [void]$fails.Add(\"W _rules\\K2.md sha=$k2s != $expK2\") }\n"
        "  else { [void]$checked.Add(\"W K2 $k2s\") }\n"
        "}\n"
    )
    needle = "# Mother SHA now\n"
    if needle not in va:
        raise SystemExit("validate missing mother SHA needle")
    va = va.replace(needle, insert + needle, 1)

# safety: current Root/Phase must be r6; r5 tree must remain as frozen path
if "if (-not $Root) { $Root = 'C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r6' }" not in va:
    raise SystemExit("validate Root not r6")
if "if (-not $Phase) { $Phase = 'G1_FLAIL_r6' }" not in va:
    raise SystemExit("validate Phase not r6")
if EXP_G5 not in va:
    raise SystemExit("validate missing new script SHA")
if OLD_G5 in va and "$expScript=" in va:
    # old sha may appear only as comment contrast; must not be expScript value
    if f"$expScript='{OLD_G5}'" in va:
        raise SystemExit("validate expScript still old")
if EXP_AGENTS not in va or EXP_R5_EXIT not in va or R5_SESS not in va:
    raise SystemExit("validate missing agents/r5 freeze/session")
if "persistent_disk_cache_verification_completed" not in va or "saved_work_reopen_verified" not in va:
    raise SystemExit("validate dropped persistence gates")
if "!= G1_FLAIL_r5" in va or "$Phase = 'G1_FLAIL_r5'" in va:
    raise SystemExit("validate still current-phase r5")
write_bytes(DST / "validate_exit.ps1", b"\xef\xbb\xbf" + va.encode("utf-8"))
# parse-ish: BOM present
vb = (DST / "validate_exit.ps1").read_bytes()
if not vb.startswith(b"\xef\xbb\xbf"):
    raise SystemExit("validate missing BOM after write")

print("PACK_CORE_OK")
