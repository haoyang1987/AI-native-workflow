$ErrorActionPreference = 'Stop'
function Get-Sha256Lower([string]$Path) {
  return (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLower()
}
$Work = 'C:\Users\Administrator\Documents\Codex\2026-12-01\006_layout_inertia_v1_5_astra_ultra'
$Payload = $args[0]
if (-not $Payload) { throw 'usage: setup_workdir_v1_5_astra_ultra.ps1 <payload_extracted_dir>' }
$Payload = (Resolve-Path -LiteralPath $Payload).Path
if (-not (Test-Path -LiteralPath (Join-Path $Payload 'PROMPT_IMPLEMENT_v1_5_ASTRA_ULTRA.md'))) {
  throw "payload missing PROMPT: $Payload"
}
if (Test-Path -LiteralPath $Work) {
  $lock = Join-Path $Work 'RUNNING_IMPLEMENT_v1_5_ASTRA_ULTRA.lock'
  if (Test-Path -LiteralPath $lock) {
    $lk = Get-Content -LiteralPath $lock -Raw | ConvertFrom-Json
    if ($lk.pid) {
      $proc = Get-Process -Id $lk.pid -ErrorAction SilentlyContinue
      if ($proc) { throw "refuse: live lock pid $($lk.pid) already in $Work" }
    }
  }
} else {
  New-Item -ItemType Directory -Path $Work | Out-Null
}
$dirs = @(
  (Join-Path $Work 'materials'),
  (Join-Path $Work 'official'),
  (Join-Path $Work 'frames\orig'),
  (Join-Path $Work 'rules'),
  (Join-Path $Work 'runner')
)
foreach ($d in $dirs) {
  if (-not (Test-Path -LiteralPath $d)) { New-Item -ItemType Directory -Path $d | Out-Null }
}
# Copy files; never delete. Overwrite BRIEF/PROMPT/runner copies if an older draft is present.
$copies = @(
  @{ Rel = 'PROMPT_IMPLEMENT_v1_5_ASTRA_ULTRA.md'; Dest = 'PROMPT_IMPLEMENT_v1_5_ASTRA_ULTRA.md' },
  @{ Rel = 'runner\run_implement_v1_5_astra_ultra.py'; Dest = 'runner\run_implement_v1_5_astra_ultra.py' },
  @{ Rel = 'runner\start_implement_v1_5_astra_ultra.ps1'; Dest = 'runner\start_implement_v1_5_astra_ultra.ps1' }
)
Get-ChildItem -LiteralPath (Join-Path $Payload 'materials') -File | ForEach-Object {
  $copies += @{ Rel = ('materials\' + $_.Name); Dest = ('materials\' + $_.Name) }
}
Get-ChildItem -LiteralPath (Join-Path $Payload 'rules') -File | ForEach-Object {
  $copies += @{ Rel = ('rules\' + $_.Name); Dest = ('rules\' + $_.Name) }
}
Get-ChildItem -LiteralPath (Join-Path $Payload 'frames\orig') -File | ForEach-Object {
  $copies += @{ Rel = ('frames\orig\' + $_.Name); Dest = ('frames\orig\' + $_.Name) }
}
$copies += @{ Rel = 'official\006_v1.5_layout_inertia_playable.zip'; Dest = 'official\006_v1.5_layout_inertia_playable.zip' }

foreach ($c in $copies) {
  $src = Join-Path $Payload $c.Rel
  $dst = Join-Path $Work $c.Dest
  if (-not (Test-Path -LiteralPath $src)) { throw "missing payload file: $src" }
  $srcSha = Get-Sha256Lower $src
  $srcLen = (Get-Item -LiteralPath $src).Length
  Copy-Item -LiteralPath $src -Destination $dst -Force
  $dstSha = Get-Sha256Lower $dst
  $dstLen = (Get-Item -LiteralPath $dst).Length
  if ($srcSha -ne $dstSha -or $srcLen -ne $dstLen) {
    throw "copy sha/size mismatch: $($c.Dest) $srcSha/$srcLen -> $dstSha/$dstLen"
  }
  Write-Output ("copied=" + $c.Dest + " sha=" + $dstSha + " bytes=" + $dstLen)
}
# Hard-check key contract files after copy
$expect = @{
  'materials\BRIEF_IMPLEMENT_v1_5_ASTRA_ULTRA.md' = @{ sha = '5a35628f85e96971178a7d3f8ffc8ca8fe5dd1d38a982d1db4709c0d5f6f3e8e'; n = 13312 }
  'materials\FREEZE_TECH_PLAN.md' = @{ sha = '228c5d2a52943f506592e54d5f0cb42ba6a8ae627b4c1af29b3143e382c1de46'; n = 6741 }
  'official\006_v1.5_layout_inertia_playable.zip' = @{ sha = 'b27a7b4243f5e1763b730db9cff3349502e5dc761324931a3213373db859678e'; n = 11175941 }
  'rules\AGENTS.md' = @{ sha = '012d5961cc62f17d15d6b36c3348eaf467b9ebb2124ff30218d202e16d4abb70'; n = 32997 }
  'rules\START.md' = @{ sha = '8d963941ca73786278ed445d1755b62d3ba1597bde11ecda553dd9a442a6cc93'; n = 1740 }
  'rules\PLAYABLE_DEMO_WORKFLOW.md' = @{ sha = 'a9938a361cd1b88200e604f4c8baa80557f891aab4ad74cc57db0a8809459b21'; n = 10623 }
}
foreach ($k in $expect.Keys) {
  $fp = Join-Path $Work $k
  $got = Get-Sha256Lower $fp
  $n = (Get-Item -LiteralPath $fp).Length
  if ($got -ne $expect[$k].sha -or $n -ne $expect[$k].n) {
    throw "contract mismatch after copy: $k sha=$got bytes=$n"
  }
}
# Refuse if video was copied into workdir
$videoHits = Get-ChildItem -LiteralPath $Work -Recurse -File -ErrorAction SilentlyContinue | Where-Object { $_.Name -like '*.mp4' -or $_.Name -like '*1614_3588154883786494088*' }
if ($videoHits) { throw ('refusing workdir contains video bytes: ' + ($videoHits.FullName -join ';')) }
Write-Output ("SETUP_OK workdir=" + $Work)
