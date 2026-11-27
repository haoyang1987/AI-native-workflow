# Install G1_PHYS_G5 runner into the existing G1_PHYS tree. Does not start Blender. Does not wipe work/out/qa. Does not touch original EXIT.
$ErrorActionPreference='Stop'
$Stage='C:\Users\Administrator\k2_replica\_g1_phys_g5_stage'
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys'
function Get-Sha256($f){ (Get-FileHash $f -Algorithm SHA256).Hash.ToLower() }
if (-not (Test-Path $W)) { Write-Output "W_MISSING $W"; exit 2 }
if (Test-Path "$W\RUNNING.lock") { Write-Output 'G1_PHYS_G5_LOCK_EXISTS'; exit 1 }
foreach ($p in @("$W\_runner","$W\_rules","$W\ref","$W\logs","$W\qa","$W\out","$W\qa\g5_playback")) { New-Item -ItemType Directory -Force -Path $p | Out-Null }
$expFilm='80e3d7eefd240f2b9fa8b24a11d86195be183ce3fe0f1e820a5a8bf39a0b8823'
$expBlend='3ad2ac9b571f0cf181189b59293a002b5a73c6cf2080002a43cc7e7582387c23'
$expOrig='db41eebb640054f05cb5fbf47adba8cb6e2fa798f39a41a3cd74fe0588f86f3c'
$expVal='d6660ef0634383677a39fcf3a677f49b59e7c473dd635bdb8a1246cb931b8218'
foreach ($pair in @(
  @("$W\out\K2_006A01_g1_phys_L7.mp4", $expFilm, 'film'),
  @("$W\work\K2_006A01_greybox_g1_phys.blend", $expBlend, 'blend'),
  @("$W\EXIT_G1_PHYS.json", $expOrig, 'orig_exit'),
  @("$W\EXIT_G1_PHYS.validation.json", $expVal, 'orig_validation')
)) {
  $s=Get-Sha256 $pair[0]
  if ($s -ne $pair[1]) { Write-Output ("PRESETUP_SHA_MISMATCH {0} {1}" -f $pair[2], $s); exit 2 }
}
Copy-Item "$Stage\BRIEF.md" "$W\BRIEF.md" -Force
Copy-Item "$Stage\TASK.md" "$W\TASK.md" -Force
Copy-Item "$Stage\AGENTS.md" "$W\_rules\AGENTS.md" -Force
Copy-Item "$Stage\K2.md" "$W\_rules\K2.md" -Force
Copy-Item "$Stage\run_codex_g1_phys_g5.ps1" "$W\_runner\run_codex_g1_phys_g5.ps1" -Force
Copy-Item "$Stage\validate_exit.ps1" "$W\_runner\validate_exit.ps1" -Force
Copy-Item "$Stage\launch.ps1" "$W\_runner\launch.ps1" -Force
Copy-Item "$Stage\launch_if_free.ps1" "$W\_runner\launch_if_free.ps1" -Force
Copy-Item "$Stage\pre.ps1" "$W\_runner\pre.ps1" -Force
Copy-Item "$Stage\post.ps1" "$W\_runner\post.ps1" -Force
Copy-Item "$Stage\prompt_G1_PHYS_G5.txt" "$W\logs\prompt_G1_PHYS_G5.txt" -Force
Copy-Item "$Stage\check_header.ps1" "$W\_runner\check_header.ps1" -Force
Copy-Item "$Stage\wait_header.ps1" "$W\_runner\wait_header.ps1" -Force
Copy-Item "$Stage\run_live_playback.py" "$W\qa\g5_playback\run_live_playback.py" -Force
$expBrief='64a203ea54d70063d847949ab0013f6f8b0fedae4ddc67d4fbc715d0ea758a23'
$expAgents='0b557dc3de500a39318b863997141d89a509b2423734806f58363bfa5723acfc'
$expK2='6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505'
$b=Get-Sha256 "$W\BRIEF.md"; if ($b -ne $expBrief) { Write-Output "BRIEF_SHA_MISMATCH $b"; exit 2 }
$a=Get-Sha256 "$W\_rules\AGENTS.md"; if ($a -ne $expAgents) { Write-Output "AGENTS_SHA_MISMATCH $a"; exit 2 }
$k=Get-Sha256 "$W\_rules\K2.md"; if ($k -ne $expK2) { Write-Output "K2_SHA_MISMATCH $k"; exit 2 }
Write-Output ("BRIEF_OK $b")
Write-Output ("AGENTS_OK $a")
Write-Output ("K2_OK $k")
$ti=(Get-Item "$W\TASK.md").LastWriteTime
(Get-Item "$W\BRIEF.md").LastWriteTime = $ti.AddMinutes(1)
$b2=Get-Sha256 "$W\BRIEF.md"
if ($b2 -ne $expBrief) { Write-Output "BRIEF_SHA_CHANGED_AFTER_TOUCH $b2"; exit 2 }
foreach ($pair in @(
  @("$W\EXIT_G1_PHYS.json", $expOrig, 'orig_exit'),
  @("$W\EXIT_G1_PHYS.validation.json", $expVal, 'orig_validation'),
  @("$W\out\K2_006A01_g1_phys_L7.mp4", $expFilm, 'film'),
  @("$W\work\K2_006A01_greybox_g1_phys.blend", $expBlend, 'blend')
)) {
  $s=Get-Sha256 $pair[0]
  if ($s -ne $pair[1]) { Write-Output ("POSTCOPY_SHA_MISMATCH {0} {1}" -f $pair[2], $s); exit 2 }
}
Write-Output ("BRIEF_MTIME=" + (Get-Item "$W\BRIEF.md").LastWriteTime.ToString('s') + " TASK_MTIME=" + (Get-Item "$W\TASK.md").LastWriteTime.ToString('s'))
Write-Output ("VALIDATE_SHA=" + (Get-Sha256 "$W\_runner\validate_exit.ps1"))
Write-Output ("PROMPT_SHA=" + (Get-Sha256 "$W\logs\prompt_G1_PHYS_G5.txt"))
Write-Output ("PLAYBACK_SHA=" + (Get-Sha256 "$W\qa\g5_playback\run_live_playback.py"))
Write-Output 'SETUP_OK'
