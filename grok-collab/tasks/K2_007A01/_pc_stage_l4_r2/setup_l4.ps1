# Install 007 L4 r2 tree from _l4_r2_stage + verified refs. Does not start Blender.
# New dir W; stop if W exists and is non-empty. Verify frozen SHA before and after.
$ErrorActionPreference='Stop'
$Stage='C:\Users\Administrator\k2_replica\_l4_r2_stage'
$W='C:\Users\Administrator\k2_replica\K2_007A01_layout_l4_r2'
$RG2='C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg2'
$L3='C:\Users\Administrator\k2_replica\K2_007A01_layout_l3'
$L2='C:\Users\Administrator\k2_replica\K2_007A01_layout_l2'
$L4R1='C:\Users\Administrator\k2_replica\K2_007A01_layout_l4'
$ST='C:\Users\Administrator\k2_replica\K2_007A01_stitch'
$M='C:\Users\Administrator\k2_scn01\v3e_r9_build'
function Get-Sha256($f){ (Get-FileHash $f -Algorithm SHA256).Hash.ToLower() }

$expA='9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'
$expM='17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
$expRG2='f5b286bb8123a8df76e6d87086dd4c8118ac78fa3f32813e4962e6b2e4750174'
$expCam='1423b2bef3edadac12df51d34e0e20524afa41b697ab1ada7b08c11dc8411681'
$expSquad='82e98117b09c688b96e5d831f591a56383e327ad1a5cb48f681962420a1a7282'
$expExitL3='9f827a0ce1c39d9e3dc18661307100fe6a6dc56e06898bdf3f291d799f742d84'
$expRG2film='0ee243796a9e2d4dd8bfdec131b2e64534f02be861a643aa1718b44d3d852c61'
$expExitRG2='b61b25b7c559cd4bd35d52f93904b808f111e792b07dee6c1f491173bb6f75ef'
$expFull='2a1c82f0b319922c5ab62d8c0ac9abb04fae84901a1ab2cfb5561d486d05c169'
$expRef='2bcd92ac3923ec8585099c152d9ae6d2967934519b8fdefaa20bcc72b65fa79f'
$expShot='8b98815278b989dc6160c0447bef08c35127e88c76d380cc42850f1335bde200'
$expTile='6693bdaae65dd225dbfc5c95c6cec4ef01923ab7e0fce44ca034a171b1202481'
$expAgents='96e8dd079231c590b9d494a7b146a2a330f23c538e1bf9edadc9d28e4b6ed733'
$expK2='6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505'
$expBrief='4a1d55c0b0e0d4db87727dd360243c3c7fd41aaecde1958954b8be470b8547ba'
$expTask='3ade8f748d2087193098ef3f7541dc0a02076e00852a4baf1642084d81b57619'
$expCreative='34b5ee981f0dfd0da0d94a391dae63a52cbf4193995a518e9bdbb3939645578b'
$expTimeline='640d45486b15fa1424502d2d17f8015f17816c885f7336b9bb7770be6872df1f'
$expContact='b2ad55e17be7c9c0d2a319512ce8fcdfc897a3ff6ee52811ef140bb95f0ede18'

Write-Output '=== SETUP PRE-SHA ==='
$ma=Get-Sha256 "$M\K2_SCN01_assembled_v3e_r9.blend"
$mm=Get-Sha256 "$M\K2_SCN01_modules_v3e_r9.blend"
$rg2b=Get-Sha256 "$RG2\work\K2_007A01_rerender_rg2.blend"
$rg2f=Get-Sha256 "$RG2\out\K2_007A01_rg2_S05-S06.mp4"
$exrg2=Get-Sha256 "$RG2\EXIT_RG2.json"
$cam=Get-Sha256 "$L3\qa\camera_plan.json"
$sq=Get-Sha256 "$L3\qa\squad_timeline.json"
$exl3=Get-Sha256 "$L3\EXIT_L3.json"
$full=Get-Sha256 "$ST\out\K2_007A01_full_0-26.mp4"
Write-Output ("mother_assembled=$ma")
Write-Output ("mother_modules=$mm")
Write-Output ("rg2_work=$rg2b")
Write-Output ("rg2_film=$rg2f")
Write-Output ("exit_rg2=$exrg2")
Write-Output ("l3_camera_plan=$cam")
Write-Output ("l3_squad=$sq")
Write-Output ("exit_l3=$exl3")
Write-Output ("full_0_26=$full")
if ($ma -ne $expA -or $mm -ne $expM) { Write-Output "MOTHER_SHA_MISMATCH a=$ma m=$mm"; exit 2 }
if ($rg2b -ne $expRG2) { Write-Output "RG2_WORK_SHA_MISMATCH $rg2b"; exit 2 }
if ($rg2f -ne $expRG2film) { Write-Output "RG2_FILM_SHA_MISMATCH $rg2f"; exit 2 }
if ($exrg2 -ne $expExitRG2) { Write-Output "EXIT_RG2_SHA_MISMATCH $exrg2"; exit 2 }
if ($cam -ne $expCam) { Write-Output "L3_CAMERA_PLAN_SHA_MISMATCH $cam"; exit 2 }
if ($sq -ne $expSquad) { Write-Output "L3_SQUAD_SHA_MISMATCH $sq"; exit 2 }
if ($exl3 -ne $expExitL3) { Write-Output "EXIT_L3_SHA_MISMATCH $exl3"; exit 2 }
if ($full -ne $expFull) { Write-Output "FULL_0_26_SHA_MISMATCH $full"; exit 2 }
Write-Output 'PRE_SHA_OK'

if (Test-Path "$W\RUNNING.lock") { Write-Output 'L4_R2_LOCK_EXISTS'; exit 1 }
if (Test-Path $W) {
  $existing = @(Get-ChildItem -LiteralPath $W -Force -ErrorAction SilentlyContinue)
  if ($existing.Count -gt 0) { Write-Output ('L4_R2_DIR_EXISTS_NONEMPTY count=' + $existing.Count); exit 1 }
  Write-Output 'L4_R2_DIR_EXISTS_EMPTY'
}

foreach ($p in @(
  "$W\_runner","$W\_mcp\state","$W\_rules","$W\ref\l2","$W\ref\l3","$W\ref\l4_r1","$W\logs","$W\work\assets","$W\qa","$W\out\compare"
)) { New-Item -ItemType Directory -Force -Path $p | Out-Null }

Copy-Item "$Stage\BRIEF.md" "$W\BRIEF.md" -Force
Copy-Item "$Stage\TASK.md" "$W\TASK.md" -Force
Copy-Item "$Stage\AGENTS.md" "$W\_rules\AGENTS.md" -Force
Copy-Item "$Stage\K2.md" "$W\_rules\K2.md" -Force
Copy-Item "$Stage\run_codex_l4.ps1" "$W\_runner\run_codex_l4.ps1" -Force
Copy-Item "$Stage\validate_exit.ps1" "$W\_runner\validate_exit.ps1" -Force
Copy-Item "$Stage\launch.ps1" "$W\_runner\launch.ps1" -Force
Copy-Item "$Stage\launch_if_free.ps1" "$W\_runner\launch_if_free.ps1" -Force
Copy-Item "$Stage\pre.ps1" "$W\_mcp\pre.ps1" -Force
Copy-Item "$Stage\post.ps1" "$W\_mcp\post.ps1" -Force
Copy-Item "$Stage\start_host.ps1" "$W\_mcp\start_host.ps1" -Force
Copy-Item "$Stage\stop_host.ps1" "$W\_mcp\stop_host.ps1" -Force
Copy-Item "$Stage\mcp_blender.cmd" "$W\_mcp\mcp_blender.cmd" -Force
Copy-Item "$Stage\mcp_bg_host.py" "$W\_mcp\mcp_bg_host.py" -Force
Copy-Item "$Stage\prompt_L4.txt" "$W\logs\prompt_L4.txt" -Force
Copy-Item "$Stage\check_header.ps1" "$W\_runner\check_header.ps1" -Force
Copy-Item "$Stage\wait_header.ps1" "$W\_runner\wait_header.ps1" -Force

$b=Get-Sha256 "$W\BRIEF.md"; if ($b -ne $expBrief) { Write-Output "BRIEF_SHA_MISMATCH $b"; exit 2 }
$tk=Get-Sha256 "$W\TASK.md"; if ($tk -ne $expTask) { Write-Output "TASK_SHA_MISMATCH $tk"; exit 2 }
$a=Get-Sha256 "$W\_rules\AGENTS.md"; if ($a -ne $expAgents) { Write-Output "AGENTS_SHA_MISMATCH $a"; exit 2 }
$k=Get-Sha256 "$W\_rules\K2.md"; if ($k -ne $expK2) { Write-Output "K2_SHA_MISMATCH $k"; exit 2 }
Write-Output ("BRIEF_OK $b")
Write-Output ("TASK_OK $tk")
Write-Output ("AGENTS_OK $a")
Write-Output ("K2_OK $k")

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
  "$L4R1\ref\1614_20260917-150825.mp4"
) "$W\ref\1614_20260917-150825.mp4" $expRef

Copy-Verified @(
  "$Stage\ref_pack\CREATIVE_breakdown_v0.md",
  "$L2\ref\CREATIVE_breakdown_v0.md",
  "$L3\ref\CREATIVE_breakdown_v0.md"
) "$W\ref\CREATIVE_breakdown_v0.md" $expCreative

Copy-Verified @(
  "$Stage\ref_pack\K2_007A01_shotlist.json",
  "$L3\ref\l2\K2_007A01_shotlist.json",
  "$L2\out\K2_007A01_shotlist.json",
  "$L2\K2_007A01_shotlist.json"
) "$W\ref\l2\K2_007A01_shotlist.json" $expShot

Copy-Verified @(
  "$Stage\ref_pack\K2_007A01_tile_note.md",
  "$L3\ref\l2\K2_007A01_tile_note.md",
  "$L2\out\K2_007A01_tile_note.md",
  "$L2\K2_007A01_tile_note.md"
) "$W\ref\l2\K2_007A01_tile_note.md" $expTile

Copy-Verified @("$L3\qa\camera_plan.json") "$W\ref\l3\camera_plan.json" $expCam
Copy-Verified @("$L3\qa\squad_timeline.json") "$W\ref\l3\squad_timeline.json" $expSquad
Copy-Verified @("$L3\EXIT_L3.json") "$W\ref\l3\EXIT_L3.json" $expExitL3
Copy-Verified @("$ST\out\K2_007A01_full_0-26.mp4") "$W\ref\K2_007A01_full_0-26.mp4" $expFull
Copy-Verified @("$RG2\out\K2_007A01_rg2_S05-S06.mp4") "$W\ref\K2_007A01_rg2_S05-S06.mp4" $expRG2film
Copy-Verified @("$RG2\EXIT_RG2.json") "$W\ref\EXIT_RG2.json" $expExitRG2

Copy-Verified @(
  "$Stage\ref_pack\ref_timeline_26-end.json",
  "$L4R1\qa\ref_timeline_26-end.json"
) "$W\ref\l4_r1\ref_timeline_26-end.json" $expTimeline

Copy-Verified @(
  "$Stage\ref_pack\ref_contact_26-end.png",
  "$L4R1\qa\ref_contact_26-end.png"
) "$W\ref\l4_r1\ref_contact_26-end.png" $expContact

$src="$RG2\work\K2_007A01_rerender_rg2.blend"
$dest="$W\work\K2_007A01_layout_l4_r2.blend"
Copy-Item -LiteralPath $src -Destination $dest -Force
$got=Get-Sha256 $dest
if ($got -ne $expRG2) { Write-Output "L4_R2_COPY_SHA_MISMATCH $got"; exit 2 }
Write-Output ("WORK_COPY_OK $got")

$g2mod="$RG2\work\K2_SCN01_modules_v3e_r9.blend"
if (Test-Path $g2mod) {
  Copy-Item -LiteralPath $g2mod -Destination "$W\work\K2_SCN01_modules_v3e_r9.blend" -Force
  $modsha=Get-Sha256 "$W\work\K2_SCN01_modules_v3e_r9.blend"
  Write-Output ("MODULES_COPY_SHA=" + $modsha)
  if ($modsha -ne $expM) { Write-Output "MODULES_COPY_SHA_MISMATCH $modsha"; exit 2 }
}

$c18Src="$RG2\work\assets\C18"
$c18Dest="$W\work\assets\C18"
if (Test-Path $c18Src) {
  if (Test-Path $c18Dest) { Remove-Item -LiteralPath $c18Dest -Recurse -Force }
  New-Item -ItemType Directory -Force "$W\work\assets" | Out-Null
  Copy-Item -LiteralPath $c18Src -Destination $c18Dest -Recurse -Force
  Write-Output ("C18_COPIED from=" + $c18Src)
} else { Write-Output 'WARN_C18_NOT_COPIED' }

$afterAssets=Get-Sha256 $dest
if ($afterAssets -ne $expRG2) { Write-Output "BLEND_SHA_CHANGED_AFTER_ASSETS $afterAssets"; exit 2 }

Write-Output '=== SETUP POST-SHA ==='
$ma2=Get-Sha256 "$M\K2_SCN01_assembled_v3e_r9.blend"
$mm2=Get-Sha256 "$M\K2_SCN01_modules_v3e_r9.blend"
$rg2b2=Get-Sha256 "$RG2\work\K2_007A01_rerender_rg2.blend"
$rg2f2=Get-Sha256 "$RG2\out\K2_007A01_rg2_S05-S06.mp4"
$full2=Get-Sha256 "$ST\out\K2_007A01_full_0-26.mp4"
$cam2=Get-Sha256 "$L3\qa\camera_plan.json"
Write-Output ("mother_assembled=$ma2")
Write-Output ("mother_modules=$mm2")
Write-Output ("rg2_work=$rg2b2")
Write-Output ("rg2_film=$rg2f2")
Write-Output ("full_0_26=$full2")
Write-Output ("l3_camera_plan=$cam2")
Write-Output ("l4_r2_work=" + (Get-Sha256 $dest))
if ($ma2 -ne $expA -or $mm2 -ne $expM) { Write-Output "MOTHER_SHA_MUTATED_DURING_SETUP a=$ma2 m=$mm2"; exit 2 }
if ($rg2b2 -ne $expRG2) { Write-Output "RG2_WORK_MUTATED_DURING_SETUP $rg2b2"; exit 2 }
if ($rg2f2 -ne $expRG2film) { Write-Output "RG2_FILM_MUTATED_DURING_SETUP $rg2f2"; exit 2 }
if ($full2 -ne $expFull) { Write-Output "FULL_0_26_MUTATED_DURING_SETUP $full2"; exit 2 }
if ($cam2 -ne $expCam) { Write-Output "L3_CAMERA_MUTATED_DURING_SETUP $cam2"; exit 2 }

Write-Output ("VALIDATE_SHA=" + (Get-Sha256 "$W\_runner\validate_exit.ps1"))
Write-Output ("PROMPT_SHA=" + (Get-Sha256 "$W\logs\prompt_L4.txt"))
Write-Output ("RUNNER_SHA=" + (Get-Sha256 "$W\_runner\run_codex_l4.ps1"))
Write-Output 'SETUP_OK'
