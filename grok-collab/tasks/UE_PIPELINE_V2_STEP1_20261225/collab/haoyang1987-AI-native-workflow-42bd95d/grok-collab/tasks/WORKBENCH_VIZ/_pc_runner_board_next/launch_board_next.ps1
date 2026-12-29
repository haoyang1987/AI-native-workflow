# Launch BOARD_NEXT runner. Does not touch 006 workdirs.
$ErrorActionPreference = 'Continue'
$seg = 'C:\Users\Administrator\codex-runs\board_next'
$logdir = Join-Path $seg 'runner\logs'
New-Item -ItemType Directory -Force -Path $logdir | Out-Null
$snap = Join-Path $logdir 'rollout_snapshot_before.txt'
$sessRoot = 'C:\Users\Administrator\.codex\sessions'
$lines = @()
if (Test-Path -LiteralPath $sessRoot) {
  Get-ChildItem -Path $sessRoot -Filter 'rollout-*.jsonl' -Recurse -ErrorAction SilentlyContinue | ForEach-Object {
    $lines += ('{0}|{1}|{2}' -f $_.FullName, $_.Length, $_.LastWriteTime.ToString('yyyy-MM-ddTHH:mm:ss'))
  }
}
Set-Content -LiteralPath $snap -Value $lines -Encoding UTF8
Write-Output ('SNAPSHOT_COUNT=' + $lines.Count)

$runner = Join-Path $seg 'runner\run_board_next.ps1'
if (-not (Test-Path -LiteralPath $runner)) { Write-Output 'FAIL RUNNER_MISSING'; exit 2 }
$p = Start-Process -FilePath 'powershell.exe' -ArgumentList @('-NoProfile','-ExecutionPolicy','Bypass','-File',$runner) -WorkingDirectory $seg -WindowStyle Hidden -PassThru
Set-Content -LiteralPath (Join-Path $logdir 'launcher.pid') -Value $p.Id -Encoding ASCII
Write-Output ('LAUNCHED runner_pid=' + $p.Id + ' start=' + (Get-Date).ToString('yyyy-MM-ddTHH:mm:ss+08:00'))
exit 0
