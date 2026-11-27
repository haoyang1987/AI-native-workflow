$ErrorActionPreference='Continue'
function Get-Sha256($f){ if (Test-Path -LiteralPath $f) { (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLower() } else { 'MISSING' } }

Write-Output ('NOW=' + (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'))
Write-Output ('COMPUTERNAME=' + $env:COMPUTERNAME)
Write-Output ('USERDOMAIN=' + $env:USERDOMAIN)
Write-Output ('USER=' + $env:USERNAME)

Write-Output '=== W dirs ==='
@(
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r6',
  'C:\Users\Administrator\k2_replica\_g1_flail_r6_stage',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r5',
  'C:\Users\Administrator\k2_replica\_g1_flail_r5_stage',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r4',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r3',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail'
) | ForEach-Object { Write-Output (('EXISTS=' + (Test-Path -LiteralPath $_)) + ' ' + $_) }

Write-Output '=== locks ==='
@(
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r6\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r5\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r4\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r3\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail\RUNNING.lock'
) | ForEach-Object {
  if (Test-Path -LiteralPath $_) {
    Write-Output ('LOCK_EXISTS ' + $_)
    Get-Content -LiteralPath $_ -Raw
  } else {
    Write-Output ('LOCK_ABSENT ' + $_)
  }
}

Write-Output '=== port 9876 ==='
$busy = Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue
if ($busy) {
  $busy | ForEach-Object { Write-Output ('PORT9876 state={0} addr={1} pid={2}' -f $_.State,$_.LocalAddress,$_.OwningProcess) }
} else {
  Write-Output 'PORT9876_FREE'
}

Write-Output '=== blender processes ==='
$bls = @(Get-Process -Name blender -ErrorAction SilentlyContinue)
Write-Output ('BLENDER_COUNT=' + $bls.Count)
$bls | ForEach-Object { Write-Output ('BLENDER pid={0} start={1} path={2}' -f $_.Id,$_.StartTime,$_.Path) }

Write-Output '=== leftover desktop pids ==='
foreach ($procId in @(20640,36816)) {
  $p = Get-Process -Id $procId -ErrorAction SilentlyContinue
  if ($p) { Write-Output ('FOREIGN_ALIVE name={0} id={1} start={2} path={3}' -f $p.Name,$p.Id,$p.StartTime,$p.Path) } else { Write-Output ('FOREIGN_ABSENT ' + $procId) }
}

Write-Output '=== CIM processes of interest (do not kill foreign) ==='
Get-CimInstance Win32_Process | Where-Object {
  $_.Name -match '^(blender|codex|mcp-for-blender|ffplay|ChatGPT|Echo)$' -or
  ($_.CommandLine -and $_.CommandLine -match 'g1_flail|mcp_bg_host|mcp-for-blender|K2_006A01_greybox_g1_flail|OpenAI.Codex')
} | ForEach-Object {
  Write-Output ('CIM name={0} pid={1} parent={2} exe={3} line={4}' -f $_.Name,$_.ProcessId,$_.ParentProcessId,$_.ExecutablePath,$_.CommandLine)
}

Write-Output '=== blender 5.2.4 existence (no version run) ==='
Write-Output ('EXE524=' + (Test-Path -LiteralPath 'C:\Users\Administrator\blender\blender-5.2.4-windows-x64\blender.exe'))
Write-Output ('ZIP524=' + (Test-Path -LiteralPath 'C:\Users\Administrator\blender\blender-5.2.4-windows-x64.zip'))
if (Test-Path -LiteralPath 'C:\Users\Administrator\blender\blender-5.2.4-windows-x64.zip') {
  Write-Output ('ZIP524_SHA=' + (Get-Sha256 'C:\Users\Administrator\blender\blender-5.2.4-windows-x64.zip'))
}

Write-Output '=== r5 official playback script on PC if present ==='
$pbCandidates = @(
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r5\ref\run_live_playback.py',
  'C:\Users\Administrator\k2_replica\_g1_flail_r5_stage\run_live_playback.py'
)
foreach ($pb in $pbCandidates) {
  Write-Output ('PLAYBACK ' + $pb + ' SHA=' + (Get-Sha256 $pb) + ' EXISTS=' + (Test-Path -LiteralPath $pb))
}

Write-Output 'INSPECT_PRE_DONE'
