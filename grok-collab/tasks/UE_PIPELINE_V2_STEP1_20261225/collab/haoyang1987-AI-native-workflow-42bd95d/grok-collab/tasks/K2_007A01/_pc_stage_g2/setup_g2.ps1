# Install 007 G2 tree from _g2_stage + verified refs. Does not start Blender or copy the work blend (pre.ps1 does that).
$ErrorActionPreference='Stop'
$Stage='C:\Users\Administrator\k2_replica\_g2_stage'
$W='C:\Users\Administrator\k2_replica\K2_007A01_greybox_g2'
$L2='C:\Users\Administrator\k2_replica\K2_007A01_layout_l2'
$G1='C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1'
function Get-Sha256($f){ (Get-FileHash $f -Algorithm SHA256).Hash.ToLower() }
if (Test-Path "$W\RUNNING.lock") { Write-Output 'G2_LOCK_EXISTS'; exit 1 }
if (Test-Path "$G1\RUNNING.lock") { Write-Output 'G1_LOCK_EXISTS'; exit 1 }
foreach ($p in @(
  "$W\_runner","$W\_mcp\state","$W\_rules","$W\ref\layouts","$W\logs","$W\work","$W\qa","$W\out\compare"
)) { New-Item -ItemType Directory -Force -Path $p | Out-Null }

Copy-Item "$Stage\BRIEF.md" "$W\BRIEF.md" -Force
Copy-Item "$Stage\TASK.md" "$W\TASK.md" -Force
Copy-Item "$Stage\AGENTS.md" "$W\_rules\AGENTS.md" -Force
Copy-Item "$Stage\K2.md" "$W\_rules\K2.md" -Force
Copy-Item "$Stage\run_codex_g2.ps1" "$W\_runner\run_codex_g2.ps1" -Force
Copy-Item "$Stage\validate_exit.ps1" "$W\_runner\validate_exit.ps1" -Force
Copy-Item "$Stage\launch.ps1" "$W\_runner\launch.ps1" -Force
Copy-Item "$Stage\launch_if_free.ps1" "$W\_runner\launch_if_free.ps1" -Force
Copy-Item "$Stage\pre.ps1" "$W\_mcp\pre.ps1" -Force
Copy-Item "$Stage\post.ps1" "$W\_mcp\post.ps1" -Force
Copy-Item "$Stage\start_host.ps1" "$W\_mcp\start_host.ps1" -Force
Copy-Item "$Stage\stop_host.ps1" "$W\_mcp\stop_host.ps1" -Force
Copy-Item "$Stage\mcp_blender.cmd" "$W\_mcp\mcp_blender.cmd" -Force
Copy-Item "$Stage\mcp_bg_host.py" "$W\_mcp\mcp_bg_host.py" -Force
Copy-Item "$Stage\prompt_G2.txt" "$W\logs\prompt_G2.txt" -Force
Copy-Item "$Stage\check_header.ps1" "$W\_runner\check_header.ps1" -Force
Copy-Item "$Stage\wait_header.ps1" "$W\_runner\wait_header.ps1" -Force

$expBrief='1a4e14f35e1d986ec5d2d79a28b231b7753bf43022d4dd196fee1f033c9bd98e'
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
        return
      } else {
        Write-Output ("REF_SHA_SKIP " + $c + " " + $s)
      }
    }
  }
  throw ("REF_MISSING_OR_MISMATCH dest=" + $dest + " tried=" + ($cands -join ' | '))
}

Copy-Verified @("$L2\ref\1614_20260917-150825.mp4","$L2\out\1614_20260917-150825.mp4","$G1\ref\1614_20260917-150825.mp4") "$W\ref\1614_20260917-150825.mp4" '2bcd92ac3923ec8585099c152d9ae6d2967934519b8fdefaa20bcc72b65fa79f'
Copy-Verified @("$L2\ref\CREATIVE_breakdown_v0.md","$G1\ref\CREATIVE_breakdown_v0.md") "$W\ref\CREATIVE_breakdown_v0.md" '34b5ee981f0dfd0da0d94a391dae63a52cbf4193995a518e9bdbb3939645578b'
Copy-Verified @("$L2\out\K2_007A01_shotlist.json","$G1\ref\K2_007A01_shotlist.json") "$W\ref\K2_007A01_shotlist.json" '8b98815278b989dc6160c0447bef08c35127e88c76d380cc42850f1335bde200'
Copy-Item "$W\ref\K2_007A01_shotlist.json" "$W\ref\layouts\K2_007A01_shotlist.json" -Force
Copy-Verified @("$L2\out\K2_007A01_tile_note.md","$G1\ref\K2_007A01_tile_note.md") "$W\ref\K2_007A01_tile_note.md" '6693bdaae65dd225dbfc5c95c6cec4ef01923ab7e0fce44ca034a171b1202481'
Copy-Item "$W\ref\K2_007A01_tile_note.md" "$W\ref\layouts\K2_007A01_tile_note.md" -Force

$layouts = @{
  'K2_007A01_layout_overview.png'='536fbcd824ca705320efe36334b2f1d080f9192bd114f870f1b52f77af671359'
  'K2_007A01_layout_S05.png'='b0999d50c5e83b66827fae27f19bc014f45b917bbcc16f2ea4df2a64feefe995'
  'K2_007A01_layout_S06.png'='d5a1655d7dc1b60183d7228b311c2cba46d6a89196a93e28df10d60fdb9cd894'
}
foreach ($name in $layouts.Keys) {
  Copy-Verified @("$L2\out\$name","$L2\ref\layouts\$name","$L2\ref\$name","$G1\ref\layouts\$name","$G1\ref\$name") "$W\ref\layouts\$name" $layouts[$name]
  Copy-Item "$W\ref\layouts\$name" "$W\ref\$name" -Force
}

Copy-Verified @("$L2\EXIT_L2.json") "$W\ref\EXIT_L2.json" 'b026889f2bac39544f774d9908b33a67d98de4a944d16271d922d9ea194960c5'
Copy-Verified @("$L2\STATUS.md") "$W\ref\STATUS_L2.md" 'cf00dc9d7c76d99aaab0382b4aba70602677057be6a57afd1a1212d54d33b186'

# Read-only snapshot of G1 end camera (for continuity). Do not write back to G1.
if (Test-Path "$G1\qa\camera_parameters.json") {
  Copy-Item "$G1\qa\camera_parameters.json" "$W\ref\g1_camera_parameters.json" -Force
  Write-Output ("CAM_REF_SHA=" + (Get-Sha256 "$W\ref\g1_camera_parameters.json"))
}

Write-Output ("VALIDATE_SHA=" + (Get-Sha256 "$W\_runner\validate_exit.ps1"))
Write-Output ("PROMPT_SHA=" + (Get-Sha256 "$W\logs\prompt_G2.txt"))
Write-Output 'SETUP_OK'
