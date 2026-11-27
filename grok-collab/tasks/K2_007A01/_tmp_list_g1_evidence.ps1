$ErrorActionPreference = 'Continue'
$W = 'C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1'
$MotherDir = 'C:\Users\Administrator\k2_scn01\v3e_r9_build'
$L2 = 'C:\Users\Administrator\k2_replica\K2_007A01_layout_l2\work\K2_007A01_layout_l2_copy.blend'
function Get-Sha256([string]$p) {
  if (-not (Test-Path -LiteralPath $p)) { return 'MISSING' }
  return (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower()
}
function ProcAlive([int]$pidNum) {
  try { $p = Get-Process -Id $pidNum -ErrorAction Stop; return "ALIVE name=$($p.ProcessName)" } catch { return 'DEAD' }
}

Write-Output '=== PIDS ==='
Write-Output ("runner_29956=" + (ProcAlive 29956))
Write-Output ("codex_37280=" + (ProcAlive 37280))
Write-Output ("blender_36840=" + (ProcAlive 36840))
# also check known related pids from earlier
foreach ($n in @(37316,33444,35224,9440)) {
  Write-Output ("rel_$n=" + (ProcAlive $n))
}

Write-Output '=== PORT 9876 ==='
try {
  $conns = Get-NetTCPConnection -LocalAddress 127.0.0.1 -LocalPort 9876 -ErrorAction SilentlyContinue
  if ($conns) {
    $conns | ForEach-Object { Write-Output ("STATE=$($_.State) PID=$($_.OwningProcess)") }
  } else {
    Write-Output 'NO_LISTENER'
  }
} catch {
  Write-Output ("PORT_CHECK_ERR " + $_.Exception.Message)
}

Write-Output '=== LOCKS ==='
$pcLock = Join-Path $W 'RUNNING.lock'
$boxish = 'C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\RUNNING.lock'
Write-Output ("lock_exists=" + (Test-Path -LiteralPath $pcLock))
if (Test-Path -LiteralPath $pcLock) {
  Write-Output '--- lock content ---'
  Get-Content -LiteralPath $pcLock -Raw
}

Write-Output '=== TREE (depth 3, no work/assets blob) ==='
Get-ChildItem -LiteralPath $W -Recurse -File -ErrorAction SilentlyContinue |
  Where-Object { $_.FullName -notmatch '\\work\\assets\\' -and $_.FullName -notmatch '\\voided_' } |
  ForEach-Object {
    $rel = $_.FullName.Substring($W.Length+1)
    $sha = ''
    if ($_.Length -le 80MB) { $sha = Get-Sha256 $_.FullName }
    Write-Output ("{0}`t{1}`t{2}`t{3}" -f $rel, $_.Length, $_.LastWriteTime.ToString('yyyy-MM-ddTHH:mm:ss'), $sha)
  }

Write-Output '=== MOTHER / L2 ==='
$assembled = Join-Path $MotherDir 'K2_SCN01_assembled_v3e_r9.blend'
$modules = Join-Path $MotherDir 'K2_SCN01_modules_v3e_r9.blend'
Write-Output ("assembled=" + (Get-Sha256 $assembled))
Write-Output ("modules=" + (Get-Sha256 $modules))
Write-Output ("l2_copy=" + (Get-Sha256 $L2))
Write-Output 'DONE'
