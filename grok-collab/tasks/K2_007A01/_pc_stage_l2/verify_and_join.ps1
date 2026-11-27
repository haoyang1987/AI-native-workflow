$ErrorActionPreference='Stop'
$W='C:\Users\Administrator\k2_replica\K2_007A01_layout_l2'
function Get-Sha256($f){ (Get-FileHash $f -Algorithm SHA256).Hash.ToLower() }
# join video parts
$dst = Join-Path $W 'ref\1614_20260917-150825.mp4'
$parts = @(
  (Join-Path $W 'ref\v007.part00'),
  (Join-Path $W 'ref\v007.part01'),
  (Join-Path $W 'ref\v007.part02')
)
foreach ($p in $parts) { if (-not (Test-Path $p)) { throw "missing part $p" } }
$out = [IO.File]::Open($dst, [IO.FileMode]::Create, [IO.FileAccess]::Write)
try {
  foreach ($p in $parts) {
    $in = [IO.File]::OpenRead($p)
    try { $in.CopyTo($out) } finally { $in.Close() }
  }
} finally { $out.Close() }
Write-Output ('VIDEO_BYTES=' + (Get-Item $dst).Length)
Write-Output ('VIDEO_SHA=' + (Get-Sha256 $dst))
# delete parts after successful join (optional, keep until sha ok)
$expect = @{
  (Join-Path $W 'BRIEF.md') = '7d9e2c4e00245c004a3879560633d952969312d500f3b091638fa1c264ad89e7'
  (Join-Path $W '_rules\AGENTS.md') = 'c6db5437b9d7e352ad645b02c955117a49f3becb401ac77393315c29797cb974'
  (Join-Path $W '_rules\K2.md') = '6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505'
  $dst = '2bcd92ac3923ec8585099c152d9ae6d2967934519b8fdefaa20bcc72b65fa79f'
  (Join-Path $W 'ref\K2_007A01_layout_01.png') = 'cd79cbfca357ceaac8ea1300609dace4fbff0a3c59a49ef3558ae5ace1cb8d76'
  (Join-Path $W 'ref\K2_007A01_feasibility.md') = '3de7f7266766f18fffe34e6cf08fa223e054cd934b5de2a452027bbc2056d3a4'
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
  (Join-Path $W '_runner\run_codex_l2.ps1'),
  (Join-Path $W '_runner\launch.ps1'),
  (Join-Path $W '_runner\validate_exit.ps1'),
  (Join-Path $W 'logs\prompt_L2.txt'),
  (Join-Path $W '_mcp\pre.ps1'),
  (Join-Path $W '_mcp\post.ps1'),
  (Join-Path $W '_mcp\start_host.ps1'),
  (Join-Path $W '_mcp\stop_host.ps1'),
  (Join-Path $W '_mcp\mcp_bg_host.py'),
  (Join-Path $W '_mcp\mcp_blender.cmd')
)
foreach ($f in $need) { if (-not (Test-Path $f)) { Write-Output ("MISSING " + $f); $bad++ } else { Write-Output ("PRESENT " + [IO.Path]::GetFileName($f)) } }
# touch BRIEF later than TASK, content unchanged
$brief = Join-Path $W 'BRIEF.md'
$task = Join-Path $W 'TASK.md'
(Get-Item $brief).LastWriteTime = (Get-Date).AddSeconds(5)
Write-Output ('BRIEF_MTIME=' + (Get-Item $brief).LastWriteTime.ToString('s'))
Write-Output ('TASK_MTIME=' + (Get-Item $task).LastWriteTime.ToString('s'))
Write-Output ('BRIEF_STILL=' + (Get-Sha256 $brief))
if ($bad -eq 0) {
  Remove-Item $parts -ErrorAction SilentlyContinue
  Write-Output 'VERIFY_OK'
} else { Write-Output ("VERIFY_FAIL count=" + $bad); exit 2 }
