# Setup G1_FLAIL_CACHE_CAUSE_r1 diagnostic tree. Do NOT start Blender, do NOT run blender --version, do NOT copy work blend/C18/cache, do NOT create MCP host.
# Hash official 5.2.4 zip only. Never overwrite/uninstall or use installed 5.2.1. Never write old r10/r9/... trees.
$ErrorActionPreference='Stop'
$Stage='C:\Users\Administrator\k2_replica\_cache_cause_r1_stage'
$W='C:\Users\Administrator\k2_replica\K2_006A01_g1_flail_cache_cause_r1'
$R10='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r10'
$R9='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r9'
$R8='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r8'
$R7='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r7'
$R6='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r6'
$R5='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r5'
$R4='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r4'
$R3='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r3'
$R2='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2'
$R1='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail'
$G1P='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys'
function Get-Sha256($f){ (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLower() }
$expBrief='d508186732df75c82ddae0cc289d829652752a958565d35725d83cc5c508f742'
$expTask='e6dbc9fbb3fbf29016d89158cfccff8447e1846c43c89cb8c03cc73f1f2d00b5'
$expAgents='d2b1993858b8baf4b8aa4027d0868ae471ca7c3ef298b973931657bbc3aeca96'
$expK2='6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505'
$expSkill='6b440d7188acec76b7b943e0a634e0bfda7e2d40054f931c2f96f93901aa6e3b'
$expR10Exit='d075157b1ce2c9858fd943f3405bfb5cb4774c834a87fb9eb463bd18fefd271a'
$expR10Val='1fa47b8390ef448a4cbb9be3557d38c010ce65c126b60998f228f8c9efd86304'
$expR10Ask='39c15693d193fe27896bb6ed1e6d2ab6c29782c8bd6189b45894872d4f28a1ea'
$expR10Blend='16f6627be1a01c2941d1824fd63d0773867688a6db290d3351fa7f402900d6a8'
$expZip='bbd78f8931dc940444da4ff2983374930f9f5c092ae0e330588e9760bb9d967c'
$zip524='C:\Users\Administrator\blender\blender-5.2.4-windows-x64.zip'
$blender524='C:\Users\Administrator\blender\blender-5.2.4-windows-x64\blender.exe'
$old521='C:\Program Files\Blender Foundation\Blender 5.2\blender.exe'

if ($W -eq $R10 -or $W -eq $R9 -or $W -eq $R8 -or $W -eq $R7 -or $W -eq $R6 -or $W -eq $R5 -or $W -eq $R4 -or $W -eq $R3 -or $W -eq $R2 -or $W -eq $R1 -or $W -eq $G1P) { Write-Output 'SETUP_REFUSING_OLD_W'; exit 2 }
if (Test-Path -LiteralPath "$W\RUNNING.lock") { Write-Output 'W_LOCK_EXISTS_ABORT'; exit 2 }
if (Test-Path -LiteralPath "$R10\RUNNING.lock") { Write-Output 'R10_LIVE_LOCK_EXISTS'; exit 2 }
foreach ($old in @($R9,$R8,$R7,$R6,$R5,$R4,$R3,$R2,$R1)) {
  if (Test-Path -LiteralPath "$old\RUNNING.lock") { Write-Output ("OLD_LIVE_LOCK_EXISTS " + $old); exit 2 }
}
if (Test-Path -LiteralPath $W) { Write-Output ("W_ALREADY_EXISTS abort: " + $W); exit 2 }

Write-Output '=== ZIP HASH ONLY (do not run blender.exe) ==='
if (-not (Test-Path -LiteralPath $zip524)) { Write-Output "BLENDER_524_ZIP_MISSING $zip524"; exit 2 }
$zipSha=Get-Sha256 $zip524
if ($zipSha -ne $expZip) { Write-Output "BLENDER_524_ZIP_SHA_MISMATCH $zipSha"; exit 2 }
Write-Output "BLENDER_524_ZIP_OK $zipSha"
if (-not (Test-Path -LiteralPath $blender524)) { Write-Output "BLENDER_524_EXE_MISSING $blender524"; exit 2 }
if ($blender524 -like '*\Blender Foundation\Blender 5.2\blender.exe') { Write-Output 'REFUSING_521_PATH'; exit 2 }
Write-Output "BLENDER_524_EXE_PRESENT_NOT_RUN $blender524"
if (Test-Path -LiteralPath $old521) { Write-Output ("OLD_521_PRESENT_UNTOUCHED_SHA=" + (Get-Sha256 $old521)) }

Write-Output '=== FREEZE r10 in place (read-only, do not copy blend/cache) ==='
$gotE=Get-Sha256 "$R10\EXIT_G1_FLAIL_r10.json"; if ($gotE -ne $expR10Exit) { Write-Output "R10_EXIT_SHA_MISMATCH $gotE"; exit 2 }
$gotV=Get-Sha256 "$R10\EXIT_G1_FLAIL_r10.validation.json"; if ($gotV -ne $expR10Val) { Write-Output "R10_VAL_SHA_MISMATCH $gotV"; exit 2 }
$gotA=Get-Sha256 "$R10\ASK_G1_FLAIL_r10.json"; if ($gotA -ne $expR10Ask) { Write-Output "R10_ASK_SHA_MISMATCH $gotA"; exit 2 }
$gotB=Get-Sha256 "$R10\work\K2_006A01_greybox_g1_flail.blend"; if ($gotB -ne $expR10Blend) { Write-Output "R10_BLEND_SHA_MISMATCH $gotB"; exit 2 }
Write-Output "R10_FREEZE_OK exit=$gotE val=$gotV ask=$gotA blend=$gotB"

New-Item -ItemType Directory -Force "$W","$W\qa","$W\logs","$W\raw","$W\ref","$W\_rules","$W\_runner" | Out-Null

function Copy-Stage([string]$rel, [string]$dest, [string]$exp=$null) {
  $src = Join-Path $Stage $rel
  if (-not (Test-Path -LiteralPath $src)) { throw "STAGE_MISSING $src" }
  $dir = Split-Path -Parent $dest
  if ($dir -and -not (Test-Path -LiteralPath $dir)) { New-Item -ItemType Directory -Force $dir | Out-Null }
  Copy-Item -LiteralPath $src -Destination $dest -Force
  $g = Get-Sha256 $dest
  if ($exp -and ($g -ne $exp)) { throw "STAGE_SHA_MISMATCH $dest $g != $exp" }
  Write-Output ("COPIED $rel sha=$g")
}

Copy-Stage 'BRIEF.md' "$W\BRIEF.md" $expBrief
Copy-Stage 'TASK.md' "$W\TASK.md" $expTask
Copy-Stage 'AGENTS.md' "$W\_rules\AGENTS.md" $expAgents
Copy-Stage 'K2.md' "$W\_rules\K2.md" $expK2
Copy-Stage 'codex-dispatch.md' "$W\_rules\codex-dispatch.md" $expSkill
Copy-Stage 'run_codex_cache_cause_r1.ps1' "$W\_runner\run_codex_cache_cause_r1.ps1"
Copy-Stage 'validate_exit.ps1' "$W\_runner\validate_exit.ps1"
Copy-Stage 'launch.ps1' "$W\_runner\launch.ps1"
Copy-Stage 'launch_if_free.ps1' "$W\_runner\launch_if_free.ps1"
Copy-Stage 'check_header.ps1' "$W\_runner\check_header.ps1"
Copy-Stage 'wait_header.ps1' "$W\_runner\wait_header.ps1"
Copy-Stage 'pre.ps1' "$W\_runner\pre.ps1"
Copy-Stage 'post.ps1' "$W\_runner\post.ps1"
Copy-Stage 'prompt_CACHE_CAUSE_r1.txt' "$W\logs\prompt_CACHE_CAUSE_r1.txt"

$bi=Get-Item "$W\BRIEF.md"; $ti=Get-Item "$W\TASK.md"
if ($ti.LastWriteTime -gt $bi.LastWriteTime) {
  $new = $ti.LastWriteTime.AddMinutes(1)
  (Get-Item "$W\BRIEF.md").LastWriteTime = $new
  $g=Get-Sha256 "$W\BRIEF.md"
  if ($g -ne $expBrief) { throw "BRIEF_TOUCH_MUTATED $g" }
  Write-Output ("BRIEF_TOUCHED_TO " + $new.ToString('s') + " sha_unchanged=$g")
}

$setupRec=[ordered]@{
  setup_at=(Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz')
  blender_executed=$false
  mcp_created=$false
  host_started=$false
  work_blend_copied=$false
  zip_sha=$zipSha
  r10_exit=$gotE
  r10_val=$gotV
  r10_ask=$gotA
  r10_blend=$gotB
  brief=$expBrief
  task=$expTask
  agents=$expAgents
  k2=$expK2
  codex_dispatch=$expSkill
}
$setupRec | ConvertTo-Json | Set-Content "$W\qa\setup_record.json" -Encoding UTF8
Write-Output 'SETUP_OK'
exit 0
