#!/usr/bin/env python3
# Generate _pc_stage_g1_flail_r5 from r4 pack + r5 BRIEF/TASK. Bytes of BRIEF/TASK/AGENTS/K2/mcp files are copied, not rewritten.
from __future__ import annotations
import hashlib, pathlib, shutil, re

SRC = pathlib.Path("/workspace/tasks/K2_006A01/_pc_stage_g1_flail_r4")
DST = pathlib.Path("/workspace/tasks/K2_006A01/_pc_stage_g1_flail_r5")
BRIEF_SRC = pathlib.Path("/workspace/tasks/K2_006A01/BRIEF_G1_FLAIL_r5.md")
TASK_SRC = pathlib.Path("/workspace/tasks/K2_006A01/TASK.md")

EXP_BRIEF = "df70d2dbb48d3dc7d399f13d6ee7974915e58b317341064e8c1b2229c9d0ed0d"
EXP_TASK = "86cd1dced4f2ed49f2e2892ae450e8ea2527d06a09879ea1fc338657dc603574"
EXP_AGENTS = "0b557dc3de500a39318b863997141d89a509b2423734806f58363bfa5723acfc"
EXP_K2 = "6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505"
EXP_MCP_PY = "ddc0db416929faed6567b90f2b50a0dc07b7e6fb6cc7cc1951fcfb90e4c5482e"
EXP_MCP_CMD = "b0bd0554762aafc616b714048e4d7acdb2c9cc1145bac6b61bf403993b9fe0bf"
OLD_G5 = "6fd0c55999ce09cf561c4f27699f5eab061b8d585af0b12a95144a26208ef97d"
ZIP_SHA = "bbd78f8931dc940444da4ff2983374930f9f5c092ae0e330588e9760bb9d967c"
ZIP_URL = "https://download.blender.org/release/Blender5.2/blender-5.2.4-windows-x64.zip"
BLENDER_EXE = r"C:\Users\Administrator\blender\blender-5.2.4-windows-x64\blender.exe"
EXP_R4_EXIT = "085c625445b778ab7fc7f712e9f326765284a941407f4f07de22a2987ed9ecf6"
EXP_R4_VAL = "d39e448b8bad23fc49f3a29d7a6df5c4619d850d13b13178920176ec0651e05d"
EXP_R4_BLEND = "d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2"
R4_SESS = "01a1dd77-909c-7e80-86d5-d4fd4776feae"

def sha256(p: pathlib.Path) -> str:
    h = hashlib.sha256()
    h.update(p.read_bytes())
    return h.hexdigest()

def write_bytes(p: pathlib.Path, data: bytes) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(data)

def read_text(p: pathlib.Path) -> str:
    b = p.read_bytes()
    if b.startswith(b"\xef\xbb\xbf"):
        b = b[3:]
    return b.decode("utf-8")

def simple_r4_to_r5(text: str) -> str:
    text = text.replace("K2_006A01_greybox_g1_flail_r4", "K2_006A01_greybox_g1_flail_r5")
    text = text.replace("run_codex_g1_flail_r4", "run_codex_g1_flail_r5")
    text = text.replace("prompt_G1_FLAIL_r4", "prompt_G1_FLAIL_r5")
    text = text.replace("HEADER_G1_FLAIL_r4", "HEADER_G1_FLAIL_r5")
    text = text.replace("setup_g1_flail_r4", "setup_g1_flail_r5")
    text = text.replace("_g1_flail_r4_stage", "_g1_flail_r5_stage")
    text = text.replace("G1_FLAIL_r4", "G1_FLAIL_r5")
    return text

if DST.exists():
    for p in DST.iterdir():
        if p.is_file():
            p.unlink()
        elif p.is_dir():
            shutil.rmtree(p)
DST.mkdir(parents=True, exist_ok=True)

# Exact copies
pairs = {
    "AGENTS.md": (SRC / "AGENTS.md", EXP_AGENTS),
    "K2.md": (SRC / "K2.md", EXP_K2),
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

# run_live_playback.py: only W path
pb = read_text(SRC / "run_live_playback.py")
if pb.count(r"C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r4") != 1:
    raise SystemExit("run_live_playback.py W path count unexpected")
if "K2_006A01_greybox_g1_flail_r5" in pb:
    raise SystemExit("run_live_playback.py already r5?")
import re as _re
_cmd= _re.search(r'CMD\s*=\s*\[(.*?)\]', pb, _re.S)
if not _cmd:
    raise SystemExit("run_live_playback.py CMD array missing")
if "-autoexit" in _cmd.group(1):
    raise SystemExit("run_live_playback.py CMD has -autoexit")
pb2 = pb.replace(
    r"C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r4",
    r"C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r5",
)
if pb2.replace(
    r"C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r5",
    r"C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r4",
) != pb:
    raise SystemExit("run_live_playback.py replace not reversible")
_cmd2= _re.search(r'CMD\s*=\s*\[(.*?)\]', pb2, _re.S)
if not _cmd2 or "-autoexit" in _cmd2.group(1):
    raise SystemExit("r5 playback CMD has -autoexit")
write_bytes(DST / "run_live_playback.py", pb2.encode("utf-8"))
if not (DST / "run_live_playback.py").read_bytes().endswith(b"\n"):
    raise SystemExit("playback missing newline")
G5_SHA = sha256(DST / "run_live_playback.py")
if G5_SHA == OLD_G5:
    raise SystemExit("G5 sha did not change after W path edit")
print("G5_SHA", G5_SHA)

# simple path/name scripts
for name in [
    "check_header.ps1",
    "launch.ps1",
    "launch_if_free.ps1",
    "post.ps1",
    "stop_host.ps1",
    "wait_header.ps1",
]:
    t = simple_r4_to_r5(read_text(SRC / name))
    if "greybox_g1_flail_r4" in t or "G1_FLAIL_r4" in t or "flail_r4" in t:
        raise SystemExit(f"{name} still has r4 token: {t}")
    write_bytes(DST / name, t.encode("utf-8"))

# runner
rt = read_text(SRC / "run_codex_g1_flail_r4.ps1")
rt = simple_r4_to_r5(rt)
old_cmt = "do not resume r3 01a1d8f4-b7e5-7a20-a735-2dbf6d04e946, r2 01a1d5f0-f940-7b82-bba3-521837043812 or r1 01a1d58c-2245-7892-9d0c-7973c65159f5."
new_cmt = "do not resume r4 01a1dd77-909c-7e80-86d5-d4fd4776feae, r3 01a1d8f4-b7e5-7a20-a735-2dbf6d04e946, r2 01a1d5f0-f940-7b82-bba3-521837043812 or r1 01a1d58c-2245-7892-9d0c-7973c65159f5."
if old_cmt in rt:
    rt = rt.replace(old_cmt, new_cmt)
elif new_cmt not in rt and "do not resume r3" in rt:
    rt = rt.replace(
        "do not resume r3 01a1d8f4-b7e5-7a20-a735-2dbf6d04e946, r2 01a1d5f0-f940-7b82-bba3-521837043812 or r1 01a1d58c-2245-7892-9d0c-7973c65159f5.",
        "do not resume r4 01a1dd77-909c-7e80-86d5-d4fd4776feae, r3 01a1d8f4-b7e5-7a20-a735-2dbf6d04e946, r2 01a1d5f0-f940-7b82-bba3-521837043812 or r1 01a1d58c-2245-7892-9d0c-7973c65159f5.",
    )
if "01a1dd77-909c-7e80-86d5-d4fd4776feae" not in rt:
    raise SystemExit("runner missing r4 session ban")
if "K2_006A01_greybox_g1_flail_r4" in rt or "G1_FLAIL_r4" in rt:
    raise SystemExit("runner still has r4 stage/path")
if "priority is not allowed" not in rt:
    raise SystemExit("runner lost priority guard")
write_bytes(DST / "run_codex_g1_flail_r5.ps1", rt.encode("utf-8"))

# start_host.ps1 (new blender path + version check)
start = r'''# Start background Blender MCP host on the G1_FLAIL_r5 work copy only. Loopback 127.0.0.1:9876. New host; do not reuse r4/r3/r2 session/host or r1. Host must be official portable 5.2.4; do not fall back to 5.2.1.
param([string]$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r5',[int]$Port=9876,[int]$MaxMin=300)
$ErrorActionPreference='Stop'
$blender='C:\Users\Administrator\blender\blender-5.2.4-windows-x64\blender.exe'
$blend=Join-Path $W 'work\K2_006A01_greybox_g1_flail.blend'
$addon='C:\Users\Administrator\k2_scn01\mcp_pilot_r1\_mcp\venv\Lib\site-packages\blender_mcp\bundled\addon.py'
$state=Join-Path $W '_mcp\state'
$log=Join-Path $W ("logs\mcp_host_{0}.log" -f (Get-Date -Format 'yyyyMMdd_HHmmss'))
New-Item -ItemType Directory -Force $state | Out-Null
if (Test-Path "$state\host_ready.json") {
  $r = Get-Content "$state\host_ready.json" -Raw | ConvertFrom-Json
  if (Get-Process -Id $r.pid -ErrorAction SilentlyContinue) { if (-not (Test-Path "$state\host_exit.json") -or ((Get-Item "$state\host_exit.json").LastWriteTime -lt (Get-Item "$state\host_ready.json").LastWriteTime)) { Write-Output "HOST_ALREADY_RUNNING pid=$($r.pid)"; exit 0 } }
}
$busy = Get-NetTCPConnection -LocalPort $Port -State Listen -ErrorAction SilentlyContinue
if ($busy) { Write-Output "PORT_BUSY $Port owner=$($busy.OwningProcess -join ',')"; exit 3 }
Remove-Item "$state\host_ready.json","$state\host_exit.json","$state\STOP" -ErrorAction SilentlyContinue
foreach($f in @($blender,$blend,$addon)){ if(-not(Test-Path $f)){ Write-Output "MISSING $f"; exit 2 } }
if ($blender -like '*\Blender Foundation\Blender 5.2\blender.exe') { Write-Output 'REFUSING_521_PATH'; exit 2 }
$verOut = & $blender --version 2>&1 | Out-String
Write-Output ("BLENDER_VERSION " + ($verOut -split "`n")[0])
if ($verOut -notmatch 'Blender 5\.2\.4') { Write-Output "BLENDER_VERSION_FAIL expected 5.2.4"; exit 2 }
$args2 = @('--background','--factory-startup',"`"$blend`"",'--python',"`"$W\_mcp\mcp_bg_host.py`"",'--','--addon',"`"$addon`"",'--host','127.0.0.1','--port',"$Port",'--state',"`"$state`"",'--max-min',"$MaxMin")
$p = Start-Process -FilePath $blender -ArgumentList $args2 -RedirectStandardOutput $log -RedirectStandardError "$log.err" -WindowStyle Hidden -PassThru
for($i=0;$i -lt 90;$i++){ if(Test-Path "$state\host_ready.json"){break}; if($p.HasExited){break}; Start-Sleep -Milliseconds 500 }
if (-not (Test-Path "$state\host_ready.json")) { Write-Output "HOST_START_FAIL exited=$($p.HasExited) log=$log"; exit 4 }
$ready = Get-Content "$state\host_ready.json" -Raw | ConvertFrom-Json
if ($ready.blender -and ([string]$ready.blender -notmatch '5\.2\.4')) { Write-Output "HOST_BPY_VERSION_FAIL $($ready.blender)"; New-Item "$state\STOP" -ItemType File -Force | Out-Null; exit 4 }
$l = Get-NetTCPConnection -LocalPort $Port -State Listen -ErrorAction SilentlyContinue | Select-Object LocalAddress,LocalPort,OwningProcess
$l | ConvertTo-Json | Set-Content (Join-Path $W 'qa\mcp_listen_check.json') -Encoding UTF8
$bad = $l | Where-Object { $_.LocalAddress -ne '127.0.0.1' }
if ($bad) { Write-Output "NON_LOOPBACK_LISTEN -> stopping"; New-Item "$state\STOP" -ItemType File | Out-Null; exit 5 }
Write-Output "HOST_STARTED pid=$($p.Id) port=$Port blender=$blender log=$log"
exit 0
'''
if not start.endswith("\n"):
    start += "\n"
write_bytes(DST / "start_host.ps1", start.encode("utf-8"))

# ---------- setup ----------
st = read_text(SRC / "setup_g1_flail_r4.ps1")
st = st.replace(
    "# Install G1_FLAIL_r4 tree from _g1_flail_r4_stage + verified refs. Does not start Blender or copy the work blend (pre.ps1 does that). Never writes r3 K2_006A01_greybox_g1_flail_r3, r2 K2_006A01_greybox_g1_flail_r2, r1 K2_006A01_greybox_g1_flail, or greybox_g1_phys.\n# Does NOT write RUNNING.lock (the runner writes it after launch, with PID and heartbeat).\n# Must not write into greybox_g1 / greybox_g1_phys / greybox_g2 / greybox_g2_phys / greybox_g3 / greybox_g3_phys / r1 greybox_g1_flail / r2 greybox_g1_flail_r2 / r3 greybox_g1_flail_r3 / stitch trees.",
    "# Install G1_FLAIL_r5 tree from _g1_flail_r5_stage + verified refs. Does not start Blender or copy the work blend (pre.ps1 does that). Never writes r4 K2_006A01_greybox_g1_flail_r4, r3 K2_006A01_greybox_g1_flail_r3, r2 K2_006A01_greybox_g1_flail_r2, r1 K2_006A01_greybox_g1_flail, or greybox_g1_phys.\n# Does NOT write RUNNING.lock (the runner writes it after launch, with PID and heartbeat).\n# Must not write into greybox_g1 / greybox_g1_phys / greybox_g2 / greybox_g2_phys / greybox_g3 / greybox_g3_phys / r1 greybox_g1_flail / r2 greybox_g1_flail_r2 / r3 greybox_g1_flail_r3 / r4 greybox_g1_flail_r4 / stitch trees.\n# Host blender must be official portable 5.2.4; never overwrite/uninstall or use 5.2.1.",
)
st = st.replace("$Stage='C:\\Users\\Administrator\\k2_replica\\_g1_flail_r4_stage'", "$Stage='C:\\Users\\Administrator\\k2_replica\\_g1_flail_r5_stage'")
st = st.replace("$W='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r4'", "$W='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r5'")
st = st.replace(
    "$R3='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r3'\n$R2=",
    "$R4='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r4'\n$R3='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r3'\n$R2=",
)
st = st.replace("$expBrief='76c508e4cae61771524bafa937759377ffaba0dd334278beb23b917e29b2ae7e'", "$expBrief='df70d2dbb48d3dc7d399f13d6ee7974915e58b317341064e8c1b2229c9d0ed0d'")
st = st.replace("$expTask='1e6c3992e71ec68ee42fa6299bc92d1c7819a0c2fd93b84c318358bfccfb840d'", "$expTask='86cd1dced4f2ed49f2e2892ae450e8ea2527d06a09879ea1fc338657dc603574'")
st = st.replace("$expScript='6fd0c55999ce09cf561c4f27699f5eab061b8d585af0b12a95144a26208ef97d'", f"$expScript='{G5_SHA}'")
if "$expR3val=" not in st:
    raise SystemExit("setup missing expR3val")
st = st.replace(
    "$expR3val='94b901a2387f5111fd5eec25496e316f245dee301f238fa855b7c2d1974a5920'\n",
    "$expR3val='94b901a2387f5111fd5eec25496e316f245dee301f238fa855b7c2d1974a5920'\n"
    "$expR4exit='085c625445b778ab7fc7f712e9f326765284a941407f4f07de22a2987ed9ecf6'\n"
    "$expR4val='d39e448b8bad23fc49f3a29d7a6df5c4619d850d13b13178920176ec0651e05d'\n"
    "$expR4blend='d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2'\n"
    "$expZip='bbd78f8931dc940444da4ff2983374930f9f5c092ae0e330588e9760bb9d967c'\n"
    "$blender524='C:\\Users\\Administrator\\blender\\blender-5.2.4-windows-x64\\blender.exe'\n"
    "$zip524='C:\\Users\\Administrator\\blender\\blender-5.2.4-windows-x64.zip'\n"
    "$old521='C:\\Program Files\\Blender Foundation\\Blender 5.2\\blender.exe'\n",
)
st = st.replace(
    "if ($W -eq $R1 -or $W -eq $R2 -or $W -eq $R3 -or $W -eq $G1P) { Write-Output 'SETUP_REFUSING_OLD_W'; exit 2 }",
    "if ($W -eq $R1 -or $W -eq $R2 -or $W -eq $R3 -or $W -eq $R4 -or $W -eq $G1P) { Write-Output 'SETUP_REFUSING_OLD_W'; exit 2 }",
)
st = st.replace(
    "if (Test-Path \"$R3\\RUNNING.lock\") { Write-Output 'R3_LOCK_EXISTS'; exit 2 }",
    "if (Test-Path \"$R4\\RUNNING.lock\") { Write-Output 'R4_LOCK_EXISTS'; exit 2 }\n"
    "if (Test-Path \"$R3\\RUNNING.lock\") { Write-Output 'R3_LOCK_EXISTS'; exit 2 }",
)
st = st.replace(
    "if ((Test-Path \"$W\\work\\K2_006A01_greybox_g1_flail.blend\") -or (Test-Path \"$W\\EXIT_G1_FLAIL_r4.json\") -or (Test-Path \"$W\\EXIT_G1_FLAIL_r3.json\") -or (Test-Path \"$W\\EXIT_G1_FLAIL_r2.json\") -or (Test-Path \"$W\\EXIT_G1_FLAIL.json\")) {",
    "if ((Test-Path \"$W\\work\\K2_006A01_greybox_g1_flail.blend\") -or (Test-Path \"$W\\EXIT_G1_FLAIL_r5.json\") -or (Test-Path \"$W\\EXIT_G1_FLAIL_r4.json\") -or (Test-Path \"$W\\EXIT_G1_FLAIL_r3.json\") -or (Test-Path \"$W\\EXIT_G1_FLAIL_r2.json\") -or (Test-Path \"$W\\EXIT_G1_FLAIL.json\")) {",
)
# Insert blender 5.2.4 hard check before creating W / copying
needle = "Write-Output '=== SETUP PRE-SHA mother / r2 / r1 / G1_PHYS (must already match, do not write) ==='"
blender_block = """Write-Output '=== SETUP BLENDER 5.2.4 CHECK (before packing W) ==='
if (-not (Test-Path $blender524)) { Write-Output "BLENDER_524_MISSING $blender524"; exit 2 }
if ($blender524 -like '*\\Blender Foundation\\Blender 5.2\\blender.exe') { Write-Output 'REFUSING_521_PATH'; exit 2 }
if (-not (Test-Path $zip524)) { Write-Output "BLENDER_524_ZIP_MISSING $zip524"; exit 2 }
$zipSha=Get-Sha256 $zip524
if ($zipSha -ne $expZip) { Write-Output "BLENDER_524_ZIP_SHA_MISMATCH $zipSha"; exit 2 }
Write-Output "BLENDER_524_ZIP_OK $zipSha"
$verOut = & $blender524 --version 2>&1 | Out-String
Write-Output $verOut.Trim()
if ($verOut -notmatch 'Blender 5\\.2\\.4') { Write-Output 'BLENDER_524_VERSION_FAIL'; exit 2 }
if (Test-Path $old521) { Write-Output ("OLD_521_PRESENT_UNTOUCHED_SHA=" + (Get-Sha256 $old521)) }
Write-Output '=== SETUP PRE-SHA mother / r2 / r1 / r4 / G1_PHYS (must already match, do not write) ==='"""
if needle not in st:
    raise SystemExit("setup needle for blender block missing")
st = st.replace(needle, blender_block)

# add r4 frozen rows in the foreach list (before G1P rows is fine; add after R3_VAL)
st = st.replace(
    "  @(\"$R3\\EXIT_G1_FLAIL_r3.validation.json\",$expR3val,'R3_VAL'),\n",
    "  @(\"$R3\\EXIT_G1_FLAIL_r3.validation.json\",$expR3val,'R3_VAL'),\n"
    "  @(\"$R4\\EXIT_G1_FLAIL_r4.json\",$expR4exit,'R4_EXIT'),\n"
    "  @(\"$R4\\EXIT_G1_FLAIL_r4.validation.json\",$expR4val,'R4_VAL'),\n"
    "  @(\"$R4\\work\\K2_006A01_greybox_g1_flail.blend\",$expR4blend,'R4_BLEND'),\n",
)

st = st.replace("Copy-Stage 'run_codex_g1_flail_r4.ps1' \"$W\\_runner\\run_codex_g1_flail_r4.ps1\"", "Copy-Stage 'run_codex_g1_flail_r5.ps1' \"$W\\_runner\\run_codex_g1_flail_r5.ps1\"")
st = st.replace("Copy-Stage 'prompt_G1_FLAIL_r4.txt' \"$W\\logs\\prompt_G1_FLAIL_r4.txt\"", "Copy-Stage 'prompt_G1_FLAIL_r5.txt' \"$W\\logs\\prompt_G1_FLAIL_r5.txt\"")

# write blender_version.json after packing rules/files, before BRIEF mtime bump
brief_mtime_needle = "# BRIEF must be newer than TASK (bytes unchanged)"
bv_write = '''# Record verified 5.2.4 (setup already checked exe + zip SHA)
$verLine = (($verOut -split "`n") | Where-Object { $_ -match 'Blender' } | Select-Object -First 1)
if (-not $verLine) { $verLine = '5.2.4' }
$bv = [ordered]@{ path=$blender524; version=($verLine.Trim()); zip_sha256=$zipSha; zip_url='https://download.blender.org/release/Blender5.2/blender-5.2.4-windows-x64.zip' }
[IO.File]::WriteAllText("$W\\qa\\blender_version.json", ($bv|ConvertTo-Json), (New-Object Text.UTF8Encoding $false))
Write-Output ("BLENDER_VERSION_JSON " + (Get-Sha256 "$W\\qa\\blender_version.json"))

# BRIEF must be newer than TASK (bytes unchanged)'''
if brief_mtime_needle not in st:
    raise SystemExit("setup BRIEF mtime needle missing")
st = st.replace(brief_mtime_needle, bv_write)

# re-confirm r4 after copies
st = st.replace(
    "$r3vNow=Get-Sha256 \"$R3\\EXIT_G1_FLAIL_r3.validation.json\"\n"
    "if ($r3vNow -ne $expR3val) { Write-Output \"R3_VAL_MUTATED_DURING_SETUP $r3vNow\"; exit 2 }\n",
    "$r3vNow=Get-Sha256 \"$R3\\EXIT_G1_FLAIL_r3.validation.json\"\n"
    "if ($r3vNow -ne $expR3val) { Write-Output \"R3_VAL_MUTATED_DURING_SETUP $r3vNow\"; exit 2 }\n"
    "$r4eNow=Get-Sha256 \"$R4\\EXIT_G1_FLAIL_r4.json\"\n"
    "if ($r4eNow -ne $expR4exit) { Write-Output \"R4_EXIT_MUTATED_DURING_SETUP $r4eNow\"; exit 2 }\n"
    "$r4vNow=Get-Sha256 \"$R4\\EXIT_G1_FLAIL_r4.validation.json\"\n"
    "if ($r4vNow -ne $expR4val) { Write-Output \"R4_VAL_MUTATED_DURING_SETUP $r4vNow\"; exit 2 }\n"
    "$r4bNow=Get-Sha256 \"$R4\\work\\K2_006A01_greybox_g1_flail.blend\"\n"
    "if ($r4bNow -ne $expR4blend) { Write-Output \"R4_BLEND_MUTATED_DURING_SETUP $r4bNow\"; exit 2 }\n",
)
st = st.replace(
    "if ($scriptTxt -notmatch 'K2_006A01_greybox_g1_flail_r4') { Write-Output 'G5_SCRIPT_W_PATH_NOT_R4'; exit 2 }\n"
    "if ($scriptTxt -match 'K2_006A01_greybox_g1_flail_r3') { Write-Output 'G5_SCRIPT_W_PATH_STILL_R3'; exit 2 }",
    "if ($scriptTxt -notmatch 'K2_006A01_greybox_g1_flail_r5') { Write-Output 'G5_SCRIPT_W_PATH_NOT_R5'; exit 2 }\n"
    "if ($scriptTxt -match 'K2_006A01_greybox_g1_flail_r4') { Write-Output 'G5_SCRIPT_W_PATH_STILL_R4'; exit 2 }\n"
    "if ($scriptTxt -match 'K2_006A01_greybox_g1_flail_r3') { Write-Output 'G5_SCRIPT_W_PATH_STILL_R3'; exit 2 }",
)
st = st.replace(
    "Write-Output (\"PROMPT_SHA=\" + (Get-Sha256 \"$W\\logs\\prompt_G1_FLAIL_r4.txt\"))\n"
    "Write-Output (\"RUNNER_SHA=\" + (Get-Sha256 \"$W\\_runner\\run_codex_g1_flail_r4.ps1\"))",
    "Write-Output (\"PROMPT_SHA=\" + (Get-Sha256 \"$W\\logs\\prompt_G1_FLAIL_r5.txt\"))\n"
    "Write-Output (\"RUNNER_SHA=\" + (Get-Sha256 \"$W\\_runner\\run_codex_g1_flail_r5.ps1\"))",
)
# leftover r4 current-tree tokens that should now be r5
if "prompt_G1_FLAIL_r4" in st or "run_codex_g1_flail_r4" in st or "_g1_flail_r4_stage" in st:
    raise SystemExit("setup still references r4 stage/runner/prompt names")
if "$W='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r4'" in st:
    raise SystemExit("setup W still r4")
if "085c625445b778ab7fc7f712e9f326765284a941407f4f07de22a2987ed9ecf6" not in st:
    raise SystemExit("setup missing r4 EXIT freeze")
if "blender-5.2.4-windows-x64\\blender.exe" not in st:
    raise SystemExit("setup missing 5.2.4 path")
write_bytes(DST / "setup_g1_flail_r5.ps1", st.encode("utf-8"))

# ---------- pre ----------
pr = read_text(SRC / "pre.ps1")
pr = pr.replace(
    "# Runner PreScript (G1_FLAIL_r4): copy accepted r2 work copy into NEW r4 dir (never write r3/r2/r1/G1/G1_PHYS/G2/G3 trees). Verify SHA, start a NEW loopback MCP host. Do not resume r3/r2 session or copy from r3 / G1_PHYS / r1. Do not use r3 work copy c92de9ee….",
    "# Runner PreScript (G1_FLAIL_r5): copy accepted r2 work copy into NEW r5 dir (never write r4/r3/r2/r1/G1/G1_PHYS/G2/G3 trees). Verify SHA, start a NEW loopback MCP host on official 5.2.4. Do not resume r4/r3/r2 session or copy from r4 / r3 / G1_PHYS / r1. Do not use r3 work copy c92de9ee… or r4 tree.",
)
pr = pr.replace("$W='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r4'", "$W='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r5'")
pr = pr.replace(
    "$R3='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r3'\n$R2=",
    "$R4='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r4'\n$R3='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r3'\n$R2=",
)
pr = pr.replace(
    "$expR3blend='c92de9eed1212011a131653e5346112c8ae8a9a18390e6a7656e56e180a6e93a'\n",
    "$expR3blend='c92de9eed1212011a131653e5346112c8ae8a9a18390e6a7656e56e180a6e93a'\n"
    "$expR4exit='085c625445b778ab7fc7f712e9f326765284a941407f4f07de22a2987ed9ecf6'\n"
    "$expR4blend='d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2'\n"
    "$blender524='C:\\Users\\Administrator\\blender\\blender-5.2.4-windows-x64\\blender.exe'\n",
)
pr = pr.replace(
    "if ($W -eq $R1 -or $W -eq $R2 -or $W -eq $R3 -or $W -eq $G1P) { Write-Output 'PRE_REFUSING_OLD_W'; exit 2 }",
    "if ($W -eq $R1 -or $W -eq $R2 -or $W -eq $R3 -or $W -eq $R4 -or $W -eq $G1P) { Write-Output 'PRE_REFUSING_OLD_W'; exit 2 }",
)
pr = pr.replace(
    "if (Test-Path \"$R3\\RUNNING.lock\") { Write-Output 'R3_LOCK_EXISTS_NOT_TOUCHING'; exit 2 }",
    "if (Test-Path \"$R4\\RUNNING.lock\") { Write-Output 'R4_LOCK_EXISTS_NOT_TOUCHING'; exit 2 }\n"
    "if (Test-Path \"$R3\\RUNNING.lock\") { Write-Output 'R3_LOCK_EXISTS_NOT_TOUCHING'; exit 2 }",
)
pr = pr.replace(
    "if (Test-Path \"$R3\\work\\K2_006A01_greybox_g1_flail.blend\") {\n  $r3b=Get-Sha256 \"$R3\\work\\K2_006A01_greybox_g1_flail.blend\"\n  if ($r3b -ne $expR3blend) { Write-Output \"R3_BLEND_MUTATED_BEFORE_PRE $r3b\"; exit 2 }\n  Write-Output \"R3_BLEND_FROZEN_UNTOUCHED $r3b\"\n} else { Write-Output 'R3_BLEND_MISSING'; exit 2 }\n",
    "if (Test-Path \"$R3\\work\\K2_006A01_greybox_g1_flail.blend\") {\n  $r3b=Get-Sha256 \"$R3\\work\\K2_006A01_greybox_g1_flail.blend\"\n  if ($r3b -ne $expR3blend) { Write-Output \"R3_BLEND_MUTATED_BEFORE_PRE $r3b\"; exit 2 }\n  Write-Output \"R3_BLEND_FROZEN_UNTOUCHED $r3b\"\n} else { Write-Output 'R3_BLEND_MISSING'; exit 2 }\n"
    "if (Test-Path \"$R4\\EXIT_G1_FLAIL_r4.json\") {\n  $r4e=Get-Sha256 \"$R4\\EXIT_G1_FLAIL_r4.json\"\n  if ($r4e -ne $expR4exit) { Write-Output \"R4_EXIT_MUTATED_BEFORE_PRE $r4e\"; exit 2 }\n  Write-Output \"R4_EXIT_FROZEN_OK $r4e\"\n} else { Write-Output 'R4_EXIT_MISSING'; exit 2 }\n"
    "if (Test-Path \"$R4\\work\\K2_006A01_greybox_g1_flail.blend\") {\n  $r4b=Get-Sha256 \"$R4\\work\\K2_006A01_greybox_g1_flail.blend\"\n  if ($r4b -ne $expR4blend) { Write-Output \"R4_BLEND_MUTATED_BEFORE_PRE $r4b\"; exit 2 }\n  Write-Output \"R4_BLEND_FROZEN_UNTOUCHED $r4b\"\n} else { Write-Output 'R4_BLEND_MISSING'; exit 2 }\n",
)
pr = pr.replace("Write-Output \"G1_FLAIL_R4_COPY_SHA_MISMATCH after copy $got\"; exit 2 }", "Write-Output \"G1_FLAIL_R5_COPY_SHA_MISMATCH after copy $got\"; exit 2 }")
# never copy from r4: the existing pre already copies only from r2. Keep it that way.
if "$R4\\work\\K2_006A01_greybox_g1_flail.blend\"" in pr and "Copy-Item -LiteralPath $src" in pr:
    # src is still $R2 - good. Just make sure no Copy-Item from $R4 work blend
    if re.search(r"Copy-Item[^\n]*\$R4\\work", pr):
        raise SystemExit("pre copies from r4 work")
pr = pr.replace(
    "$r3b2=Get-Sha256 \"$R3\\work\\K2_006A01_greybox_g1_flail.blend\"\n"
    "if ($r3b2 -ne $expR3blend) { Write-Output \"R3_BLEND_MUTATED_DURING_PRE $r3b2\"; exit 2 }\n",
    "$r3b2=Get-Sha256 \"$R3\\work\\K2_006A01_greybox_g1_flail.blend\"\n"
    "if ($r3b2 -ne $expR3blend) { Write-Output \"R3_BLEND_MUTATED_DURING_PRE $r3b2\"; exit 2 }\n"
    "$r4e2=Get-Sha256 \"$R4\\EXIT_G1_FLAIL_r4.json\"\n"
    "if ($r4e2 -ne $expR4exit) { Write-Output \"R4_EXIT_MUTATED_DURING_PRE $r4e2\"; exit 2 }\n"
    "$r4b2=Get-Sha256 \"$R4\\work\\K2_006A01_greybox_g1_flail.blend\"\n"
    "if ($r4b2 -ne $expR4blend) { Write-Output \"R4_BLEND_MUTATED_DURING_PRE $r4b2\"; exit 2 }\n",
)
pr = pr.replace(
    "$venv='C:\\Users\\Administrator\\k2_scn01\\mcp_pilot_r1\\_mcp\\venv'\n"
    "if (-not (Test-Path \"$venv\\Scripts\\mcp-for-blender.exe\")) { Write-Output 'VENV_MISSING'; exit 3 }\n"
    "& powershell -NoProfile -ExecutionPolicy Bypass -File \"$W\\_mcp\\start_host.ps1\"\n",
    "$venv='C:\\Users\\Administrator\\k2_scn01\\mcp_pilot_r1\\_mcp\\venv'\n"
    "if (-not (Test-Path \"$venv\\Scripts\\mcp-for-blender.exe\")) { Write-Output 'VENV_MISSING'; exit 3 }\n"
    "if (-not (Test-Path $blender524)) { Write-Output \"BLENDER_524_MISSING $blender524\"; exit 2 }\n"
    "if ($blender524 -like '*\\Blender Foundation\\Blender 5.2\\blender.exe') { Write-Output 'REFUSING_521_PATH'; exit 2 }\n"
    "$verOut = & $blender524 --version 2>&1 | Out-String\n"
    "if ($verOut -notmatch 'Blender 5\\.2\\.4') { Write-Output 'BLENDER_524_VERSION_FAIL'; exit 2 }\n"
    "Write-Output ('HOST_WILL_USE ' + $blender524 + ' ' + (($verOut -split \"`n\")[0]))\n"
    "& powershell -NoProfile -ExecutionPolicy Bypass -File \"$W\\_mcp\\start_host.ps1\"\n",
)
if "K2_006A01_greybox_g1_flail_r5" not in pr or "$R4=" not in pr:
    raise SystemExit("pre missing r5 W or R4 var")
if "Copy-Item -LiteralPath $src -Destination $ca -Force" not in pr:
    raise SystemExit("pre lost r2 copy")
write_bytes(DST / "pre.ps1", pr.encode("utf-8"))

# ---------- validate_exit.ps1 (UTF-8 BOM) ----------
va = read_text(SRC / "validate_exit.ps1")
va = va.replace(
    "# K2_006A01 G1_FLAIL_r4 EXIT machine gate. Save as UTF-8 WITH BOM so Windows PowerShell 5.1 can parse Chinese literals.\n"
    "# Rewrites EXIT_G1_FLAIL_r4.json to FAIL if any check fails. Never overwrite r3 EXIT_G1_FLAIL_r3.json, r2 EXIT_G1_FLAIL_r2.json or r1 EXIT_G1_FLAIL.json.\n"
    "# Never writes into greybox_g1 / greybox_g1_phys / r1 greybox_g1_flail / r2 greybox_g1_flail_r2 / r3 greybox_g1_flail_r3 or other old trees.\n",
    "# K2_006A01 G1_FLAIL_r5 EXIT machine gate. Save as UTF-8 WITH BOM so Windows PowerShell 5.1 can parse Chinese literals.\n"
    "# Rewrites EXIT_G1_FLAIL_r5.json to FAIL if any check fails. Never overwrite r4 EXIT_G1_FLAIL_r4.json, r3 EXIT_G1_FLAIL_r3.json, r2 EXIT_G1_FLAIL_r2.json or r1 EXIT_G1_FLAIL.json.\n"
    "# Never writes into greybox_g1 / greybox_g1_phys / r1 greybox_g1_flail / r2 greybox_g1_flail_r2 / r3 greybox_g1_flail_r3 / r4 greybox_g1_flail_r4 or other old trees.\n",
)
va = va.replace(
    "# script_sha256_before/after = 6fd0c55999ce09cf561c4f27699f5eab061b8d585af0b12a95144a26208ef97d (r4 W path only vs r3 2c46302d041c536066c5f85b607d79bb08bc87eb531c5d8f43f6a360f2020fbd; no -autoexit; timing unchanged).\n",
    f"# script_sha256_before/after = {G5_SHA} (r5 W path only vs r4 6fd0c55999ce09cf561c4f27699f5eab061b8d585af0b12a95144a26208ef97d; no -autoexit; timing unchanged).\n",
)
va = va.replace(
    "# mp4 9.0s±0.08 / 270 / 30fps / 800x1000; hits=0; camera not ORTHO; mother SHAs frozen; r3 FAIL EXIT/film, r2 film/EXIT and r1 FAIL EXIT frozen.\n",
    "# mp4 9.0s±0.08 / 270 / 30fps / 800x1000; hits=0; camera not ORTHO; mother SHAs frozen; r4 FAIL EXIT, r3 FAIL EXIT/film, r2 film/EXIT and r1 FAIL EXIT frozen. Host must be Blender 5.2.4.\n",
)
va = va.replace("$Root = 'C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r4'", "$Root = 'C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r5'")
va = va.replace("$Phase = 'G1_FLAIL_r4'", "$Phase = 'G1_FLAIL_r5'")
va = va.replace("$expScript='6fd0c55999ce09cf561c4f27699f5eab061b8d585af0b12a95144a26208ef97d'", f"$expScript='{G5_SHA}'")
va = va.replace(
    "$expR3val='94b901a2387f5111fd5eec25496e316f245dee301f238fa855b7c2d1974a5920'\n",
    "$expR3val='94b901a2387f5111fd5eec25496e316f245dee301f238fa855b7c2d1974a5920'\n"
    "$expR4exit='085c625445b778ab7fc7f712e9f326765284a941407f4f07de22a2987ed9ecf6'\n"
    "$expR4val='d39e448b8bad23fc49f3a29d7a6df5c4619d850d13b13178920176ec0651e05d'\n"
    "$expR4blend='d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2'\n",
)
va = va.replace(
    "$r3root='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r3'\n",
    "$r3root='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r3'\n"
    "$r4root='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r4'\n",
)
va = va.replace(
    "  '01a1d8f4-b7e5-7a20-a735-2dbf6d04e946'\n)",
    "  '01a1d8f4-b7e5-7a20-a735-2dbf6d04e946',\n"
    "  '01a1dd77-909c-7e80-86d5-d4fd4776feae'\n)",
)
va = va.replace(
    "    'C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r3\\',\n"
    "    'C:\\Users\\Administrator\\k2_scn01\\v3e_r9_build\\'",
    "    'C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r3\\',\n"
    "    'C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r4\\',\n"
    "    'C:\\Users\\Administrator\\k2_scn01\\v3e_r9_build\\'",
)
va = va.replace("([string]$j.stage -ne 'G1_FLAIL_r4')) { [void]$fails.Add(\"EXIT stage=$($j.stage) != G1_FLAIL_r4\") }", "([string]$j.stage -ne 'G1_FLAIL_r5')) { [void]$fails.Add(\"EXIT stage=$($j.stage) != G1_FLAIL_r5\") }")
va = va.replace(
    "Check-Frozen (Join-Path $r3root 'EXIT_G1_FLAIL_r3.validation.json') $expR3val 'r3 validation'\n",
    "Check-Frozen (Join-Path $r3root 'EXIT_G1_FLAIL_r3.validation.json') $expR3val 'r3 validation'\n"
    "Check-Frozen (Join-Path $r4root 'EXIT_G1_FLAIL_r4.json') $expR4exit 'r4 FAIL EXIT'\n"
    "Check-Frozen (Join-Path $r4root 'EXIT_G1_FLAIL_r4.validation.json') $expR4val 'r4 validation'\n"
    "Check-Frozen (Join-Path $r4root 'work\\K2_006A01_greybox_g1_flail.blend') $expR4blend 'r4 work blend'\n",
)
va = va.replace("# flail_bake persistence (r4 hard gate; r3 official FAIL was host crash during this check)", "# flail_bake persistence (r5 hard gate, same as r4; r4 official FAIL was 5.2.1 host crash during this check; do not disable this check)")

# Insert 5.2.4 verification after mother SHA checks, before $required
va_b = '''# Blender 5.2.4 host verification (cannot PASS if missing or not 5.2.4)
$expZip='bbd78f8931dc940444da4ff2983374930f9f5c092ae0e330588e9760bb9d967c'
$expectBlender='C:\\Users\\Administrator\\blender\\blender-5.2.4-windows-x64\\blender.exe'
$bvfile = Join-Path $Root 'qa\\blender_version.json'
if (-not (Test-Path -LiteralPath $bvfile)) { [void]$fails.Add('qa\\blender_version.json missing') }
else {
  try {
    $bvj = Get-Content $bvfile -Raw -Encoding UTF8 | ConvertFrom-Json
    $bp = [string]$bvj.path
    $bver = [string]$bvj.version
    $bzs = [string]$bvj.zip_sha256
    $bu = [string]$bvj.zip_url
    if ([string]::IsNullOrWhiteSpace($bp)) { [void]$fails.Add('blender_version.json missing path') }
    elseif ($bp -like '*\\Blender Foundation\\Blender 5.2\\blender.exe') { [void]$fails.Add("blender_version.json path is 5.2.1: $bp") }
    elseif ($bp -ne $expectBlender -and -not ($bp.StartsWith('C:\\Users\\Administrator\\blender\\blender-5.2.4-windows-x64\\', [System.StringComparison]::OrdinalIgnoreCase))) { [void]$fails.Add("blender_version.json path not 5.2.4 portable: $bp") }
    if ([string]::IsNullOrWhiteSpace($bver) -or ($bver -notmatch '5\\.2\\.4')) { [void]$fails.Add("blender_version.json version=$bver != 5.2.4") }
    if (([string]$bzs).ToLower() -ne $expZip) { [void]$fails.Add("blender_version.json zip_sha256=$bzs") }
    if ([string]::IsNullOrWhiteSpace($bu) -or ($bu -notmatch 'blender-5\\.2\\.4-windows-x64\\.zip')) { [void]$fails.Add("blender_version.json zip_url=$bu") }
    if ($bp -and (Test-Path -LiteralPath $bp)) {
      $verOut = & $bp --version 2>&1 | Out-String
      if ($verOut -notmatch 'Blender 5\\.2\\.4') { [void]$fails.Add("host --version not 5.2.4: $verOut") }
      else { [void]$checked.Add("blender --version 5.2.4 path=$bp") }
    } elseif ($bp) { [void]$fails.Add("blender path missing on disk: $bp") }
  } catch { [void]$fails.Add("blender_version.json unreadable: $_") }
}
$hr = Join-Path $Root '_mcp\\state\\host_ready.json'
if (Test-Path -LiteralPath $hr) {
  try {
    $hj = Get-Content $hr -Raw -Encoding UTF8 | ConvertFrom-Json
    $hv = [string]$hj.blender
    if ($hv -and ($hv -notmatch '5\\.2\\.4')) { [void]$fails.Add("host_ready bpy version=$hv != 5.2.4") }
    elseif ($hv) { [void]$checked.Add("host_ready bpy=$hv") }
  } catch { [void]$fails.Add("host_ready.json unreadable: $_") }
}

'''
needle_req = "$required = @("
if needle_req not in va:
    raise SystemExit("validate $required needle missing")
va = va.replace(needle_req, va_b + needle_req, 1)

if "$Phase = 'G1_FLAIL_r4'" in va or "!= G1_FLAIL_r4" in va or "greybox_g1_flail_r4'" in va and "$Root = " in va:
    # allow frozen r4 names; only fail if current stage/root still r4
    if "$Phase = 'G1_FLAIL_r5'" not in va or "$Root = 'C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r5'" not in va:
        raise SystemExit("validate current Root/Phase not r5")
if "$Phase = 'G1_FLAIL_r4'" in va or "stage=$($j.stage) != G1_FLAIL_r4" in va:
    raise SystemExit("validate current stage still r4")
if "085c6254" not in va or "5.2.4" not in va or R4_SESS not in va:
    raise SystemExit("validate missing r4 freeze or 5.2.4 or r4 session")
if "persistent_disk_cache_verification_completed" not in va or "saved_work_reopen_verified" not in va:
    raise SystemExit("validate lost flail_bake gates")
# keep G5 thresholds
for tok in ["wall_clock_sec", "-autoexit", "9.0", "270", "800", "1000"]:
    if tok not in va:
        raise SystemExit(f"validate lost token {tok}")
write_bytes(DST / "validate_exit.ps1", b"\xef\xbb\xbf" + va.encode("utf-8"))

# ---------- prompt ----------
pt = read_text(SRC / "prompt_G1_FLAIL_r4.txt")
pt = pt.replace("K2_006A01_greybox_g1_flail_r4", "K2_006A01_greybox_g1_flail_r5")
pt = pt.replace("G1_FLAIL_r4", "G1_FLAIL_r5")
pt = pt.replace("k2_g1_flail_r4", "k2_g1_flail_r5")
pt = pt.replace("只改本 r4 树", "只改本 r5 树")
pt = pt.replace("只打开本 r4 工作复制件", "只打开本 r5 工作复制件")
pt = pt.replace("脚本只把工作目录改到本 r4 工程", "脚本只把工作目录改到本 r5 工程")
pt = pt.replace(
    "尤其禁止续 r3 会话 01a1d8f4-b7e5-7a20-a735-2dbf6d04e946，禁止续 r2 会话 01a1d5f0-f940-7b82-bba3-521837043812，也禁止续 r1 会话 01a1d58c-2245-7892-9d0c-7973c65159f5。",
    "尤其禁止续 r4 会话 01a1dd77-909c-7e80-86d5-d4fd4776feae，禁止续 r3 会话 01a1d8f4-b7e5-7a20-a735-2dbf6d04e946，禁止续 r2 会话 01a1d5f0-f940-7b82-bba3-521837043812，也禁止续 r1 会话 01a1d58c-2245-7892-9d0c-7973c65159f5。",
)
old_hao = "浩洋 2026-11-15 12:15 Asia/Shanghai 批开 r4。改点仍是 2026-11-14 15:18（照办，不扩范围，不改 CONFIG）：①铁链要从手里抡出，不要像从头上长出来；②铁球实际撞到的家具也要打碎。r3 已官方 FAIL（保存后做持久化检查时宿主崩溃，EXIT d84d8054…、成片 d192e3b1… 不得当 PASS，也禁止覆写）。起点必须用已核 r2 工作副本 d0c04294…（r2 成片 493ded7d…、EXIT e96af016…）。本轮只改上述两点，保留 r2 链球物理、相机、已批动线和授权墙碎裂。"
new_hao = "BRIEF 记载浩洋 2026-11-15 14:21 Asia/Shanghai：「更新一下blender版本再试试？」。改点仍是 2026-11-14 15:18（照办，不扩范围，不改 CONFIG）：①铁链要从手里抡出，不要像从头上长出来；②铁球实际撞到的家具也要打碎。r4 已官方 FAIL（宿主 5.2.1 在 point_cache.use_disk_cache=True 时 EXCEPTION_ACCESS_VIOLATION，保存未执行，EXIT 085c6254… 不得当 PASS，也禁止覆写）。r3 已官方 FAIL（EXIT d84d8054…、成片 d192e3b1… 不得当 PASS，也禁止覆写）。起点必须用已核 r2 工作副本 d0c04294…（r2 成片 493ded7d…、EXIT e96af016…），不要用 r4 目录或 r3 工作副本 c92de9ee…。本轮先核官方 5.2.4 便携版再改上述两点，保留 r2 链球物理、相机、已批动线和授权墙碎裂。不得关持久化检查，不得回退 5.2.1。"
if old_hao not in pt:
    raise SystemExit("prompt haoyang paragraph not found")
pt = pt.replace(old_hao, new_hao)
r4_para = (
    "- r4 目录 C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r4（只读，禁止写入）：FAIL EXIT_G1_FLAIL_r4.json 必须保持 085c625445b778ab7fc7f712e9f326765284a941407f4f07de22a2987ed9ecf6；工作副本仍为 r2 原件 d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2。不要用 r4 目录作本轮起点，不要回写 r4 树。不得续 r4 会话 01a1dd77-909c-7e80-86d5-d4fd4776feae。\n"
)
anchor = "- r3 目录 C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r3（只读，禁止写入）："
if anchor not in pt:
    raise SystemExit("prompt r3 anchor missing after path replace")
pt = pt.replace(anchor, r4_para + anchor)
pt = pt.replace("不要覆盖旧 r3 / r2 / G1_PHYS 成片，不要写入 r3 / r2 / r1 树。", "不要覆盖旧 r4 / r3 / r2 / G1_PHYS 成片，不要写入 r4 / r3 / r2 / r1 树。")
pt = pt.replace(
    f"均应等于已放好脚本的 SHA {OLD_G5}；相对 r3 脚本 2c46302d041c536066c5f85b607d79bb08bc87eb531c5d8f43f6a360f2020fbd 只改了 W 路径到 r4，计时/门槛未改",
    f"均应等于已放好脚本的 SHA {G5_SHA}；相对 r4 脚本 {OLD_G5} 只改了 W 路径到 r5，计时/门槛未改",
)
# If the previous replace already turned "到 r4" into something else due to earlier? The G5 sentence had "到 r4" as words, not path. After only path/phase replace it should still say 到 r4 unless I already replaced "到 r5" via another rule. I replaced "脚本只把工作目录改到本 r4 工程" but not this one yet. After G5_SHA replace above it becomes 到 r5.
pt = pt.replace(
    "Blender 是 5.2：C:\\Program Files\\Blender Foundation\\Blender 5.2\\blender.exe。需要命令行跑 Blender 时用 --background --factory-startup 并写日志到 W\\logs。",
    "Blender 必须是官方 5.2.4 便携版：C:\\Users\\Administrator\\blender\\blender-5.2.4-windows-x64\\blender.exe（--version 与 bpy.app.version_string 均须为 5.2.4）。现装 C:\\Program Files\\Blender Foundation\\Blender 5.2\\（5.2.1）本轮禁用，不得覆盖、卸载或用它起宿主，不得回退 5.2.1。qa\\blender_version.json 已由 setup 写好（path、version、zip_sha256、zip_url），不要改成 5.2.1。需要命令行跑 Blender 时必须用上述 5.2.4 的 blender.exe，加 --background --factory-startup，并写日志到 W\\logs。",
)
pt = pt.replace(
    "G1_FLAIL r3（01a1d8f4-b7e5-7a20-a735-2dbf6d04e946）的 session。",
    "G1_FLAIL r3（01a1d8f4-b7e5-7a20-a735-2dbf6d04e946）、G1_FLAIL r4（01a1dd77-909c-7e80-86d5-d4fd4776feae）的 session。",
)
pt = pt.replace("不要去改 r3 / r2 / r1 EXIT。", "不要去改 r4 / r3 / r2 / r1 EXIT。")
pt = pt.replace("只在 r5 树内）。不要自己另写一套校验去覆盖官方结果，不要去改 r4 / r3 / r2 / r1 EXIT。注意：runner finally 里会再跑一次同一校验器并覆写 EXIT_G1_FLAIL_r5.validation.json", "只在 r5 树内）。不要自己另写一套校验去覆盖官方结果，不要去改 r4 / r3 / r2 / r1 EXIT。注意：runner finally 里会再跑一次同一校验器并覆写 EXIT_G1_FLAIL_r5.validation.json")
# The previous two may overlap; that's ok if already replaced.
if "Program Files\\Blender Foundation\\Blender 5.2\\blender.exe" in pt and "本轮禁用" not in pt:
    raise SystemExit("prompt still uses 5.2.1 as host")
if R4_SESS not in pt or "blender-5.2.4-windows-x64\\blender.exe" not in pt:
    raise SystemExit("prompt missing r4 session ban or 5.2.4 path")
if "K2_006A01_greybox_g1_flail_r5" not in pt:
    raise SystemExit("prompt missing r5 W")
# r4 tree path must still appear as frozen
if "K2_006A01_greybox_g1_flail_r4（只读" not in pt and "K2_006A01_greybox_g1_flail_r4" not in pt:
    raise SystemExit("prompt lost r4 readonly path")
write_bytes(DST / "prompt_G1_FLAIL_r5.txt", pt.encode("utf-8"))

# SHA256SUMS
entries = [
    "AGENTS.md","BRIEF.md","K2.md","TASK.md",
    "check_header.ps1","launch.ps1","launch_if_free.ps1",
    "mcp_bg_host.py","mcp_blender.cmd","post.ps1","pre.ps1",
    "prompt_G1_FLAIL_r5.txt","run_codex_g1_flail_r5.ps1","run_live_playback.py",
    "setup_g1_flail_r5.ps1","start_host.ps1","stop_host.ps1","validate_exit.ps1","wait_header.ps1",
]
lines = []
for name in entries:
    p = DST / name
    if not p.exists():
        raise SystemExit(f"missing {name}")
    lines.append(f"{sha256(p)}  {name}")
write_bytes(DST / "SHA256SUMS.txt", ("\n".join(lines) + "\n").encode("utf-8"))

# final checks
assert sha256(DST / "BRIEF.md") == EXP_BRIEF
assert sha256(DST / "TASK.md") == EXP_TASK
assert sha256(DST / "AGENTS.md") == EXP_AGENTS
assert sha256(DST / "K2.md") == EXP_K2
assert sha256(DST / "mcp_bg_host.py") == EXP_MCP_PY
assert sha256(DST / "mcp_blender.cmd") == EXP_MCP_CMD
valb = (DST / "validate_exit.ps1").read_bytes()
assert valb.startswith(b"\xef\xbb\xbf"), "validate missing BOM"
assert b"\r" not in valb, "validate has CR"
assert b"5.2.4" in valb
assert BRIEF_SRC.read_bytes() == (DST / "BRIEF.md").read_bytes()
assert TASK_SRC.read_bytes() == (DST / "TASK.md").read_bytes()
print("PACK_OK")
for line in lines:
    print(line)
