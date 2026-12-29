#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate K2_006A01 G1_FLAIL_r2 dispatch pack from r1 pack, with careful replacements."""
from pathlib import Path
import hashlib, shutil, re, sys

SRC = Path('/workspace/tasks/K2_006A01/_pc_stage_g1_flail')
DST = Path('/workspace/tasks/K2_006A01/_pc_stage_g1_flail_r2')
W_OLD = r'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail'
W_NEW = r'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2'
STAGE_OLD = r'C:\Users\Administrator\k2_replica\_g1_flail_stage'
STAGE_NEW = r'C:\Users\Administrator\k2_replica\_g1_flail_r2_stage'
EXP_BRIEF = 'ecbb5f78a366fc7d5f98764864aab89fa259e43f361adadf7a75060cff505f71'
EXP_TASK = '4b09963bc993bbf7486af188ab59127cacd88f41ea20fe67af25227d3a3048df'
EXP_AGENTS = '0b557dc3de500a39318b863997141d89a509b2423734806f58363bfa5723acfc'
EXP_K2 = '6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505'
EXP_R1_EXIT = '24b4ae88e1277a0ee8250a9a86a36d168ddf00f2cad51b7dd8bbe46e40857c9d'
EXP_R1_VAL = 'b5515af803fb53ed71ccc349c867c955c3d370044ee55f102a88975c537a0998'
EXP_R1_STATUS = '8618c0663c93e9908ffcaaf1fb3642fa61abbbb9c94801e10dd684289108fd3e'
EXP_R1_BAK = 'c7b64ef289fa8b13eee40126918de2cf1d9c5b79a72eee46ab3808e293ee5f00'
R1_SESSION = '01a1d58c-2245-7892-9d0c-7973c65159f5'
OLD_SCRIPT = 'cae685f74a1a965a6912957cd1880d737dce6b4423962c23895263cc5feb098f'

def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()

def crlf(s: str) -> str:
    return s.replace('\r\n', '\n').replace('\n', '\r\n')

def write_ps1(path: Path, text: str, bom: bool = True) -> None:
    text = crlf(text)
    if not text.endswith('\r\n'):
        text += '\r\n'
    data = text.encode('utf-8')
    if bom:
        data = b'\xef\xbb\xbf' + data
    path.write_bytes(data)

def write_utf8_lf(path: Path, text: str) -> None:
    text = text.replace('\r\n', '\n')
    if not text.endswith('\n'):
        text += '\n'
    path.write_bytes(text.encode('utf-8'))

def write_bytes_exact(path: Path, src: Path) -> None:
    path.write_bytes(src.read_bytes())

if DST.exists():
    shutil.rmtree(DST)
DST.mkdir(parents=True)

# --- exact copies (byte identical, keep locked SHAs) ---
for name in ['AGENTS.md', 'K2.md', 'mcp_bg_host.py', 'mcp_blender.cmd']:
    write_bytes_exact(DST / name, SRC / name)

# BRIEF / TASK from current box (already SHA-locked)
brief_src = Path('/workspace/tasks/K2_006A01/BRIEF_G1_FLAIL_r2.md')
task_src = Path('/workspace/tasks/K2_006A01/TASK.md')
write_bytes_exact(DST / 'BRIEF.md', brief_src)
write_bytes_exact(DST / 'TASK.md', task_src)
assert sha256(DST / 'BRIEF.md') == EXP_BRIEF, sha256(DST / 'BRIEF.md')
assert sha256(DST / 'TASK.md') == EXP_TASK, sha256(DST / 'TASK.md')
assert sha256(DST / 'AGENTS.md') == EXP_AGENTS
assert sha256(DST / 'K2.md') == EXP_K2

# --- playback: only change W path ---
pb = (SRC / 'run_live_playback.py').read_bytes()
# keep LF, no BOM
pb_txt = pb.decode('utf-8')
assert pb_txt.count(W_OLD) == 1, pb_txt.count(W_OLD)
# ensure we don't accidentally change blend filename mentions that use relative paths only
pb2 = pb_txt.replace(W_OLD, W_NEW)
m = re.search(r'CMD\s*=\s*\[(.*?)\]', pb2, re.S)
assert m, 'CMD list missing'
assert '-autoexit' not in m.group(1), 'CMD has -autoexit'
# timing constants must stay
assert 'DURATION = 9.0' in pb2
assert 'TIMEOUT_AFTER_WALL = 60.0' in pb2
assert 'FRAME_COUNT' in pb2
write_utf8_lf(DST / 'run_live_playback.py', pb2)
# write_utf8_lf may add newline — compare
script_sha = sha256(DST / 'run_live_playback.py')
print('G5_SCRIPT_SHA', script_sha)
# confirm only intended change (ignore trailing newline normalization)
old_norm = pb_txt.replace('\r\n','\n')
if not old_norm.endswith('\n'):
    old_norm += '\n'
new_norm = (DST / 'run_live_playback.py').read_text(encoding='utf-8')
# reconstruct expected
expected = old_norm.replace(W_OLD, W_NEW)
assert new_norm == expected, 'playback differs by more than W path'
print('playback delta is only W path; no -autoexit; DURATION/timeout unchanged')

# --- helper for simple ps1 path/phase adaptations ---
def adapt_simple(name: str, extra=None, dest_name=None) -> str:
    t = (SRC / name).read_text(encoding='utf-8-sig')
    t = t.replace(W_OLD, W_NEW)
    t = t.replace(STAGE_OLD, STAGE_NEW)
    t = t.replace('HEADER_G1_FLAIL', 'HEADER_G1_FLAIL_r2')
    t = t.replace('prompt_G1_FLAIL.txt', 'prompt_G1_FLAIL_r2.txt')
    t = t.replace('run_codex_g1_flail.ps1', 'run_codex_g1_flail_r2.ps1')
    t = t.replace('setup_g1_flail.ps1', 'setup_g1_flail_r2.ps1')
    t = t.replace("'-Phase','G1_FLAIL'", "'-Phase','G1_FLAIL_r2'")
    t = t.replace("'-Hop','1'", "'-Hop','2'")
    t = t.replace('[int]$Hop = 1', '[int]$Hop = 2')
    t = t.replace("task='K2_006A01 greybox G1_FLAIL'", "task='K2_006A01 greybox G1_FLAIL_r2'")
    t = t.replace('SESSION_G1_FLAIL', 'SESSION_G1_FLAIL_r2')  # may already be SESSION_{Phase}
    if extra:
        for a, b in extra:
            t = t.replace(a, b)
    out = dest_name or name
    write_ps1(DST / out, t, bom=True)
    return t

# short scripts
adapt_simple('check_header.ps1', extra=[
    ('# Detached launch of the G1_FLAIL runner', '# Detached launch of the G1_FLAIL_r2 runner'),
    ("Write-Output '=== HEADER_G1_FLAIL_r2 ==='", "Write-Output '=== HEADER_G1_FLAIL_r2 ==='"),  # already replaced
])
adapt_simple('launch.ps1', extra=[
    ('# Detached launch of the G1_FLAIL runner (Start-Process, hidden). Do not use WMI.',
     '# Detached launch of the G1_FLAIL_r2 runner (Start-Process, hidden). Do not use WMI.'),
])
adapt_simple('launch_if_free.ps1')
adapt_simple('post.ps1')
adapt_simple('start_host.ps1', extra=[
    ('# Start background Blender MCP host on the G1_FLAIL work copy only. Loopback 127.0.0.1:9876.',
     '# Start background Blender MCP host on the G1_FLAIL_r2 work copy only. Loopback 127.0.0.1:9876. New host; do not reuse r1 PID 38808.'),
])
adapt_simple('stop_host.ps1')
adapt_simple('wait_header.ps1', extra=[
    ("Write-Output '=== HEADER_G1_FLAIL_r2 ==='", "Write-Output '=== HEADER_G1_FLAIL_r2 ==='"),
    ("Write-Output 'WAIT_HEADER_OK'", "Write-Output 'WAIT_HEADER_OK'"),
])

# --- pre.ps1: path change + r1 freeze + never copy from r1 ---
pre = (SRC / 'pre.ps1').read_text(encoding='utf-8-sig')
pre = pre.replace(W_OLD, W_NEW)
pre = pre.replace(
    '# Runner PreScript: copy accepted G1_PHYS work copy into G1_FLAIL dir (never write old G1/G1_PHYS/G2/G2_PHYS/G3 trees), verify SHA, start loopback MCP host.',
    '# Runner PreScript (G1_FLAIL_r2): copy accepted G1_PHYS work copy into NEW r2 dir (never write old G1/G1_PHYS/G2/G2_PHYS/G3 trees, never write r1 K2_006A01_greybox_g1_flail). Verify SHA, start a NEW loopback MCP host. Do not copy or run r1 draft scripts.'
)
# insert r1 freeze after mother sha check, before copy
needle = 'if ($ma -ne $expA -or $mm -ne $expM) { Write-Output "MOTHER_SHA_MISMATCH a=$ma m=$mm"; exit 2 }\r\n'
# after read_text, newlines are \n
needle = 'if ($ma -ne $expA -or $mm -ne $expM) { Write-Output "MOTHER_SHA_MISMATCH a=$ma m=$mm"; exit 2 }\n'
insert = needle + (
    "$R1='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail'\n"
    "$expR1exit='24b4ae88e1277a0ee8250a9a86a36d168ddf00f2cad51b7dd8bbe46e40857c9d'\n"
    "if ($W -eq $R1) { Write-Output 'PRE_REFUSING_R1_W'; exit 2 }\n"
    "if (Test-Path \"$R1\\RUNNING.lock\") { Write-Output 'R1_LOCK_EXISTS_NOT_TOUCHING'; exit 2 }\n"
    "if (Test-Path \"$R1\\EXIT_G1_FLAIL.json\") {\n"
    "  $r1e=Get-Sha256 \"$R1\\EXIT_G1_FLAIL.json\"\n"
    "  if ($r1e -ne $expR1exit) { Write-Output \"R1_EXIT_MUTATED_BEFORE_PRE $r1e\"; exit 2 }\n"
    "  Write-Output \"R1_EXIT_FROZEN_OK $r1e\"\n"
    "} else { Write-Output 'R1_EXIT_MISSING'; exit 2 }\n"
)
if needle not in pre:
    raise SystemExit('pre needle1 not found')
pre = pre.replace(needle, insert, 1)
# after C18 / before starting host, re-check r1 EXIT
needle2 = "Write-Output \"MOTHER_OK G1_PHYS_COPY_OK copy=$got2\"\n"
insert2 = needle2 + (
    "$r1e2=Get-Sha256 \"$R1\\EXIT_G1_FLAIL.json\"\n"
    "if ($r1e2 -ne $expR1exit) { Write-Output \"R1_EXIT_MUTATED_DURING_PRE $r1e2\"; exit 2 }\n"
    "$srcAfter3=Get-Sha256 $src\n"
    "if ($srcAfter3 -ne $expSrc) { Write-Output \"G1_PHYS_SRC_MUTATED_END_PRE $srcAfter3\"; exit 2 }\n"
)
if needle2 not in pre:
    raise SystemExit('pre needle2 not found')
pre = pre.replace(needle2, insert2, 1)
write_ps1(DST / 'pre.ps1', pre, bom=True)

# --- runner ---
rn = (SRC / 'run_codex_g1_flail.ps1').read_text(encoding='utf-8-sig')
rn = rn.replace(W_OLD, W_NEW)
rn = rn.replace('[int]$Hop = 1', '[int]$Hop = 2')
rn = rn.replace("task='K2_006A01 greybox G1_FLAIL'", "task='K2_006A01 greybox G1_FLAIL_r2'")
rn = rn.replace(
    'K2_006A01 greybox G1_FLAIL runner (derived from G3_PHYS runner; original untouched).',
    'K2_006A01 greybox G1_FLAIL_r2 runner (derived from G1_FLAIL r1 runner; r1 tree and EXIT untouched). New session only, hop=2, do not resume r1 01a1d58c-2245-7892-9d0c-7973c65159f5.'
)
# header already says NEW SESSION
write_ps1(DST / 'run_codex_g1_flail_r2.ps1', rn, bom=True)

# --- validate ---
va = (SRC / 'validate_exit.ps1').read_text(encoding='utf-8-sig')
va = va.replace(W_OLD, W_NEW)
va = va.replace('# K2_006A01 G1_FLAIL EXIT machine gate.', '# K2_006A01 G1_FLAIL_r2 EXIT machine gate. Save as UTF-8 WITH BOM so Windows PowerShell 5.1 can parse Chinese literals (r1 second validate failed without BOM).')
va = va.replace('# Rewrites EXIT_G1_FLAIL.json to FAIL if any check fails.', '# Rewrites EXIT_G1_FLAIL_r2.json to FAIL if any check fails. Never overwrite r1 EXIT_G1_FLAIL.json.')
va = va.replace('# Never writes into greybox_g1 / greybox_g1_phys or other old trees.', '# Never writes into greybox_g1 / greybox_g1_phys / r1 greybox_g1_flail or other old trees.')
va = va.replace(
    'script_sha256_before/after = cae685f74a1a965a6912957cd1880d737dce6b4423962c23895263cc5feb098f.',
    f'script_sha256_before/after = {script_sha} (r2 W path only vs r1 {OLD_SCRIPT}; no -autoexit; timing unchanged).'
)
va = va.replace("if (-not $Phase) { $Phase = 'G1_FLAIL' }", "if (-not $Phase) { $Phase = 'G1_FLAIL_r2' }")
va = va.replace("([string]$j.stage -ne 'G1_FLAIL')", "([string]$j.stage -ne 'G1_FLAIL_r2')")
va = va.replace('!= G1_FLAIL"', '!= G1_FLAIL_r2"')
va = va.replace(
    f"$expScript='{OLD_SCRIPT}'",
    f"$expScript='{script_sha}'"
)
old_sess = """$forbidSessions = @(
  'unknown',
  '01a1cd90-ea40-7052-940b-faa91d4be9e1',
  '01a1d427-6b87-7762-8011-300dd92734bc',
  '01a1d495-2825-7cf1-bef7-dd49dc2db98a',
  '01a1d4f8-7005-7180-9965-20a2f116f3bb',
  '01a1d55e-799e-7fb1-9148-0449626d62df',
  '01a1d0ab-be05-71d3-bc79-b0525fc38f0d'
)"""
new_sess = """$forbidSessions = @(
  'unknown',
  '01a1cd90-ea40-7052-940b-faa91d4be9e1',
  '01a1d427-6b87-7762-8011-300dd92734bc',
  '01a1d495-2825-7cf1-bef7-dd49dc2db98a',
  '01a1d4f8-7005-7180-9965-20a2f116f3bb',
  '01a1d55e-799e-7fb1-9148-0449626d62df',
  '01a1d0ab-be05-71d3-bc79-b0525fc38f0d',
  '01a1d58c-2245-7892-9d0c-7973c65159f5'
)"""
if old_sess not in va:
    raise SystemExit('forbidSessions block not found')
va = va.replace(old_sess, new_sess)
old_forb = """  $forbidden = @(
    'C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1\\',
    'C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_phys\\',
    'C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g2\\',
    'C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g2_phys\\',
    'C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g3\\',
    'C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g3_phys\\',
    'C:\\Users\\Administrator\\k2_scn01\\v3e_r9_build\\'
  )"""
new_forb = """  $forbidden = @(
    'C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1\\',
    'C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_phys\\',
    'C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g2\\',
    'C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g2_phys\\',
    'C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g3\\',
    'C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g3_phys\\',
    'C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail\\',
    'C:\\Users\\Administrator\\k2_scn01\\v3e_r9_build\\'
  )"""
# trailing slash on r1 path so r2 W (...flail_r2\) is not a prefix match
if old_forb not in va:
    raise SystemExit('forbidden paths block not found:\n' + va[va.find('$forbidden'):va.find('$forbidden')+800])
va = va.replace(old_forb, new_forb)
# add r1 freeze constants after expScriptAfter
old_exp_after = "$expScriptAfter=$expScript\n$M="
new_exp_after = (
    "$expScriptAfter=$expScript\n"
    f"$expR1exit='{EXP_R1_EXIT}'\n"
    f"$expR1val='{EXP_R1_VAL}'\n"
    f"$expR1status='{EXP_R1_STATUS}'\n"
    f"$expR1bak='{EXP_R1_BAK}'\n"
    "$r1root='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail'\n"
    "$M="
)
if old_exp_after not in va:
    raise SystemExit('expScriptAfter block not found')
va = va.replace(old_exp_after, new_exp_after)
# frozen checks
old_chk = "Check-Frozen (Join-Path $g1proot 'qa\\camera_vs_ref.json') $expG1Pcam 'G1_PHYS camera_vs_ref'\n"
new_chk = old_chk + (
    "Check-Frozen (Join-Path $r1root 'EXIT_G1_FLAIL.json') $expR1exit 'r1 FAIL EXIT'\n"
    "Check-Frozen (Join-Path $r1root 'EXIT_G1_FLAIL.validation.json') $expR1val 'r1 validation'\n"
    "Check-Frozen (Join-Path $r1root 'STATUS.md') $expR1status 'r1 STATUS'\n"
    "Check-Frozen (Join-Path $r1root 'EXIT_G1_FLAIL.json.bak_20261113_234157') $expR1bak 'r1 EXIT bak'\n"
)
if old_chk not in va:
    raise SystemExit('Check-Frozen camera not found')
va = va.replace(old_chk, new_chk)
old_valpath = "$valPath = Join-Path $Root 'EXIT_G1_FLAIL.validation.json'\n"
new_valpath = '$valPath = Join-Path $Root ("EXIT_{0}.validation.json" -f $Phase)\n'
if old_valpath not in va:
    # maybe already changed by G1_FLAIL replace? we didn't replace that string globally
    raise SystemExit('valPath not found: ' + repr(va[va.find('valPath')-20:va.find('valPath')+80] if 'valPath' in va else 'no valPath'))
va = va.replace(old_valpath, new_valpath)
write_ps1(DST / 'validate_exit.ps1', va, bom=True)

# --- setup ---
su = (SRC / 'setup_g1_flail.ps1').read_text(encoding='utf-8-sig')
su = su.replace(W_OLD, W_NEW)
su = su.replace(STAGE_OLD, STAGE_NEW)
su = su.replace('run_codex_g1_flail.ps1', 'run_codex_g1_flail_r2.ps1')
su = su.replace('setup_g1_flail.ps1', 'setup_g1_flail_r2.ps1')  # comments only maybe
su = su.replace('prompt_G1_FLAIL.txt', 'prompt_G1_FLAIL_r2.txt')
su = su.replace("'$expBrief='4c48ed043ec027e88d6c390fafd7916cef475e6322f0563e4c6f69c63b9f7b14'", '')  # placeholder
su = su.replace("$expBrief='4c48ed043ec027e88d6c390fafd7916cef475e6322f0563e4c6f69c63b9f7b14'", f"$expBrief='{EXP_BRIEF}'")
su = su.replace("$expTask='644e793dc8ecd2ed9e51e3e08c643c3adf9a91a074c904b3131b85b9db9885d6'", f"$expTask='{EXP_TASK}'")
su = su.replace(f"$expScript='{OLD_SCRIPT}'", f"$expScript='{script_sha}'")
su = su.replace(
    '# Install G1_FLAIL tree from _g1_flail_stage + verified refs. Does not start Blender or copy the work blend (pre.ps1 does that).',
    '# Install G1_FLAIL_r2 tree from _g1_flail_r2_stage + verified refs. Does not start Blender or copy the work blend (pre.ps1 does that). Never writes r1 K2_006A01_greybox_g1_flail or greybox_g1_phys.'
)
su = su.replace(
    '# Must not write into greybox_g1 / greybox_g1_phys / greybox_g2 / greybox_g2_phys / greybox_g3 / greybox_g3_phys / stitch trees.',
    '# Must not write into greybox_g1 / greybox_g1_phys / greybox_g2 / greybox_g2_phys / greybox_g3 / greybox_g3_phys / r1 greybox_g1_flail / stitch trees.'
)
su = su.replace(
    'if ((Test-Path "$W\\work\\K2_006A01_greybox_g1_flail.blend") -or (Test-Path "$W\\EXIT_G1_FLAIL.json")) {',
    'if ((Test-Path "$W\\work\\K2_006A01_greybox_g1_flail.blend") -or (Test-Path "$W\\EXIT_G1_FLAIL_r2.json") -or (Test-Path "$W\\EXIT_G1_FLAIL.json")) {'
)
# insert r1 freeze after mother OK, and refuse if W==R1
needle = 'Write-Output "MOTHER_OK a=$ma m=$mm"\n'
# after read, $ma is expanded? No, it's the source text with $ma
if needle not in su:
    # try exact from file
    raise SystemExit('setup MOTHER_OK not found')
insert = needle + (
    "$R1='C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail'\n"
    f"$expR1exit='{EXP_R1_EXIT}'\n"
    f"$expR1val='{EXP_R1_VAL}'\n"
    f"$expR1status='{EXP_R1_STATUS}'\n"
    f"$expR1bak='{EXP_R1_BAK}'\n"
    "if ($W -eq $R1) { Write-Output 'SETUP_REFUSING_R1_W'; exit 2 }\n"
    "if (Test-Path \"$R1\\RUNNING.lock\") { Write-Output 'R1_LOCK_EXISTS'; exit 2 }\n"
    "foreach ($row in @(\n"
    "  @(\"$R1\\EXIT_G1_FLAIL.json\",$expR1exit,'R1_EXIT'),\n"
    "  @(\"$R1\\EXIT_G1_FLAIL.validation.json\",$expR1val,'R1_VAL'),\n"
    "  @(\"$R1\\STATUS.md\",$expR1status,'R1_STATUS'),\n"
    "  @(\"$R1\\EXIT_G1_FLAIL.json.bak_20261113_234157\",$expR1bak,'R1_EXIT_BAK')\n"
    ")) {\n"
    "  $fp=$row[0]; $ex=$row[1]; $lb=$row[2]\n"
    "  if (-not (Test-Path $fp)) { Write-Output \"$lb`_MISSING $fp\"; exit 2 }\n"
    "  $s=Get-Sha256 $fp\n"
    "  if ($s -ne $ex) { Write-Output \"$lb`_SHA_MISMATCH $s\"; exit 2 }\n"
    "  Write-Output \"$lb`_OK $s\"\n"
    "}\n"
)
su = su.replace(needle, insert, 1)
# at end, re-verify r1 and parse-check validate
end_ok = "Write-Output 'SETUP_OK'\n"
if end_ok not in su and "Write-Output 'SETUP_OK'" in su:
    end_ok = [l for l in ['Write-Output \'SETUP_OK\'\n', 'Write-Output \'SETUP_OK\'\r\n'] if l in su][0] if False else "Write-Output 'SETUP_OK'\n"
end_insert = (
    "# Re-confirm r1 FAIL EXIT / G1_PHYS untouched after pack install\n"
    "$r1now=Get-Sha256 \"$R1\\EXIT_G1_FLAIL.json\"\n"
    "if ($r1now -ne $expR1exit) { Write-Output \"R1_EXIT_MUTATED_DURING_SETUP $r1now\"; exit 2 }\n"
    "$srcNow2=Get-Sha256 \"$G1P\\work\\K2_006A01_greybox_g1_phys.blend\"\n"
    "if ($srcNow2 -ne $expSrc) { Write-Output \"G1_PHYS_BLEND_MUTATED_END $srcNow2\"; exit 2 }\n"
    "# Parser check: validate_exit.ps1 must be UTF-8 BOM so PS 5.1 accepts Chinese literals\n"
    "$valFile=\"$W\\_runner\\validate_exit.ps1\"\n"
    "$bom = Get-Content -LiteralPath $valFile -Encoding Byte -TotalCount 3\n"
    "if (-not ($bom.Length -ge 3 -and $bom[0] -eq 0xEF -and $bom[1] -eq 0xBB -and $bom[2] -eq 0xBF)) { Write-Output 'VALIDATE_MISSING_UTF8_BOM'; exit 2 }\n"
    "$tok=$null; $err=$null\n"
    "[void][System.Management.Automation.Language.Parser]::ParseFile($valFile, [ref]$tok, [ref]$err)\n"
    "if ($err -and $err.Count -gt 0) { Write-Output ('VALIDATE_PARSE_FAIL ' + ($err | ForEach-Object { $_.ToString() } | Select-Object -First 5)); exit 2 }\n"
    "Write-Output 'VALIDATE_PARSE_OK UTF8_BOM'\n"
    "Write-Output 'SETUP_OK'\n"
)
if "Write-Output 'SETUP_OK'\n" not in su:
    raise SystemExit('SETUP_OK not found in setup')
# only replace the last occurrence
idx = su.rfind("Write-Output 'SETUP_OK'\n")
su = su[:idx] + end_insert
# add G5 script sha print already exists
write_ps1(DST / 'setup_g1_flail_r2.ps1', su, bom=True)

# --- prompt ---
prompt = f'''你是公司 PC 上的 Codex，只执行 K2_006A01 灰模 G1_FLAIL_r2（0–9s，S01–S03，单头链球甩击修订第二轮）。只读 BRIEF.md、_rules/AGENTS.md 第6节、_rules/K2.md，以及 BRIEF 写明的流程 skill 口径（codex-dispatch、blender-greybox-delivery）。不要读 TASK 历史。不要等/sleep 轮询；本会话做完本阶段。hop=2。全新会话，不要 resume 任何旧会话，尤其禁止续 r1 会话 01a1d58c-2245-7892-9d0c-7973c65159f5。

工作目录 W = C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r2
工作文件只有 W\\work\\K2_006A01_greybox_g1_flail.blend（runner pre 已从已核 G1_PHYS 工作复制件重拷，含 work\\assets\\C18\\；起始 sha256 必须是 3ad2ac9b571f0cf181189b59293a002b5a73c6cf2080002a43cc7e7582387c23；先核 SHA 再改）。不要从 r1 工作树续改。只改本 r2 树。

r1 因宿主崩溃官方 FAIL，不得覆写、不得把本轮产物写入 r1：
- r1 工程 C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail（只读）
- r1 EXIT_G1_FLAIL.json sha256=24b4ae88e1277a0ee8250a9a86a36d168ddf00f2cad51b7dd8bbe46e40857c9d 及其备份、validation、STATUS、greybox_g1_flail 证据
- 不得照跑 r1 草稿脚本（包括但不限于 r1 的 work\\build_flail.py 及同目录其他草稿）。本轮在新树里小步重建。
- 不得复用已退出的 r1 MCP 宿主 PID 38808；本轮 pre 已起全新宿主。缓存键用 bpy.app.driver_namespace['k2_g1_flail_r2']。
- 清理原父级旋转链和刚体点缓存必须分步、可回退，每步确认宿主仍活。若再遇 EXCEPTION_ACCESS_VIOLATION 或 WinError 10054，立即停、不得再开第二份 Blender，写 FAIL + 宿主日志（qa\\host_failure.json 与 W\\logs 里的 mcp 日志）后收尾。不要把 r1 草稿当修复脚本直接再跑。

禁止写入或改动：
- 母版 C:\\Users\\Administrator\\k2_scn01\\v3e_r9_build\\（assembled 必须保持 9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297，modules 必须保持 17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399）
- 旧目录 K2_006A01_greybox_g1、greybox_g1_phys（起点只读，严禁覆盖）、greybox_g2、greybox_g2_phys、greybox_g3、greybox_g3_phys、greybox_g3_phys_g5（含已核收 blend/EXIT/成片）
- r1 目录 K2_006A01_greybox_g1_flail（含 FAIL EXIT 与备份）
- 已有 STITCH / stitch_phys 目录；不要再拼 0–40s
- K2_007A01 任何目录、KOA_18149U01、SCN01 MCP r2
- 不上传、不发布（C14）；不开 Seedance；不渲 9s 之后；不改 CONFIG 数值；不改 ~/.codex/config.toml；本轮不改 G2/G3 甩击。

本阶段目标（浩洋 2026-11-13 23:12 Asia/Shanghai：「甩铁球的动作最好有物理引擎的效果，是甩动链子带动铁球去砸，现在这个铁球的运动轨迹很奇怪。」）：在从已核 G1_PHYS 重拷的工作副本上只改 0–9s 单头链球。用手（或手柄）抡链子，由链子带着铁球走弧线砸墙，铁球须有惯性滞后，不得再沿直线捅向目标。成片相机、已批动线、S02 刚体碎墙保留。

链球硬门（必须全部满足）：
1. 可见一条连续链子，连接英雄（或手柄）与单头铁球；禁止再用几颗断开的点充当链子。
2. 铁球体量在成片里一眼能认出，接近参考片中铁球相对人物的大小；不得再用几乎看不见的小点。
3. 本段内链长固定。禁止为够到目标中途拉长、缩短，或把铁球瞬移到目标上。
4. 链节与铁球用 Bullet 刚体约束解算，手柄或手为运动学驱动；铁球须由被甩动的链子带动，能看出抡起、惯性滞后、绕身弧线、拉直砸击和命中后回弹或带随。禁止把球的位置关键帧直接对准墙。
5. 对照参考 0–3.5s：边跑边抡长链，铁球绕身走弧，约 3.5s（约 F106）砸墙。本段须在约 3.5s 由甩出的铁球命中授权墙段，不得直线捅刺。
6. 开场铁球须挂在链子上，不得单独搁在家具上与角色脱节。
7. 解算后烘焙。写出 qa\\flail_setup.json（约束类型、质量、固定链长米数、shot_length_changed=false、ball_location_keyframes=false）及 qa\\flail_bake.json（已烘焙、重放误差）。
8. 若固定链长在已批动线上够不到墙，不得拉长链或改动线，写入 STATUS，不得因此写 PASS。
C18 若无法完整抡臂，可用父接到手或身体的手柄驱动，但链和球必须由物理约束带动。

冻结路线（不得改；穿插=0 优先，局部微调写入 STATUS）：
S01 英雄 [21.8,4.2]→[18.2,4.2]
S02 [18.2,4.2]→[16.5,8.2]
S03 [16.5,8.2]→[18.5,10.5]

相机硬门：成片相机必须保持 G1_PHYS 的斜俯视透视跟拍，禁止改回正下方 ORTHO。并排图两侧都应是斜俯视。写出 qa\\camera_vs_ref.json，必须含字段：
  film_camera_class（字符串，不得含 ortho；建议 oblique_perspective_follow）
  is_straight_down_ortho（必须为 false）
  可选 shots[]，每项同样两个字段，并写关键参数与和参考的差异。

物理碰撞（保持）：S02 对象 WALL_BREACH_3M_INST_000、WALL_BREACH_DEBRIS_INST_000、BREACH_FRAME_INST_000 砸前完整，命中后刚体碎块可见落地。本段时间窗外不得砸其他对象。碎块以命中可读、崩开落地为准。

穿插：hits 必须为 0。被砸碎的墙段要从静态固体里退出。动态碎块与链球不要放进胶囊体固体 BVH，但仍要与地面和未砸墙碰撞。写 qa\\K2_006A01_g1_flail_collision_summary.json（含 hits）+ 逐帧 CSV（qa\\K2_006A01_g1_flail_collision_frames.csv）。

成片规格：9.0s / 270 帧 / 30fps / 800×1000，路径 out\\K2_006A01_g1_flail_L7.mp4，H.264 High，无音轨，内容为参考时间轴 0–9s（Blender 1–270 帧或等价）。不要先拼 G2/G3，不要覆盖旧 G1_PHYS 成片，不要写入 r1 树。

还要交付（EXIT 证据，check 名与路径必须如下，全部写入 EXIT.evidence）：
- 全片视频：out\\K2_006A01_g1_flail_L7.mp4
- flail_setup：qa\\flail_setup.json
- flail_bake：qa\\flail_bake.json
- 穿插摘要：qa\\K2_006A01_g1_flail_collision_summary.json
- 穿插逐帧：qa\\K2_006A01_g1_flail_collision_frames.csv
- 俯视S01 / S02 / S03 / 总览：out\\K2_006A01_g1_flail_top_S01.png、_S02.png、_S03.png、out\\K2_006A01_g1_flail_top_overview.png（俯视验收可用 ORTHO，与成片相机分开）
- 并排S01 / S02 / S03：out\\compare\\K2_006A01_g1_flail_S01_sidebyside.png、_S02_sidebyside.png、_S03_sidebyside.png（两边须同为斜俯视）
- qa\\greybox_review.json、qa\\camera_vs_ref.json
- qa\\g5_playback.json、qa\\g5_playback\\start.png、qa\\g5_playback\\end.png
- 工作复制件：work\\K2_006A01_greybox_g1_flail.blend
- 母文件开工前/收尾后 SHA：qa\\base_sha_before.json、qa\\base_sha_after.json（须含母版 assembled 与 modules sha，且等于冻结值）
- 阶段状态：STATUS.md（简体中文，UTF-8，回读无 ?；session 写本会话真实 id，不要 unknown，也不要写成 G1_PHYS / G2_PHYS / G3_PHYS / G3_PHYS_G5 / STITCH / G1_FLAIL r1 会话号）

参考片 W\\ref\\1614_3588154883786494088.mp4 sha256=42b4b556de141650619f554216766f2009a2b0a81eb9759b12ba24e71797f671（本段只用 0–9s）。已核 G1_PHYS 成片只对照：W\\ref\\K2_006A01_g1_phys_L7.mp4 = 80e3d7eefd240f2b9fa8b24a11d86195be183ce3fe0f1e820a5a8bf39a0b8823。

G5 实时静音回放为硬项：必须用已放好的 W\\ref\\run_live_playback.py（不要另写替代脚本，不要再改计时条件和阈值；脚本只把工作目录改到本 r2 工程，9.0s/270 帧与计时条件与 r1/G3_PHYS_G5 官方脚本一致，argv 无 -autoexit）。命令：
C:\\Users\\Administrator\\AppData\\Local\\Programs\\Python\\Python312\\python.exe W\\ref\\run_live_playback.py --expected-sha256 <成片全长sha> --session-id <本会话真实 id>
ffplay 在 C:\\Users\\Administrator\\AppData\\Local\\Microsoft\\WinGet\\Links\\ffplay.exe。参数必须含 -an -volume 0 -sync video -noframedrop，禁止带 -autoexit。可见窗口，实时 1.0x，不跳播，不加速。脚本按原条件（媒体钟到 9.0s 且首截图后再过 9.0s）采到 end.png 之后，用已有 reap_ffplay / 墙钟+60s 超时回收关 ffplay。end.png 必须是真实 PNG。qa\\g5_playback.json 至少含：player/command/argv（无 -autoexit，有上述静音同步参数）；muted=true；Asia/Shanghai 起止墙钟；wall_clock_sec >= 9.0；start_screenshot 与 end_screenshot；silent_playback.performed=true 仅当这次实时回放真正完成；script_sha256_before 与 script_sha256_after（脚本会自己写入，均应等于已放好脚本的 SHA {script_sha}；相对 r1 脚本 {OLD_SCRIPT} 只改了 W 路径）。环境拒绝就如实写 FAIL，不得用解码或连帧图冒充，不要为 G5 去杀其他任务进程。回放结束后确认 ffplay 已退出再收尾。

MCP：宿主已由 pre 在 127.0.0.1:9876 拉起（全新进程，只打开本 r2 工作复制件）。不要再开第二个 Blender。不要杀其他任务或遗留进程（ChatGPT/Codex 桌面、Echo、pid 20640/36816 等）。Python 用 C:\\Users\\Administrator\\AppData\\Local\\Programs\\Python\\Python312\\python.exe；ffmpeg/ffprobe/ffplay 用 WinGet Links 绝对路径。Blender 是 5.2：C:\\Program Files\\Blender Foundation\\Blender 5.2\\blender.exe。需要命令行跑 Blender 时用 --background --factory-startup 并写日志到 W\\logs。MCP 超时 180s，重活分块；Workbench 不可用时用纯灰 + EEVEE。

灰模口径：无贴图灰阶，禁 ImageTexture，禁「贴图去色」；UI/FX 只留锚点。

EXIT：写 W\\EXIT_G1_FLAIL_r2.json，stage 必须是 "G1_FLAIL_r2"。session 必须用本会话 HEADER 里的真实 session id，禁止 unknown，禁止复用 G1_PHYS（01a1cd90-ea40-7052-940b-faa91d4be9e1）、G2_PHYS（01a1d427-6b87-7762-8011-300dd92734bc）、G3_PHYS（01a1d495-2825-7cf1-bef7-dd49dc2db98a）、G3_PHYS_G5（01a1d4f8-7005-7180-9965-20a2f116f3bb）、STITCH（01a1d55e-799e-7fb1-9148-0449626d62df）、G1_FLAIL r1（01a1d58c-2245-7892-9d0c-7973c65159f5）的 session。一次写成合法 UTF-8 无 BOM JSON。须含上述全部证据项。写完后跑官方校验器（脚本为 UTF-8 带 BOM，勿另存无 BOM 副本）：
powershell -NoProfile -ExecutionPolicy Bypass -File W\\_runner\\validate_exit.ps1 -Root W -Phase G1_FLAIL_r2 -SessionStart <W\\logs\\SESSION_G1_FLAIL_r2_START.txt 里的时间>
校验器会在覆盖前备份本轮 EXIT（只在 r2 树内）。不要自己另写一套校验去覆盖官方结果，不要去改 r1 EXIT。注意：runner finally 里会再跑一次同一校验器并覆写 EXIT_G1_FLAIL_r2.validation.json，这是预期行为，不要因此再改 EXIT 或重写校验器。未完成不要写 PASS，不要 Fin-only 充数。缺 G5 不得写 PASS。将近 1.5 小时或约 150 次调用须在完整子交付处收尾，不续旧会话。截止为自 HEADER_OK 起约 1.5 小时，最晚 2026-11-14 04:30 Asia/Shanghai，以较早者为准，到期不续。

不要做 Seedance，不要再拼 0–40s，不要开 007 L4 / KOA r3 / SCN01 MCP r2，不要开 G2/G3 甩击。
'''
write_utf8_lf(DST / 'prompt_G1_FLAIL_r2.txt', prompt)

# SHA256SUMS
files = sorted([p for p in DST.iterdir() if p.is_file() and p.name != 'SHA256SUMS.txt'])
lines = []
for p in files:
    lines.append(f'{sha256(p)}  {p.name}')
(DST / 'SHA256SUMS.txt').write_text('\n'.join(lines) + '\n', encoding='utf-8')

print('\n===== PACK FILES =====')
for p in sorted(DST.iterdir()):
    b = p.read_bytes()
    bom = 'BOM' if b.startswith(b'\\xef\\xbb\\xbf'.encode().decode('unicode_escape').encode('latin1') if False else b'\xef\xbb\xbf') else 'nobom'
    print(f'{sha256(p)}  {p.name:36} {p.stat().st_size:6d}  {bom}')

# sanity: W_OLD should not appear as a writable target in r2 scripts except as R1 freeze / forbidden
print('\n===== W_OLD occurrences (should only be r1-protect) =====')
for p in sorted(DST.iterdir()):
    if p.suffix in {'.ps1', '.txt', '.py', '.cmd'}:
        t = p.read_text(encoding='utf-8-sig')
        if W_OLD in t:
            for i,l in enumerate(t.splitlines(),1):
                if W_OLD in l:
                    print(f'{p.name}:{i}: {l[:200]}')
print('\nDONE')
