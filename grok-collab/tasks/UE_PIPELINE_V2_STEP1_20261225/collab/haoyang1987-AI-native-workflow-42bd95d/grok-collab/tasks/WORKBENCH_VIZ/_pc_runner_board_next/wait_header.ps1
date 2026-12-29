# Wait up to 180s for HEADER from runner flag or new rollout. Read-only besides this script's console.
$ErrorActionPreference = 'Continue'
$seg = 'C:\Users\Administrator\codex-runs\board_next'
$logdir = Join-Path $seg 'runner\logs'
$flag = Join-Path $logdir 'HEADER_OK.txt'
$rlog = Join-Path $logdir 'board_next.runner.log'
$snap = Join-Path $logdir 'rollout_snapshot_before.txt'
$forbidden = '01a21738-2150-7820-a0f6-b8f0ae06db6e'
$wantModel = 'gpt-6.2-astra'
$wantEffort = 'max'
$wantTier = 'default'
$known = @{}
if (Test-Path -LiteralPath $snap) {
  Get-Content -LiteralPath $snap | ForEach-Object {
    $n = ($_ -split '\|')[0]
    if ($n) { $known[$n] = $true }
  }
}
$deadline = (Get-Date).AddSeconds(180)
function Show-Tail([string]$path, [int]$n) {
  if (Test-Path -LiteralPath $path) {
    Write-Output ('--- tail ' + $path + ' ---')
    Get-Content -LiteralPath $path -Tail $n -ErrorAction SilentlyContinue
  } else { Write-Output ('MISSING ' + $path) }
}
while ((Get-Date) -lt $deadline) {
  if (Test-Path -LiteralPath $flag) {
    Write-Output 'FLAG_PRESENT'
    Get-Content -LiteralPath $flag -Raw
  }
  $newFiles = @()
  $root = 'C:\Users\Administrator\.codex\sessions'
  if (Test-Path -LiteralPath $root) {
    Get-ChildItem -Path $root -Filter 'rollout-*.jsonl' -Recurse -ErrorAction SilentlyContinue | ForEach-Object {
      if ($_.Name -match $forbidden) { return }
      if (-not $known.ContainsKey($_.FullName)) { $newFiles += $_ }
    }
  }
  foreach ($f in $newFiles) {
    Write-Output ('NEW_ROLLOUT ' + $f.FullName + ' len=' + $f.Length)
    $raw = $null
    try { $raw = [System.IO.File]::ReadAllText($f.FullName) } catch {}
    if ($raw) {
      $mm=''; $me=''; $tier=''; $sid=''
      if ($f.Name -match '(01[0-9a-f]{6}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})') { $sid = $Matches[1] }
      if ($raw -match '"model"\s*:\s*"(gpt-[^"]+)"') { $mm = $Matches[1] }
      if ($raw -match '"reasoning_effort"\s*:\s*"([^"]+)"') { $me = $Matches[1] }
      if ($raw -match '"service_tier"\s*:\s*"([^"]+)"') { $tier = $Matches[1] }
      $ours = ($raw -match 'board_next')
      Write-Output ("PARSE session=$sid model=$mm effort=$me tier=$tier ours=$ours")
      if ($mm -and $me -and $ours) {
        if ($mm -eq $wantModel -and $me -eq $wantEffort -and ((-not $tier) -or $tier -eq $wantTier)) {
          Write-Output ("HEADER_VERIFIED session=$sid model=$mm reasoning_effort=$me service_tier=$tier path=$($f.FullName)")
          Show-Tail $rlog 30
          if (Test-Path -LiteralPath $flag) { Write-Output 'RUNNER_FLAG_YES'; Get-Content -LiteralPath $flag }
          else { Write-Output 'RUNNER_FLAG_NO' }
          exit 0
        } else {
          Write-Output ("HEADER_MISMATCH session=$sid model=$mm effort=$me tier=$tier")
          Show-Tail $rlog 40
          exit 2
        }
      }
    }
  }
  Start-Sleep -Seconds 5
}
Write-Output 'WAIT_TIMEOUT_180S'
Show-Tail $rlog 40
Show-Tail (Join-Path $logdir 'codex_r1.stdout.log') 20
Show-Tail (Join-Path $logdir 'codex_r1.stderr.log') 20
if (Test-Path -LiteralPath (Join-Path $logdir 'launcher.pid')) { Write-Output ('launcher.pid=' + (Get-Content (Join-Path $logdir 'launcher.pid') -Raw)) }
Get-Process -Id (Get-Content (Join-Path $logdir 'launcher.pid')) -ErrorAction SilentlyContinue | ForEach-Object { Write-Output ('runner_alive pid=' + $_.Id + ' name=' + $_.ProcessName) }
exit 1
