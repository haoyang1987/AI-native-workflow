$ErrorActionPreference = 'Stop'
$Work = 'C:\Users\Administrator\Documents\Codex\2026-12-01\007_impl_codex_007p01'
$Out = Join-Path 'C:\Users\Administrator\Documents\Codex\2026-12-01\_payload_007_impl_codex_007p01' 'inventory_impl_codex_007p01.txt'
$lock = Join-Path $Work 'RUNNING_IMPL_CODEX_007P01.lock'
$exited = Join-Path $Work 'RUNNING_IMPL_CODEX_007P01.lock.exited'
if ((Test-Path -LiteralPath $lock) -and -not (Test-Path -LiteralPath $exited)) {
  Copy-Item -LiteralPath $lock -Destination $exited
  Write-Output 'WROTE_LOCK_EXITED'
} elseif (Test-Path -LiteralPath $exited) {
  Write-Output 'LOCK_EXITED_ALREADY_EXISTS'
}
$lines = New-Object System.Collections.Generic.List[string]
$lines.Add('===== INVENTORY ' + (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz') + ' =====')
Get-ChildItem -LiteralPath $Work -Recurse -File -ErrorAction SilentlyContinue | ForEach-Object {
  $rel = $_.FullName.Substring($Work.Length).TrimStart('\')
  $h = (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLower()
  $m = $_.LastWriteTime.ToString('yyyy-MM-ddTHH:mm:sszzz')
  $lines.Add($h + '  ' + $_.Length + '  ' + $m + '  ' + $rel)
}
$lines | Set-Content -LiteralPath $Out -Encoding UTF8
Get-Content -LiteralPath $Out
