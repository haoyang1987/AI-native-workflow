# Install G1_PHYS tree from _g1_phys_stage + verified refs. Does not start Blender or copy the work blend (pre.ps1 does that).
$ErrorActionPreference='Stop'
$Stage='C:\Users\Administrator\k2_replica\_g1_phys_stage'
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys'
$G1='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1'
$G2='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2'
$G3='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3'
$L1='C:\Users\Administrator\k2_replica\K2_006A01_layout_r1'
function Get-Sha256($f){ (Get-FileHash $f -Algorithm SHA256).Hash.ToLower() }
if (Test-Path "$W\RUNNING.lock") { Write-Output 'PHYS_LOCK_EXISTS'; exit 1 }
foreach ($p in @(
  "$W\_runner","$W\_mcp\state","$W\_rules","$W\ref\layouts","$W\logs","$W\work","$W\qa","$W\out\compare"
)) { New-Item -ItemType Directory -Force -Path $p | Out-Null }

Copy-Item "$Stage\BRIEF.md" "$W\BRIEF.md" -Force
Copy-Item "$Stage\TASK.md" "$W\TASK.md" -Force
Copy-Item "$Stage\AGENTS.md" "$W\_rules\AGENTS.md" -Force
Copy-Item "$Stage\K2.md" "$W\_rules\K2.md" -Force
Copy-Item "$Stage\run_codex_g1_phys.ps1" "$W\_runner\run_codex_g1_phys.ps1" -Force
Copy-Item "$Stage\validate_exit.ps1" "$W\_runner\validate_exit.ps1" -Force
Copy-Item "$Stage\launch.ps1" "$W\_runner\launch.ps1" -Force
Copy-Item "$Stage\launch_if_free.ps1" "$W\_runner\launch_if_free.ps1" -Force
Copy-Item "$Stage\pre.ps1" "$W\_mcp\pre.ps1" -Force
Copy-Item "$Stage\post.ps1" "$W\_mcp\post.ps1" -Force
Copy-Item "$Stage\start_host.ps1" "$W\_mcp\start_host.ps1" -Force
Copy-Item "$Stage\stop_host.ps1" "$W\_mcp\stop_host.ps1" -Force
Copy-Item "$Stage\mcp_blender.cmd" "$W\_mcp\mcp_blender.cmd" -Force
Copy-Item "$Stage\mcp_bg_host.py" "$W\_mcp\mcp_bg_host.py" -Force
Copy-Item "$Stage\prompt_G1_PHYS.txt" "$W\logs\prompt_G1_PHYS.txt" -Force
Copy-Item "$Stage\check_header.ps1" "$W\_runner\check_header.ps1" -Force
Copy-Item "$Stage\wait_header.ps1" "$W\_runner\wait_header.ps1" -Force

$expBrief='766d08edb5740dc3be0a814ac1909b103687a5b85e154ab789ee3ba22333f1bb'
$expAgents='c6db5437b9d7e352ad645b02c955117a49f3becb401ac77393315c29797cb974'
$expK2='6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505'
$b=Get-Sha256 "$W\BRIEF.md"; if ($b -ne $expBrief) { Write-Output "BRIEF_SHA_MISMATCH $b"; exit 2 }
$a=Get-Sha256 "$W\_rules\AGENTS.md"; if ($a -ne $expAgents) { Write-Output "AGENTS_SHA_MISMATCH $a"; exit 2 }
$k=Get-Sha256 "$W\_rules\K2.md"; if ($k -ne $expK2) { Write-Output "K2_SHA_MISMATCH $k"; exit 2 }
Write-Output ("BRIEF_OK $b")
Write-Output ("AGENTS_OK $a")
Write-Output ("K2_OK $k")

# Touch BRIEF mtime only (bytes/SHA unchanged) so it is newer than TASK.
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

Copy-Verified @(
  "$G3\ref\1614_3588154883786494088.mp4",
  "$G2\ref\1614_3588154883786494088.mp4",
  "$G1\ref\1614_3588154883786494088.mp4",
  "$Stage\ref\1614_3588154883786494088.mp4"
) "$W\ref\1614_3588154883786494088.mp4" '42b4b556de141650619f554216766f2009a2b0a81eb9759b12ba24e71797f671'

Copy-Verified @(
  "$G3\ref\CREATIVE_breakdown_v0.md",
  "$G2\ref\CREATIVE_breakdown_v0.md",
  "$G1\ref\CREATIVE_breakdown_v0.md",
  "$Stage\ref\CREATIVE_breakdown_v0.md"
) "$W\ref\CREATIVE_breakdown_v0.md" '34b5ee981f0dfd0da0d94a391dae63a52cbf4193995a518e9bdbb3939645578b'

Copy-Verified @(
  "$G1\ref\K2_006A01_shotlist.json",
  "$G1\ref\layouts\K2_006A01_shotlist.json",
  "$G3\ref\K2_006A01_shotlist.json",
  "$G3\ref\layouts\K2_006A01_shotlist.json",
  "$L1\K2_006A01_shotlist.json",
  "$Stage\ref\K2_006A01_shotlist.json"
) "$W\ref\K2_006A01_shotlist.json" 'a977e47f3eae1e3e5f85d1a76e0820432732c4d971246e6e2592a842e6b56975'
Copy-Item "$W\ref\K2_006A01_shotlist.json" "$W\ref\layouts\K2_006A01_shotlist.json" -Force

$layouts = @{
  'K2_006A01_layout_overview.png'='32ceadd04113ed6f347bde303940ece65ee107712e496f5d4f111b12686d42cf'
  'K2_006A01_layout_S01_L7.png'='3e84732e5d382067845fd37459e2b9c547c480b27633deb6109e8b62a5c9b60e'
  'K2_006A01_layout_S02_L7.png'='a50de1b45c806d3cb4e8cd057dadb64dbbf1de2f2a636a8ba54aeaa1cceb24c2'
  'K2_006A01_layout_S03_L7.png'='a9f1b630393f8bc22752253fbe2678fe3ad0a069c6e5b3082ba72abac89700ce'
}
foreach ($name in $layouts.Keys) {
  Copy-Verified @(
    "$G1\ref\layouts\$name","$G1\ref\$name",
    "$G3\ref\layouts\$name","$G3\ref\$name",
    "$G2\ref\layouts\$name","$G2\ref\$name",
    "$L1\$name","$L1\layouts\$name",
    "$Stage\ref\layouts\$name","$Stage\ref\$name"
  ) "$W\ref\layouts\$name" $layouts[$name]
  Copy-Item "$W\ref\layouts\$name" "$W\ref\$name" -Force
}

Copy-Verified @(
  "$G1\ref\K2_006A01_route_crossing.json",
  "$G1\ref\layouts\K2_006A01_route_crossing.json",
  "$G3\ref\K2_006A01_route_crossing.json",
  "$G3\ref\layouts\K2_006A01_route_crossing.json",
  "$L1\qa\K2_006A01_route_crossing.json",
  "$L1\K2_006A01_route_crossing.json",
  "$Stage\ref\K2_006A01_route_crossing.json"
) "$W\ref\K2_006A01_route_crossing.json" '3962882588b68ae74947074fa386039c7af6953b9dc69034ad55100ee17abc96'
Copy-Item "$W\ref\K2_006A01_route_crossing.json" "$W\ref\layouts\K2_006A01_route_crossing.json" -Force

# Old G1 film for contrast only; do not treat as the new film camera.
Copy-Verified @(
  "$G1\out\K2_006A01_g1_L7.mp4",
  "$Stage\ref\old_g1\K2_006A01_g1_L7.mp4"
) "$W\ref\old_g1\K2_006A01_g1_L7.mp4" '045c162b59936ea0d7e3dc4c4cc1b2c68d22147675232b0bca62fd68ac0df7c7'

Write-Output ("VALIDATE_SHA=" + (Get-Sha256 "$W\_runner\validate_exit.ps1"))
Write-Output ("PROMPT_SHA=" + (Get-Sha256 "$W\logs\prompt_G1_PHYS.txt"))
Write-Output 'SETUP_OK'
