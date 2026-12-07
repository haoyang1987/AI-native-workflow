$ErrorActionPreference = 'Stop'
$Zip = $args[0]
if (-not $Zip) { throw 'usage: install_payload_impl_codex_007p01.ps1 <zip-path>' }
if (-not (Test-Path -LiteralPath $Zip)) { throw "zip missing: $Zip" }
$stamp = Get-Date -Format 'yyyyMMdd_HHmmss'
$ExtractRoot = 'C:\Users\Administrator\Documents\Codex\2026-12-01\_payload_007_impl_codex_007p01'
if (-not (Test-Path -LiteralPath $ExtractRoot)) {
  New-Item -ItemType Directory -Path $ExtractRoot | Out-Null
}
$Extract = Join-Path $ExtractRoot ('extracted_' + $stamp)
New-Item -ItemType Directory -Path $Extract | Out-Null
Expand-Archive -LiteralPath $Zip -DestinationPath $Extract -Force
$Setup = Join-Path $Extract 'runner\setup_workdir_impl_codex_007p01.ps1'
if (-not (Test-Path -LiteralPath $Setup)) { throw "setup script missing after extract: $Setup" }
& powershell -NoProfile -ExecutionPolicy Bypass -File $Setup $Extract
if ($LASTEXITCODE -ne 0) { throw "setup failed exit=$LASTEXITCODE" }
Write-Output ("INSTALL_OK extract=" + $Extract)
