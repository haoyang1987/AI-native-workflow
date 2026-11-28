$ErrorActionPreference = 'Stop'
$base = 'C:\Users\Administrator\Documents\Codex\2026-11-28\006_v1.3_desktop_verify'
$src = Join-Path $base 'capture_r6'
$dst = Join-Path $base 'capture_r6_pass1'
if (-not (Test-Path -LiteralPath $src)) { throw 'capture_r6 missing' }
if (-not (Test-Path -LiteralPath $dst)) {
  New-Item -ItemType Directory -Force -Path $dst | Out-Null
}
# copy files and subdirs without deleting anything
Get-ChildItem -LiteralPath $src -Force | ForEach-Object {
  $out = Join-Path $dst $_.Name
  Copy-Item -LiteralPath $_.FullName -Destination $out -Recurse -Force
  Write-Host ('copied ' + $_.Name)
}
Write-Host ('PASS1_BACKUP_OK dest=' + $dst)
$n = @(Get-ChildItem -LiteralPath $dst -Recurse -File).Count
Write-Host ('pass1_file_count=' + $n)
