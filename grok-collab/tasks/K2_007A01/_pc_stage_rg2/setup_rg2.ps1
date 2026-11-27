# Install 007 RG2 tree from _rg2_stage + verified RG1 work copy and L3 refs. Does not start Blender.
# New dir W; stop if W exists and is non-empty. Verify frozen SHA before and after.
# Does NOT write RUNNING.lock (the runner writes it after launch, with PID and heartbeat).
# Must not write into layout_l2 / layout_l3 / greybox_g1 / greybox_g2 / rerender_rg1.
$ErrorActionPreference='Stop'
$Stage='C:\Users\Administrator\k2_replica\_rg2_stage'
$W='C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg2'
$RG1='C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1'
$L3='C:\Users\Administrator\k2_replica\K2_007A01_layout_l3'
$L2='C:\Users\Administrator\k2_replica\K2_007A01_layout_l2'
$G1='C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1'
$G2='C:\Users\Administrator\k2_replica\K2_007A01_greybox_g2'
$M='C:\Users\Administrator\k2_scn01\v3e_r9_build'
function Get-Sha256($f){ (Get-FileHash $f -Algorithm SHA256).Hash.ToLower() }

$expA='9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'
$expM='17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
$expSrc='c7c796e05353c1f546da7c7b0acf9af71e917a8b01950e4e92f5620e2aa001d0'
$expL3='b1df2dc80afbc9f258bcf1e9b67711e6a72a4760cef4e8167e55a48ecc2a8fa5'
$expG2film='e5e4faeeab6788c8c8f955f401ca1744fc16908da9b5db922e08058ef2473d15'
$expG1film='182246d2c166a437b4adb8778a13d127475814cf6309ad90fcb2c65fce36168b'
$expRef='2bcd92ac3923ec8585099c152d9ae6d2967934519b8fdefaa20bcc72b65fa79f'
$expCam='1423b2bef3edadac12df51d34e0e20524afa41b697ab1ada7b08c11dc8411681'
$expSquad='82e98117b09c688b96e5d831f591a56383e327ad1a5cb48f681962420a1a7282'
$expHorde='a9e7259a50f6e00ea1125c7ba24a5b22ce435909701c6d3a1799744ac7bc740d'
$expExitL3='9f827a0ce1c39d9e3dc18661307100fe6a6dc56e06898bdf3f291d799f742d84'
$expCorridor='35197a5d9e5e3ff0def936c04baf1e229dd1de65097c8695bb5620117fd883c2'
$expBrief='bfca21be23d21b5676e34aa6d7bf51bb04b478f4bae2cd95494f8447879190ca'
$expAgents='0b557dc3de500a39318b863997141d89a509b2423734806f58363bfa5723acfc'
$expK2='6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505'
$expTask='ab17fdafca83bdffc617ae7668a9abd9e2c1def79a8c28cf1bafc5ccbad6f68e'
$expCamEnd='ee238505b997b88ea3d413eb6186fb8f288010e918f0267c8e32572c6c97d135'
$expExitRg1='6ce55548de41547ad55526e63dc22c1eee4fa849bd0cd713ffe9a0ab45906699'
$expRg1film='8f3a4aed5adb31d9c5972aa3cee10f5039addd772a9e9e6db58efc6904b333bf'

Write-Output '=== SETUP PRE-SHA ==='
$ma=Get-Sha256 "$M\K2_SCN01_assembled_v3e_r9.blend"
$mm=Get-Sha256 "$M\K2_SCN01_modules_v3e_r9.blend"
$src=Get-Sha256 "$RG1\work\K2_007A01_rerender_rg1.blend"
$l3w=Get-Sha256 "$L3\work\K2_007A01_layout_l3.blend"
$g2f=Get-Sha256 "$G2\out\K2_007A01_g2_S05-S06.mp4"
$g1f=Get-Sha256 "$G1\out\K2_007A01_g1_S01-S04.mp4"
$camend=Get-Sha256 "$RG1\qa\camera_end_16s.json"
$exrg1=Get-Sha256 "$RG1\EXIT_RG1.json"
$rg1f=Get-Sha256 "$RG1\out\K2_007A01_rg1_S01-S04.mp4"
Write-Output ("mother_assembled=$ma")
Write-Output ("mother_modules=$mm")
Write-Output ("rg1_work=$src")
Write-Output ("l3_work=$l3w")
Write-Output ("g2_film=$g2f")
Write-Output ("g1_film=$g1f")
Write-Output ("camera_end_16s=$camend")
Write-Output ("exit_rg1=$exrg1")
Write-Output ("rg1_film=$rg1f")
if ($ma -ne $expA -or $mm -ne $expM) { Write-Output "MOTHER_SHA_MISMATCH a=$ma m=$mm"; exit 2 }
if ($src -ne $expSrc) { Write-Output "RG1_SRC_SHA_MISMATCH $src"; exit 2 }
if ($l3w -ne $expL3) { Write-Output "L3_WORK_SHA_MISMATCH $l3w"; exit 2 }
if ($g2f -ne $expG2film) { Write-Output "G2_FILM_SHA_MISMATCH $g2f"; exit 2 }
if ($g1f -ne $expG1film) { Write-Output "G1_FILM_SHA_MISMATCH $g1f"; exit 2 }
if ($camend -ne $expCamEnd) { Write-Output "CAMERA_END_SHA_MISMATCH $camend"; exit 2 }
if ($exrg1 -ne $expExitRg1) { Write-Output "EXIT_RG1_SHA_MISMATCH $exrg1"; exit 2 }
if ($rg1f -ne $expRg1film) { Write-Output "RG1_FILM_SHA_MISMATCH $rg1f"; exit 2 }
Write-Output 'PRE_SHA_OK'

if (Test-Path "$W\RUNNING.lock") { Write-Output 'RG2_LOCK_EXISTS'; exit 1 }
if (Test-Path "$RG1\RUNNING.lock") { Write-Output 'RG1_LOCK_EXISTS_NOT_TOUCHING'; exit 1 }
if (Test-Path $W) {
  $existing = @(Get-ChildItem -LiteralPath $W -Force -ErrorAction SilentlyContinue)
  if ($existing.Count -gt 0) { Write-Output ('RG2_DIR_EXISTS_NONEMPTY count=' + $existing.Count); exit 1 }
  Write-Output 'RG2_DIR_EXISTS_EMPTY'
}

foreach ($p in @(
  "$W\_runner","$W\_mcp\state","$W\_rules","$W\ref\l3","$W\ref\rg1","$W\logs","$W\work\assets","$W\qa","$W\out\compare"
)) { New-Item -ItemType Directory -Force -Path $p | Out-Null }

Copy-Item "$Stage\BRIEF.md" "$W\BRIEF.md" -Force
Copy-Item "$Stage\TASK.md" "$W\TASK.md" -Force
Copy-Item "$Stage\AGENTS.md" "$W\_rules\AGENTS.md" -Force
Copy-Item "$Stage\K2.md" "$W\_rules\K2.md" -Force
Copy-Item "$Stage\run_codex_rg2.ps1" "$W\_runner\run_codex_rg2.ps1" -Force
Copy-Item "$Stage\validate_exit.ps1" "$W\_runner\validate_exit.ps1" -Force
Copy-Item "$Stage\launch.ps1" "$W\_runner\launch.ps1" -Force
Copy-Item "$Stage\launch_if_free.ps1" "$W\_runner\launch_if_free.ps1" -Force
Copy-Item "$Stage\pre.ps1" "$W\_mcp\pre.ps1" -Force
Copy-Item "$Stage\post.ps1" "$W\_mcp\post.ps1" -Force
Copy-Item "$Stage\start_host.ps1" "$W\_mcp\start_host.ps1" -Force
Copy-Item "$Stage\stop_host.ps1" "$W\_mcp\stop_host.ps1" -Force
Copy-Item "$Stage\mcp_blender.cmd" "$W\_mcp\mcp_blender.cmd" -Force
Copy-Item "$Stage\mcp_bg_host.py" "$W\_mcp\mcp_bg_host.py" -Force
Copy-Item "$Stage\prompt_RG2.txt" "$W\logs\prompt_RG2.txt" -Force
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
        Write-Output ("REF_OK " + $dest + " from=" + $c)
        return $c
      } else {
        Write-Output ("REF_SHA_SKIP " + $c + " " + $s)
      }
    }
  }
  throw ("REF_MISSING_OR_MISMATCH dest=" + $dest + " tried=" + ($cands -join ' | '))
}

Copy-Verified @(
  "$L3\ref\1614_20260917-150825.mp4",
  "$L2\ref\1614_20260917-150825.mp4",
  "$G1\ref\1614_20260917-150825.mp4",
  "$G2\ref\1614_20260917-150825.mp4",
  "$RG1\ref\1614_20260917-150825.mp4"
) "$W\ref\1614_20260917-150825.mp4" $expRef

Copy-Verified @("$L3\qa\camera_plan.json") "$W\ref\l3\camera_plan.json" $expCam
Copy-Verified @("$L3\qa\squad_timeline.json") "$W\ref\l3\squad_timeline.json" $expSquad
Copy-Verified @("$L3\qa\horde_plan.json") "$W\ref\l3\horde_plan.json" $expHorde
Copy-Verified @("$L3\EXIT_L3.json") "$W\ref\l3\EXIT_L3.json" $expExitL3
Copy-Verified @("$L3\qa\corridor_edits.json") "$W\ref\l3\corridor_edits.json" $expCorridor
Copy-Verified @("$RG1\qa\camera_end_16s.json") "$W\ref\rg1\camera_end_16s.json" $expCamEnd
Copy-Verified @("$RG1\EXIT_RG1.json") "$W\ref\rg1\EXIT_RG1.json" $expExitRg1

$srcPath="$RG1\work\K2_007A01_rerender_rg1.blend"
$dest="$W\work\K2_007A01_rerender_rg2.blend"
Copy-Item -LiteralPath $srcPath -Destination $dest -Force
$got=Get-Sha256 $dest
if ($got -ne $expSrc) { Write-Output "RG2_COPY_SHA_MISMATCH $got"; exit 2 }
Write-Output ("WORK_COPY_OK $got")

$rg1mod="$RG1\work\K2_SCN01_modules_v3e_r9.blend"
if (Test-Path $rg1mod) {
  Copy-Item -LiteralPath $rg1mod -Destination "$W\work\K2_SCN01_modules_v3e_r9.blend" -Force
  Write-Output ("MODULES_COPY_SHA=" + (Get-Sha256 "$W\work\K2_SCN01_modules_v3e_r9.blend"))
}

$c18Src="$RG1\work\assets\C18"
$c18Dest="$W\work\assets\C18"
if (Test-Path $c18Src) {
  if (Test-Path $c18Dest) { Remove-Item -LiteralPath $c18Dest -Recurse -Force }
  New-Item -ItemType Directory -Force "$W\work\assets" | Out-Null
  Copy-Item -LiteralPath $c18Src -Destination $c18Dest -Recurse -Force
  Write-Output ("C18_COPIED from=" + $c18Src)
} else { Write-Output 'WARN_C18_NOT_COPIED' }

$afterAssets=Get-Sha256 $dest
if ($afterAssets -ne $expSrc) { Write-Output "BLEND_SHA_CHANGED_AFTER_ASSETS $afterAssets"; exit 2 }

Write-Output '=== SETUP POST-SHA ==='
$ma2=Get-Sha256 "$M\K2_SCN01_assembled_v3e_r9.blend"
$mm2=Get-Sha256 "$M\K2_SCN01_modules_v3e_r9.blend"
$src2=Get-Sha256 "$RG1\work\K2_007A01_rerender_rg1.blend"
$l3w2=Get-Sha256 "$L3\work\K2_007A01_layout_l3.blend"
$g2f2=Get-Sha256 "$G2\out\K2_007A01_g2_S05-S06.mp4"
$g1f2=Get-Sha256 "$G1\out\K2_007A01_g1_S01-S04.mp4"
$cam2=Get-Sha256 "$L3\qa\camera_plan.json"
$sq2=Get-Sha256 "$L3\qa\squad_timeline.json"
$ho2=Get-Sha256 "$L3\qa\horde_plan.json"
$ex2=Get-Sha256 "$L3\EXIT_L3.json"
$camend2=Get-Sha256 "$RG1\qa\camera_end_16s.json"
$exrg12=Get-Sha256 "$RG1\EXIT_RG1.json"
$rg1f2=Get-Sha256 "$RG1\out\K2_007A01_rg1_S01-S04.mp4"
Write-Output ("mother_assembled=$ma2")
Write-Output ("mother_modules=$mm2")
Write-Output ("rg1_work=$src2")
Write-Output ("l3_work=$l3w2")
Write-Output ("g2_film=$g2f2")
Write-Output ("g1_film=$g1f2")
Write-Output ("rg2_work=" + (Get-Sha256 $dest))
if ($ma2 -ne $expA -or $mm2 -ne $expM) { Write-Output "MOTHER_SHA_MUTATED_DURING_SETUP a=$ma2 m=$mm2"; exit 2 }
if ($src2 -ne $expSrc) { Write-Output "RG1_SRC_MUTATED_DURING_SETUP $src2"; exit 2 }
if ($l3w2 -ne $expL3) { Write-Output "L3_WORK_MUTATED_DURING_SETUP $l3w2"; exit 2 }
if ($g2f2 -ne $expG2film) { Write-Output "G2_FILM_MUTATED_DURING_SETUP $g2f2"; exit 2 }
if ($g1f2 -ne $expG1film) { Write-Output "G1_FILM_MUTATED_DURING_SETUP $g1f2"; exit 2 }
if ($cam2 -ne $expCam) { Write-Output "L3_CAMERA_MUTATED_DURING_SETUP $cam2"; exit 2 }
if ($sq2 -ne $expSquad) { Write-Output "L3_SQUAD_MUTATED_DURING_SETUP $sq2"; exit 2 }
if ($ho2 -ne $expHorde) { Write-Output "L3_HORDE_MUTATED_DURING_SETUP $ho2"; exit 2 }
if ($ex2 -ne $expExitL3) { Write-Output "L3_EXIT_MUTATED_DURING_SETUP $ex2"; exit 2 }
if ($camend2 -ne $expCamEnd) { Write-Output "CAMERA_END_MUTATED_DURING_SETUP $camend2"; exit 2 }
if ($exrg12 -ne $expExitRg1) { Write-Output "EXIT_RG1_MUTATED_DURING_SETUP $exrg12"; exit 2 }
if ($rg1f2 -ne $expRg1film) { Write-Output "RG1_FILM_MUTATED_DURING_SETUP $rg1f2"; exit 2 }

Write-Output ("VALIDATE_SHA=" + (Get-Sha256 "$W\_runner\validate_exit.ps1"))
Write-Output ("PROMPT_SHA=" + (Get-Sha256 "$W\logs\prompt_RG2.txt"))
Write-Output ("RUNNER_SHA=" + (Get-Sha256 "$W\_runner\run_codex_rg2.ps1"))
Write-Output ("G5SCRIPT_SHA=" + (Get-Sha256 "$W\ref\run_live_playback.py"))
Write-Output ("WORK_COPY_SHA=" + (Get-Sha256 $dest))
Write-Output 'SETUP_OK'
