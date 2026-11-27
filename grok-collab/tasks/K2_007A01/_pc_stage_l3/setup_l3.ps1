# Install 007 L3 tree from _l3_stage + verified refs. Does not start Blender.
# New dir W; stop if W exists and is non-empty. Verify frozen SHA before and after.
$ErrorActionPreference='Stop'
$Stage='C:\Users\Administrator\k2_replica\_l3_stage'
$W='C:\Users\Administrator\k2_replica\K2_007A01_layout_l3'
$L2='C:\Users\Administrator\k2_replica\K2_007A01_layout_l2'
$G1='C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1'
$G2='C:\Users\Administrator\k2_replica\K2_007A01_greybox_g2'
$M='C:\Users\Administrator\k2_scn01\v3e_r9_build'
function Get-Sha256($f){ (Get-FileHash $f -Algorithm SHA256).Hash.ToLower() }

$expA='9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'
$expM='17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
$expG2='51c235352017ca3fba1b5a20accc2367dcbfe223273cc3498e1dbef723a27a6d'
$expG2film='e5e4faeeab6788c8c8f955f401ca1744fc16908da9b5db922e08058ef2473d15'
$expG1film='182246d2c166a437b4adb8778a13d127475814cf6309ad90fcb2c65fce36168b'
$expG1='9d1bff579aa08d5e84d758da98bf09eb6115703e78819cd66603e406f7c44c92'
$expRef='2bcd92ac3923ec8585099c152d9ae6d2967934519b8fdefaa20bcc72b65fa79f'
$expShot='8b98815278b989dc6160c0447bef08c35127e88c76d380cc42850f1335bde200'
$expTile='6693bdaae65dd225dbfc5c95c6cec4ef01923ab7e0fce44ca034a171b1202481'
$expBrief='9df1ba0342b01ace35fa57ea3b8f8062d28e8d098c8609d22f71f6041479fd6d'
$expAgents='0b557dc3de500a39318b863997141d89a509b2423734806f58363bfa5723acfc'
$expK2='6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505'

Write-Output '=== SETUP PRE-SHA ==='
$ma=Get-Sha256 "$M\K2_SCN01_assembled_v3e_r9.blend"
$mm=Get-Sha256 "$M\K2_SCN01_modules_v3e_r9.blend"
$g2b=Get-Sha256 "$G2\work\K2_007A01_greybox_g2.blend"
$g2f=Get-Sha256 "$G2\out\K2_007A01_g2_S05-S06.mp4"
$g1f=Get-Sha256 "$G1\out\K2_007A01_g1_S01-S04.mp4"
$g1b=Get-Sha256 "$G1\work\K2_007A01_greybox_g1.blend"
Write-Output ("mother_assembled=$ma")
Write-Output ("mother_modules=$mm")
Write-Output ("g2_work=$g2b")
Write-Output ("g2_film=$g2f")
Write-Output ("g1_film=$g1f")
Write-Output ("g1_work=$g1b")
if ($ma -ne $expA -or $mm -ne $expM) { Write-Output "MOTHER_SHA_MISMATCH a=$ma m=$mm"; exit 2 }
if ($g2b -ne $expG2) { Write-Output "G2_WORK_SHA_MISMATCH $g2b"; exit 2 }
if ($g2f -ne $expG2film) { Write-Output "G2_FILM_SHA_MISMATCH $g2f"; exit 2 }
if ($g1f -ne $expG1film) { Write-Output "G1_FILM_SHA_MISMATCH $g1f"; exit 2 }
if ($g1b -ne $expG1) { Write-Output "G1_WORK_SHA_MISMATCH $g1b"; exit 2 }
Write-Output 'PRE_SHA_OK'

if (Test-Path "$W\RUNNING.lock") { Write-Output 'L3_LOCK_EXISTS'; exit 1 }
if (Test-Path $W) {
  $existing = @(Get-ChildItem -LiteralPath $W -Force -ErrorAction SilentlyContinue)
  if ($existing.Count -gt 0) { Write-Output ('L3_DIR_EXISTS_NONEMPTY count=' + $existing.Count); exit 1 }
  Write-Output 'L3_DIR_EXISTS_EMPTY'
}

foreach ($p in @(
  "$W\_runner","$W\_mcp\state","$W\_rules","$W\ref\l2","$W\logs","$W\work\assets","$W\qa","$W\out\compare"
)) { New-Item -ItemType Directory -Force -Path $p | Out-Null }

Copy-Item "$Stage\BRIEF.md" "$W\BRIEF.md" -Force
Copy-Item "$Stage\TASK.md" "$W\TASK.md" -Force
Copy-Item "$Stage\AGENTS.md" "$W\_rules\AGENTS.md" -Force
Copy-Item "$Stage\K2.md" "$W\_rules\K2.md" -Force
Copy-Item "$Stage\run_codex_l3.ps1" "$W\_runner\run_codex_l3.ps1" -Force
Copy-Item "$Stage\validate_exit.ps1" "$W\_runner\validate_exit.ps1" -Force
Copy-Item "$Stage\launch.ps1" "$W\_runner\launch.ps1" -Force
Copy-Item "$Stage\launch_if_free.ps1" "$W\_runner\launch_if_free.ps1" -Force
Copy-Item "$Stage\pre.ps1" "$W\_mcp\pre.ps1" -Force
Copy-Item "$Stage\post.ps1" "$W\_mcp\post.ps1" -Force
Copy-Item "$Stage\start_host.ps1" "$W\_mcp\start_host.ps1" -Force
Copy-Item "$Stage\stop_host.ps1" "$W\_mcp\stop_host.ps1" -Force
Copy-Item "$Stage\mcp_blender.cmd" "$W\_mcp\mcp_blender.cmd" -Force
Copy-Item "$Stage\mcp_bg_host.py" "$W\_mcp\mcp_bg_host.py" -Force
Copy-Item "$Stage\prompt_L3.txt" "$W\logs\prompt_L3.txt" -Force
Copy-Item "$Stage\check_header.ps1" "$W\_runner\check_header.ps1" -Force
Copy-Item "$Stage\wait_header.ps1" "$W\_runner\wait_header.ps1" -Force

$b=Get-Sha256 "$W\BRIEF.md"; if ($b -ne $expBrief) { Write-Output "BRIEF_SHA_MISMATCH $b"; exit 2 }
$a=Get-Sha256 "$W\_rules\AGENTS.md"; if ($a -ne $expAgents) { Write-Output "AGENTS_SHA_MISMATCH $a"; exit 2 }
$k=Get-Sha256 "$W\_rules\K2.md"; if ($k -ne $expK2) { Write-Output "K2_SHA_MISMATCH $k"; exit 2 }
Write-Output ("BRIEF_OK $b")
Write-Output ("AGENTS_OK $a")
Write-Output ("K2_OK $k")
Write-Output ("TASK_SHA=" + (Get-Sha256 "$W\TASK.md"))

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

# Do not capture Copy-Verified (it writes REF_OK dest from=source to stdout).
Copy-Verified @(
  "$L2\ref\1614_20260917-150825.mp4",
  "$G1\ref\1614_20260917-150825.mp4",
  "$G2\ref\1614_20260917-150825.mp4"
) "$W\ref\1614_20260917-150825.mp4" $expRef

Copy-Verified @(
  "$L2\out\K2_007A01_shotlist.json",
  "$G2\ref\K2_007A01_shotlist.json",
  "$G1\ref\K2_007A01_shotlist.json"
) "$W\ref\l2\K2_007A01_shotlist.json" $expShot

Copy-Verified @(
  "$L2\out\K2_007A01_tile_note.md",
  "$G2\ref\K2_007A01_tile_note.md",
  "$G1\ref\K2_007A01_tile_note.md"
) "$W\ref\l2\K2_007A01_tile_note.md" $expTile

$src="$G2\work\K2_007A01_greybox_g2.blend"
$dest="$W\work\K2_007A01_layout_l3.blend"
Copy-Item -LiteralPath $src -Destination $dest -Force
$got=Get-Sha256 $dest
if ($got -ne $expG2) { Write-Output "L3_COPY_SHA_MISMATCH $got"; exit 2 }
Write-Output ("WORK_COPY_OK $got")

$g2mod="$G2\work\K2_SCN01_modules_v3e_r9.blend"
if (Test-Path $g2mod) {
  Copy-Item -LiteralPath $g2mod -Destination "$W\work\K2_SCN01_modules_v3e_r9.blend" -Force
  Write-Output ("MODULES_COPY_SHA=" + (Get-Sha256 "$W\work\K2_SCN01_modules_v3e_r9.blend"))
}

$c18Src="$G2\work\assets\C18"
$c18Dest="$W\work\assets\C18"
if (Test-Path $c18Src) {
  if (Test-Path $c18Dest) { Remove-Item -LiteralPath $c18Dest -Recurse -Force }
  New-Item -ItemType Directory -Force "$W\work\assets" | Out-Null
  Copy-Item -LiteralPath $c18Src -Destination $c18Dest -Recurse -Force
  Write-Output ("C18_COPIED from=" + $c18Src)
} else { Write-Output 'WARN_C18_NOT_COPIED' }

$afterAssets=Get-Sha256 $dest
if ($afterAssets -ne $expG2) { Write-Output "BLEND_SHA_CHANGED_AFTER_ASSETS $afterAssets"; exit 2 }

Write-Output '=== SETUP POST-SHA ==='
$ma2=Get-Sha256 "$M\K2_SCN01_assembled_v3e_r9.blend"
$mm2=Get-Sha256 "$M\K2_SCN01_modules_v3e_r9.blend"
$g2b2=Get-Sha256 "$G2\work\K2_007A01_greybox_g2.blend"
$g2f2=Get-Sha256 "$G2\out\K2_007A01_g2_S05-S06.mp4"
$g1f2=Get-Sha256 "$G1\out\K2_007A01_g1_S01-S04.mp4"
$g1b2=Get-Sha256 "$G1\work\K2_007A01_greybox_g1.blend"
Write-Output ("mother_assembled=$ma2")
Write-Output ("mother_modules=$mm2")
Write-Output ("g2_work=$g2b2")
Write-Output ("g2_film=$g2f2")
Write-Output ("g1_film=$g1f2")
Write-Output ("g1_work=$g1b2")
Write-Output ("l3_work=" + (Get-Sha256 $dest))
if ($ma2 -ne $expA -or $mm2 -ne $expM) { Write-Output "MOTHER_SHA_MUTATED_DURING_SETUP a=$ma2 m=$mm2"; exit 2 }
if ($g2b2 -ne $expG2) { Write-Output "G2_WORK_MUTATED_DURING_SETUP $g2b2"; exit 2 }
if ($g2f2 -ne $expG2film) { Write-Output "G2_FILM_MUTATED_DURING_SETUP $g2f2"; exit 2 }
if ($g1f2 -ne $expG1film) { Write-Output "G1_FILM_MUTATED_DURING_SETUP $g1f2"; exit 2 }
if ($g1b2 -ne $expG1) { Write-Output "G1_WORK_MUTATED_DURING_SETUP $g1b2"; exit 2 }

Write-Output ("VALIDATE_SHA=" + (Get-Sha256 "$W\_runner\validate_exit.ps1"))
Write-Output ("PROMPT_SHA=" + (Get-Sha256 "$W\logs\prompt_L3.txt"))
Write-Output ("RUNNER_SHA=" + (Get-Sha256 "$W\_runner\run_codex_l3.ps1"))
Write-Output 'SETUP_OK'
