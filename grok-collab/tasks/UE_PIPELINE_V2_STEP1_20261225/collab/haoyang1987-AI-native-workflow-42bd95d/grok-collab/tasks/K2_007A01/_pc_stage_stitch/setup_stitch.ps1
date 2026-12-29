# Install 007 STITCH tree from _stitch_stage + verified RG1/RG2 films. Does not start Blender or MCP.
# New dir W; stop if W exists and is non-empty. Verify frozen SHA before and after.
# Does NOT write RUNNING.lock (the runner writes it after launch, with PID and heartbeat).
# Must not write into layout_l2 / layout_l3 / greybox_g1 / greybox_g2 / rerender_rg1 / rerender_rg2.
$ErrorActionPreference='Stop'
$Stage='C:\Users\Administrator\k2_replica\_stitch_stage'
$W='C:\Users\Administrator\k2_replica\K2_007A01_stitch'
$RG1='C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1'
$RG2='C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg2'
$L3='C:\Users\Administrator\k2_replica\K2_007A01_layout_l3'
$L2='C:\Users\Administrator\k2_replica\K2_007A01_layout_l2'
$G1='C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1'
$G2='C:\Users\Administrator\k2_replica\K2_007A01_greybox_g2'
$M='C:\Users\Administrator\k2_scn01\v3e_r9_build'
function Get-Sha256($f){ (Get-FileHash $f -Algorithm SHA256).Hash.ToLower() }

$expA='9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'
$expM='17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
$expRg1film='8f3a4aed5adb31d9c5972aa3cee10f5039addd772a9e9e6db58efc6904b333bf'
$expRg2film='0ee243796a9e2d4dd8bfdec131b2e64534f02be861a643aa1718b44d3d852c61'
$expExitRg1='6ce55548de41547ad55526e63dc22c1eee4fa849bd0cd713ffe9a0ab45906699'
$expExitRg2='b61b25b7c559cd4bd35d52f93904b808f111e792b07dee6c1f491173bb6f75ef'
$expRg1work='c7c796e05353c1f546da7c7b0acf9af71e917a8b01950e4e92f5620e2aa001d0'
$expRg2work='f5b286bb8123a8df76e6d87086dd4c8118ac78fa3f32813e4962e6b2e4750174'
$expRef='2bcd92ac3923ec8585099c152d9ae6d2967934519b8fdefaa20bcc72b65fa79f'
$expBrief='20b48cbed9e514be505d77fcad3e8c00cb4ecf3e4c982148e2313cfc5c2fa737'
$expAgents='0b557dc3de500a39318b863997141d89a509b2423734806f58363bfa5723acfc'
$expK2='6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505'
$expTask='941ff76cf0ec78a4b25b7fd65c2e0b14ae2babcc8be0a793f04afd6480734a4d'

Write-Output '=== SETUP PRE-SHA ==='
$ma=Get-Sha256 "$M\K2_SCN01_assembled_v3e_r9.blend"
$mm=Get-Sha256 "$M\K2_SCN01_modules_v3e_r9.blend"
$rg1f=Get-Sha256 "$RG1\out\K2_007A01_rg1_S01-S04.mp4"
$rg2f=Get-Sha256 "$RG2\out\K2_007A01_rg2_S05-S06.mp4"
$exrg1=Get-Sha256 "$RG1\EXIT_RG1.json"
$exrg2=Get-Sha256 "$RG2\EXIT_RG2.json"
$rg1w=Get-Sha256 "$RG1\work\K2_007A01_rerender_rg1.blend"
$rg2w=Get-Sha256 "$RG2\work\K2_007A01_rerender_rg2.blend"
Write-Output ("mother_assembled=$ma")
Write-Output ("mother_modules=$mm")
Write-Output ("rg1_film=$rg1f")
Write-Output ("rg2_film=$rg2f")
Write-Output ("exit_rg1=$exrg1")
Write-Output ("exit_rg2=$exrg2")
Write-Output ("rg1_work=$rg1w")
Write-Output ("rg2_work=$rg2w")
if ($ma -ne $expA -or $mm -ne $expM) { Write-Output "MOTHER_SHA_MISMATCH a=$ma m=$mm"; exit 2 }
if ($rg1f -ne $expRg1film) { Write-Output "RG1_FILM_SHA_MISMATCH $rg1f"; exit 2 }
if ($rg2f -ne $expRg2film) { Write-Output "RG2_FILM_SHA_MISMATCH $rg2f"; exit 2 }
if ($exrg1 -ne $expExitRg1) { Write-Output "EXIT_RG1_SHA_MISMATCH $exrg1"; exit 2 }
if ($exrg2 -ne $expExitRg2) { Write-Output "EXIT_RG2_SHA_MISMATCH $exrg2"; exit 2 }
if ($rg1w -ne $expRg1work) { Write-Output "RG1_WORK_SHA_MISMATCH $rg1w"; exit 2 }
if ($rg2w -ne $expRg2work) { Write-Output "RG2_WORK_SHA_MISMATCH $rg2w"; exit 2 }
Write-Output 'PRE_SHA_OK'

if (Test-Path "$W\RUNNING.lock") { Write-Output 'STITCH_LOCK_EXISTS'; exit 1 }
if (Test-Path $W) {
  $existing = @(Get-ChildItem -LiteralPath $W -Force -ErrorAction SilentlyContinue)
  if ($existing.Count -gt 0) { Write-Output ('STITCH_DIR_EXISTS_NONEMPTY count=' + $existing.Count); exit 1 }
  Write-Output 'STITCH_DIR_EXISTS_EMPTY'
}

foreach ($p in @(
  "$W\_runner","$W\_rules","$W\ref","$W\logs","$W\qa","$W\out"
)) { New-Item -ItemType Directory -Force -Path $p | Out-Null }

Copy-Item "$Stage\BRIEF.md" "$W\BRIEF.md" -Force
Copy-Item "$Stage\TASK.md" "$W\TASK.md" -Force
Copy-Item "$Stage\AGENTS.md" "$W\_rules\AGENTS.md" -Force
Copy-Item "$Stage\K2.md" "$W\_rules\K2.md" -Force
Copy-Item "$Stage\run_codex_stitch.ps1" "$W\_runner\run_codex_stitch.ps1" -Force
Copy-Item "$Stage\validate_exit.ps1" "$W\_runner\validate_exit.ps1" -Force
Copy-Item "$Stage\launch.ps1" "$W\_runner\launch.ps1" -Force
Copy-Item "$Stage\launch_if_free.ps1" "$W\_runner\launch_if_free.ps1" -Force
Copy-Item "$Stage\prompt_STITCH.txt" "$W\logs\prompt_STITCH.txt" -Force
Copy-Item "$Stage\check_header.ps1" "$W\_runner\check_header.ps1" -Force
Copy-Item "$Stage\wait_header.ps1" "$W\_runner\wait_header.ps1" -Force
Copy-Item "$Stage\run_live_playback.py" "$W\ref\run_live_playback.py" -Force

$b=Get-Sha256 "$W\BRIEF.md"; if ($b -ne $expBrief) { Write-Output "BRIEF_SHA_MISMATCH $b"; exit 2 }
$a=Get-Sha256 "$W\_rules\AGENTS.md"; if ($a -ne $expAgents) { Write-Output "AGENTS_SHA_MISMATCH $a"; exit 2 }
$k=Get-Sha256 "$W\_rules\K2.md"; if ($k -ne $expK2) { Write-Output "K2_SHA_MISMATCH $k"; exit 2 }
$t=Get-Sha256 "$W\TASK.md"; if ($t -ne $expTask) { Write-Output "TASK_SHA_MISMATCH $t"; exit 2 }
Write-Output ("BRIEF_OK $b")
Write-Output ("AGENTS_OK $a")
Write-Output ("K2_OK $k")
Write-Output ("TASK_OK $t")

$ti=(Get-Item "$W\TASK.md").LastWriteTime
$bi=(Get-Item "$W\BRIEF.md").LastWriteTime
if ($bi -lt $ti) {
  (Get-Item "$W\BRIEF.md").LastWriteTime = $ti.AddMinutes(1)
  $b2=Get-Sha256 "$W\BRIEF.md"
  if ($b2 -ne $expBrief) { Write-Output "BRIEF_SHA_CHANGED_AFTER_TOUCH $b2"; exit 2 }
  Write-Output 'BRIEF_MTIME_BUMPED'
}
Write-Output ("BRIEF_MTIME=" + (Get-Item "$W\BRIEF.md").LastWriteTime.ToString('s') + " TASK_MTIME=" + (Get-Item "$W\TASK.md").LastWriteTime.ToString('s'))

function Copy-Verified([string[]]$cands, [string]$dest, [string]$exp) {
  foreach ($c in $cands) {
    if (Test-Path $c) {
      $s=Get-Sha256 $c
      if ($s -eq $exp) {
        $dir=Split-Path $dest -Parent
        New-Item -ItemType Directory -Force $dir | Out-Null
        Copy-Item -LiteralPath $c -Destination $dest -Force
        $g=Get-Sha256 $dest
        if ($g -ne $exp) { throw "copy sha mismatch $dest $g" }
        Write-Output ("REF_OK " + $dest + " from=" + $c + " sha=" + $g)
        return $c
      } else {
        Write-Output ("REF_SHA_SKIP " + $c + " " + $s)
      }
    }
  }
  throw ("REF_MISSING_OR_MISMATCH dest=" + $dest + " tried=" + ($cands -join ' | '))
}

Copy-Verified @("$RG1\out\K2_007A01_rg1_S01-S04.mp4") "$W\ref\K2_007A01_rg1_S01-S04.mp4" $expRg1film
Copy-Verified @("$RG2\out\K2_007A01_rg2_S05-S06.mp4") "$W\ref\K2_007A01_rg2_S05-S06.mp4" $expRg2film
Copy-Verified @(
  "$RG1\ref\1614_20260917-150825.mp4",
  "$RG2\ref\1614_20260917-150825.mp4",
  "$L3\ref\1614_20260917-150825.mp4",
  "$L2\ref\1614_20260917-150825.mp4",
  "$G1\ref\1614_20260917-150825.mp4",
  "$G2\ref\1614_20260917-150825.mp4"
) "$W\ref\1614_20260917-150825.mp4" $expRef

Write-Output '=== SETUP POST-SHA ==='
$ma2=Get-Sha256 "$M\K2_SCN01_assembled_v3e_r9.blend"
$mm2=Get-Sha256 "$M\K2_SCN01_modules_v3e_r9.blend"
$rg1f2=Get-Sha256 "$RG1\out\K2_007A01_rg1_S01-S04.mp4"
$rg2f2=Get-Sha256 "$RG2\out\K2_007A01_rg2_S05-S06.mp4"
$exrg12=Get-Sha256 "$RG1\EXIT_RG1.json"
$exrg22=Get-Sha256 "$RG2\EXIT_RG2.json"
$rg1w2=Get-Sha256 "$RG1\work\K2_007A01_rerender_rg1.blend"
$rg2w2=Get-Sha256 "$RG2\work\K2_007A01_rerender_rg2.blend"
$wrg1=Get-Sha256 "$W\ref\K2_007A01_rg1_S01-S04.mp4"
$wrg2=Get-Sha256 "$W\ref\K2_007A01_rg2_S05-S06.mp4"
Write-Output ("mother_assembled=$ma2")
Write-Output ("mother_modules=$mm2")
Write-Output ("rg1_film=$rg1f2")
Write-Output ("rg2_film=$rg2f2")
Write-Output ("w_ref_rg1=$wrg1")
Write-Output ("w_ref_rg2=$wrg2")
if ($ma2 -ne $expA -or $mm2 -ne $expM) { Write-Output "MOTHER_SHA_MUTATED_DURING_SETUP a=$ma2 m=$mm2"; exit 2 }
if ($rg1f2 -ne $expRg1film) { Write-Output "RG1_FILM_MUTATED_DURING_SETUP $rg1f2"; exit 2 }
if ($rg2f2 -ne $expRg2film) { Write-Output "RG2_FILM_MUTATED_DURING_SETUP $rg2f2"; exit 2 }
if ($exrg12 -ne $expExitRg1) { Write-Output "EXIT_RG1_MUTATED_DURING_SETUP $exrg12"; exit 2 }
if ($exrg22 -ne $expExitRg2) { Write-Output "EXIT_RG2_MUTATED_DURING_SETUP $exrg22"; exit 2 }
if ($rg1w2 -ne $expRg1work) { Write-Output "RG1_WORK_MUTATED_DURING_SETUP $rg1w2"; exit 2 }
if ($rg2w2 -ne $expRg2work) { Write-Output "RG2_WORK_MUTATED_DURING_SETUP $rg2w2"; exit 2 }
if ($wrg1 -ne $expRg1film) { Write-Output "W_REF_RG1_SHA_MISMATCH $wrg1"; exit 2 }
if ($wrg2 -ne $expRg2film) { Write-Output "W_REF_RG2_SHA_MISMATCH $wrg2"; exit 2 }

Write-Output ("VALIDATE_SHA=" + (Get-Sha256 "$W\_runner\validate_exit.ps1"))
Write-Output ("PROMPT_SHA=" + (Get-Sha256 "$W\logs\prompt_STITCH.txt"))
Write-Output ("RUNNER_SHA=" + (Get-Sha256 "$W\_runner\run_codex_stitch.ps1"))
Write-Output ("SETUP_SHA=" + (Get-Sha256 "$Stage\setup_stitch.ps1"))
Write-Output ("G5SCRIPT_SHA=" + (Get-Sha256 "$W\ref\run_live_playback.py"))
Write-Output ("W_REF_RG1_SHA=" + $wrg1)
Write-Output ("W_REF_RG2_SHA=" + $wrg2)
Write-Output 'SETUP_OK'
