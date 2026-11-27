$ErrorActionPreference = 'Continue'
$W = 'C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1'
function Get-Sha256([string]$p) {
  if (-not (Test-Path -LiteralPath $p)) { return 'MISSING' }
  return (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower()
}

Write-Output '=== PID 36840 DETAIL ==='
try {
  $p = Get-CimInstance Win32_Process -Filter 'ProcessId=36840'
  if ($p) {
    Write-Output ("Name=" + $p.Name)
    Write-Output ("CommandLine=" + $p.CommandLine)
    Write-Output ("CreationDate=" + $p.CreationDate)
    Write-Output ("Parent=" + $p.ParentProcessId)
  } else { Write-Output 'PID_36840_GONE' }
} catch { Write-Output ("CIM_ERR " + $_.Exception.Message) }

Write-Output '=== ANY BLENDER / MCP / CODEX (this task) ==='
Get-CimInstance Win32_Process | Where-Object {
  $_.Name -match 'blender|mcp-for-blender|codex' -or
  ($_.CommandLine -and $_.CommandLine -match 'K2_007A01_greybox_g1')
} | ForEach-Object {
  Write-Output ("PID=$($_.ProcessId) Name=$($_.Name) Parent=$($_.ParentProcessId) CL=$($_.CommandLine)")
}

Write-Output '=== EXIT evidence paths ==='
$exit = Join-Path $W 'EXIT_G1.json'
if (Test-Path -LiteralPath $exit) {
  $j = Get-Content -LiteralPath $exit -Raw -Encoding UTF8 | ConvertFrom-Json
  Write-Output ("result=" + $j.result)
  Write-Output ("session=" + $j.session)
  Write-Output ("stage=" + $j.stage)
  if ($j.reason) { Write-Output ("reason=" + $j.reason) }
  if ($j.fail_reason) { Write-Output ("fail_reason=" + $j.fail_reason) }
  $j.PSObject.Properties.Name | ForEach-Object { Write-Output ("KEY=" + $_) }
  if ($j.evidence) {
    $j.evidence | ForEach-Object {
      $p = $_.path
      $exists = Test-Path -LiteralPath $p
      $sha = if ($exists) { Get-Sha256 $p } else { 'MISSING' }
      Write-Output ("EV`t$($_.check)`t$p`t$($_.sha256)`texists=$exists`trehash=$sha")
    }
  }
}

Write-Output '=== QA / OUT / ROOT KEY FILES ==='
$dirs = @(
  (Join-Path $W 'qa'),
  (Join-Path $W 'out'),
  (Join-Path $W 'logs')
)
Get-ChildItem -LiteralPath $W -File | ForEach-Object {
  Write-Output ("ROOT`t$($_.Name)`t$($_.Length)`t$(Get-Sha256 $_.FullName)")
}
foreach ($d in $dirs) {
  if (Test-Path -LiteralPath $d) {
    Get-ChildItem -LiteralPath $d -Recurse -File | ForEach-Object {
      $rel = $_.FullName.Substring($W.Length+1)
      Write-Output ("FILE`t$rel`t$($_.Length)`t$(Get-Sha256 $_.FullName)")
    }
  }
}
Write-Output 'DONE'
