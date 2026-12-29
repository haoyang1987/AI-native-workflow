$ErrorActionPreference = 'Stop'
$Parent = 'C:\Users\Administrator\Documents\Codex\2026-11-29'
$Workdir = Join-Path $Parent '006_workflow_v2_impl_v1_3_effect'
$PayloadZip = Join-Path $Parent '006_workflow_v2_impl_v1_3_effect_payload.zip'
$SetupLog = Join-Path $Parent 'setup_impl_v1_3_effect.log'
function Log-Line {
  param([string]$Message)
  $line = (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz') + ' ' + $Message
  Add-Content -LiteralPath $SetupLog -Value $line -Encoding UTF8
}
if (-not (Test-Path -LiteralPath $Parent)) {
  New-Item -ItemType Directory -Path $Parent | Out-Null
}
Log-Line 'BEGIN_SETUP'
$logon = @(Get-Process -Name LogonUI -ErrorAction SilentlyContinue)
Log-Line ('LogonUI_count=' + $logon.Count)
if ($logon.Count -gt 0) { throw 'LogonUI present; refuse to setup or unlock' }
if (-not (Test-Path -LiteralPath $PayloadZip)) { throw "payload zip missing: $PayloadZip" }
if (Test-Path -LiteralPath $Workdir) {
  $existing = @(Get-ChildItem -LiteralPath $Workdir -Force -ErrorAction SilentlyContinue)
  if ($existing.Count -gt 0) { throw "workdir already exists and is not empty: $Workdir" }
} else {
  New-Item -ItemType Directory -Path $Workdir | Out-Null
}
Add-Type -AssemblyName System.IO.Compression.FileSystem
[System.IO.Compression.ZipFile]::ExtractToDirectory($PayloadZip, $Workdir)
$py = Join-Path $Workdir 'runner\python-embed\python.exe'
if (-not (Test-Path -LiteralPath $py)) { throw "portable python missing after extract: $py" }
$brief = Join-Path $Workdir 'BRIEF_IMPLEMENT_v1_3_EFFECT.md'
if (-not (Test-Path -LiteralPath $brief)) { throw 'BRIEF missing after extract' }
Log-Line ('WORKDIR_READY=' + $Workdir)
Log-Line 'END_SETUP'
Set-Content -LiteralPath (Join-Path $Parent 'setup_impl_v1_3_effect_ok.txt') -Value 'OK' -Encoding UTF8
