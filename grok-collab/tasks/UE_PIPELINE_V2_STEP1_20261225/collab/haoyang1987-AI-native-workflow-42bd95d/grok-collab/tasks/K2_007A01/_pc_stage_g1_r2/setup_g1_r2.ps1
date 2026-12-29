# Install G1_r2 runner into the existing G1 tree. Does not start Blender. Does not wipe work/out/qa.
$ErrorActionPreference='Stop'
$Stage='C:\Users\Administrator\k2_replica\_g1_r2_stage'
$W='C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1'
function Get-Sha256($f){ (Get-FileHash $f -Algorithm SHA256).Hash.ToLower() }
if (-not (Test-Path $W)) { Write-Output "W_MISSING $W"; exit 2 }
if (Test-Path "$W\RUNNING.lock") { Write-Output 'G1_R2_LOCK_EXISTS'; exit 1 }
foreach ($p in @("$W\_runner","$W\_rules","$W\ref","$W\logs","$W\qa","$W\out")) { New-Item -ItemType Directory -Force -Path $p | Out-Null }
Copy-Item "$Stage\BRIEF.md" "$W\BRIEF.md" -Force
Copy-Item "$Stage\TASK.md" "$W\TASK.md" -Force
Copy-Item "$Stage\AGENTS.md" "$W\_rules\AGENTS.md" -Force
Copy-Item "$Stage\K2.md" "$W\_rules\K2.md" -Force
Copy-Item "$Stage\run_codex_g1_r2.ps1" "$W\_runner\run_codex_g1_r2.ps1" -Force
Copy-Item "$Stage\validate_exit.ps1" "$W\_runner\validate_exit.ps1" -Force
Copy-Item "$Stage\launch.ps1" "$W\_runner\launch.ps1" -Force
Copy-Item "$Stage\launch_if_free.ps1" "$W\_runner\launch_if_free.ps1" -Force
Copy-Item "$Stage\pre.ps1" "$W\_runner\pre.ps1" -Force
Copy-Item "$Stage\post.ps1" "$W\_runner\post.ps1" -Force
Copy-Item "$Stage\prompt_G1_r2.txt" "$W\logs\prompt_G1_r2.txt" -Force
Copy-Item "$Stage\check_header.ps1" "$W\_runner\check_header.ps1" -Force
Copy-Item "$Stage\wait_header.ps1" "$W\_runner\wait_header.ps1" -Force
$expBrief='8f6fb48e93b4d68a0b7c123646fecc167a6d589edf134babde4061aa756d4ddb'
$expAgents='c6db5437b9d7e352ad645b02c955117a49f3becb401ac77393315c29797cb974'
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
Write-Output ("BRIEF_MTIME=" + (Get-Item "$W\BRIEF.md").LastWriteTime.ToString('s') + " TASK_MTIME=" + (Get-Item "$W\TASK.md").LastWriteTime.ToString('s'))
Write-Output ("VALIDATE_SHA=" + (Get-Sha256 "$W\_runner\validate_exit.ps1"))
Write-Output ("PROMPT_SHA=" + (Get-Sha256 "$W\logs\prompt_G1_r2.txt"))
Write-Output 'SETUP_OK'
