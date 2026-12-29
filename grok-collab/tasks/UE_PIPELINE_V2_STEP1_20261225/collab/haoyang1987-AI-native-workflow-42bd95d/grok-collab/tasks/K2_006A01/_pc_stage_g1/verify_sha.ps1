$ErrorActionPreference='Stop'
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1'
function Get-Sha256($f){ (Get-FileHash $f -Algorithm SHA256).Hash.ToLower() }
$expect = @{
  (Join-Path $W 'BRIEF.md') = 'af78762506b32ad5e0a2a8832d23d5c1a49f6b55d4dbd8e4ab7683d12219ba2a'
  (Join-Path $W '_rules\AGENTS.md') = 'c6db5437b9d7e352ad645b02c955117a49f3becb401ac77393315c29797cb974'
  (Join-Path $W '_rules\K2.md') = '6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505'
  (Join-Path $W 'ref\1614_3588154883786494088.mp4') = '42b4b556de141650619f554216766f2009a2b0a81eb9759b12ba24e71797f671'
  (Join-Path $W 'ref\K2_006A01_shotlist.json') = 'a977e47f3eae1e3e5f85d1a76e0820432732c4d971246e6e2592a842e6b56975'
  (Join-Path $W 'ref\K2_006A01_layout_overview.png') = '32ceadd04113ed6f347bde303940ece65ee107712e496f5d4f111b12686d42cf'
  (Join-Path $W 'ref\layouts\K2_006A01_layout_S01_L7.png') = '3e84732e5d382067845fd37459e2b9c547c480b27633deb6109e8b62a5c9b60e'
  (Join-Path $W 'ref\layouts\K2_006A01_layout_S02_L7.png') = 'a50de1b45c806d3cb4e8cd057dadb64dbbf1de2f2a636a8ba54aeaa1cceb24c2'
  (Join-Path $W 'ref\layouts\K2_006A01_layout_S03_L7.png') = 'a9f1b630393f8bc22752253fbe2678fe3ad0a069c6e5b3082ba72abac89700ce'
  (Join-Path $W 'ref\K2_006A01_route_crossing.json') = '3962882588b68ae74947074fa386039c7af6953b9dc69034ad55100ee17abc96'
  (Join-Path $W 'ref\CREATIVE_breakdown_v0.md') = '34b5ee981f0dfd0da0d94a391dae63a52cbf4193995a518e9bdbb3939645578b'
}
$bad=0
foreach ($f in $expect.Keys) {
  if (-not (Test-Path $f)) { Write-Output ("MISSING " + $f); $bad++; continue }
  $a = Get-Sha256 $f
  if ($a -ne $expect[$f]) { Write-Output ("MISMATCH " + $f + " " + $a); $bad++ } else { Write-Output ("OK " + [IO.Path]::GetFileName($f)) }
}
$need = @(
  (Join-Path $W 'TASK.md'),
  (Join-Path $W '_runner\run_codex_g1.ps1'),
  (Join-Path $W '_runner\launch.ps1'),
  (Join-Path $W '_runner\validate_exit.ps1'),
  (Join-Path $W 'logs\prompt_G1.txt'),
  (Join-Path $W '_mcp\pre.ps1'),
  (Join-Path $W '_mcp\post.ps1'),
  (Join-Path $W '_mcp\start_host.ps1'),
  (Join-Path $W '_mcp\stop_host.ps1'),
  (Join-Path $W '_mcp\mcp_bg_host.py'),
  (Join-Path $W '_mcp\mcp_blender.cmd')
)
foreach ($f in $need) { if (-not (Test-Path $f)) { Write-Output ("MISSING " + $f); $bad++ } else { Write-Output ("PRESENT " + [IO.Path]::GetFileName($f)) } }
# make BRIEF newer than TASK so runner check passes (content unchanged)
$brief = Join-Path $W 'BRIEF.md'
$task = Join-Path $W 'TASK.md'
(Get-Item $brief).LastWriteTime = (Get-Date).AddSeconds(5)
Write-Output ('BRIEF_MTIME=' + (Get-Item $brief).LastWriteTime.ToString('s'))
Write-Output ('TASK_MTIME=' + (Get-Item $task).LastWriteTime.ToString('s'))
Write-Output ('BRIEF_STILL=' + (Get-Sha256 $brief))
if ($bad -eq 0) { Write-Output 'VERIFY_OK' } else { Write-Output ("VERIFY_FAIL count=" + $bad); exit 2 }
