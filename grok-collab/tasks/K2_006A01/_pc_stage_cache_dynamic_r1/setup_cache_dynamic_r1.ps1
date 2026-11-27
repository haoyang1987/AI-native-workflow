# Setup G1_FLAIL_CACHE_DYNAMIC_r1 tree. Do NOT start Blender, do NOT run blender --version, do NOT copy work blend/cache, do NOT create MCP host.
# Hash official 5.2.4 zip only. Never overwrite/uninstall or use installed 5.2.1. Never write old trees.
$ErrorActionPreference='Stop'
$Stage='C:\Users\Administrator\k2_replica\_cache_dynamic_r1_stage'
$W='C:\Users\Administrator\k2_replica\K2_006A01_cache_dynamic_r1_20261117_1726'
$R10='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r10'
$Cause='C:\Users\Administrator\k2_replica\K2_006A01_g1_flail_cache_cause_r1'
$R9='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r9'
$R8='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r8'
$R7='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r7'
$R6='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r6'
$R5='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r5'
$R4='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r4'
$R3='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r3'
$R2='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2'
$R1='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail'
function Get-Sha256($f){ (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLower() }
$expBrief='5a76e730c6dbb5c96dcefb49e02281f21b2b36691f62c299af028288394a571f'
$expTask='5bfe53398056f6ad8a60f7125a3449db92aa4fb505a949925e9b54ac22cf6827'
$expAgents='d2b1993858b8baf4b8aa4027d0868ae471ca7c3ef298b973931657bbc3aeca96'
$expK2='6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505'
$expSkill='6b440d7188acec76b7b943e0a634e0bfda7e2d40054f931c2f96f93901aa6e3b'
$expGrey='e33af2a4fa7441e30ad2fb15f8691abc033ddaff962a5c2e48c918288158f16e'
$expPlan='ca8d3b4430a96c8991771e40a6a7390ef543c325085e5d1e1649393571ae58fb'
$expPlanHtml='2941dda9f3051a04c73e2b4f7476ef9c0586223b7505571f94d7b19b8cfa81b1'
$expR10Exit='d075157b1ce2c9858fd943f3405bfb5cb4774c834a87fb9eb463bd18fefd271a'
$expR10Reopen='6dcf2f7c5e7e64e8a710f89f53225b36175a8404904c5f07b2b38a0df1f467ab'
$expR10Blend='16f6627be1a01c2941d1824fd63d0773867688a6db290d3351fa7f402900d6a8'
$expZip='bbd78f8931dc940444da4ff2983374930f9f5c092ae0e330588e9760bb9d967c'
$zip524='C:\Users\Administrator\blender\blender-5.2.4-windows-x64.zip'
$blender524='C:\Users\Administrator\blender\blender-5.2.4-windows-x64\blender.exe'
$old521='C:\Program Files\Blender Foundation\Blender 5.2\blender.exe'

if ($W -eq $R10 -or $W -eq $Cause -or $W -eq $R9 -or $W -eq $R8 -or $W -eq $R7 -or $W -eq $R6 -or $W -eq $R5 -or $W -eq $R4 -or $W -eq $R3 -or $W -eq $R2 -or $W -eq $R1) { Write-Output 'SETUP_REFUSING_OLD_W'; exit 2 }
if (Test-Path -LiteralPath "$W\RUNNING.lock") { Write-Output 'W_LOCK_EXISTS_ABORT'; exit 2 }
if (Test-Path -LiteralPath "$R10\RUNNING.lock") { Write-Output 'R10_LIVE_LOCK_EXISTS'; exit 2 }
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
$gotR=Get-Sha256 "$R10\qa\cache_reopened.json"; if ($gotR -ne $expR10Reopen) { Write-Output "R10_CACHE_REOPENED_SHA_MISMATCH $gotR"; exit 2 }
$gotB=Get-Sha256 "$R10\work\K2_006A01_greybox_g1_flail.blend"; if ($gotB -ne $expR10Blend) { Write-Output "R10_BLEND_SHA_MISMATCH $gotB"; exit 2 }
Write-Output "R10_FREEZE_OK exit=$gotE reopen=$gotR blend=$gotB"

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
Copy-Stage 'blender-greybox-delivery.md' "$W\_rules\blender-greybox-delivery.md" $expGrey
Copy-Stage 'PLAN_CACHE_DYNAMIC_r1.md' "$W\_rules\PLAN_CACHE_DYNAMIC_r1.md" $expPlan
Copy-Stage 'PLAN_CACHE_DYNAMIC_r1.html' "$W\_rules\PLAN_CACHE_DYNAMIC_r1.html" $expPlanHtml
Copy-Stage 'run_codex_cache_dynamic_r1.ps1' "$W\_runner\run_codex_cache_dynamic_r1.ps1"
Copy-Stage 'validate_exit.ps1' "$W\_runner\validate_exit.ps1"
Copy-Stage 'launch.ps1' "$W\_runner\launch.ps1"
Copy-Stage 'launch_if_free.ps1' "$W\_runner\launch_if_free.ps1"
Copy-Stage 'check_header.ps1' "$W\_runner\check_header.ps1"
Copy-Stage 'wait_header.ps1' "$W\_runner\wait_header.ps1"
Copy-Stage 'pre.ps1' "$W\_runner\pre.ps1"
Copy-Stage 'post.ps1' "$W\_runner\post.ps1"
Copy-Stage 'prompt_CACHE_DYNAMIC_r1.txt' "$W\logs\prompt_CACHE_DYNAMIC_r1.txt"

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
  r10_cache_reopened=$gotR
  r10_blend=$gotB
  brief=$expBrief
  task=$expTask
  agents=$expAgents
  k2=$expK2
  codex_dispatch=$expSkill
  blender_greybox_delivery=$expGrey
  plan=$expPlan
  plan_html=$expPlanHtml
}
$setupRec | ConvertTo-Json | Set-Content "$W\qa\setup_record.json" -Encoding UTF8
Write-Output 'SETUP_OK'
exit 0
