$ErrorActionPreference = 'Stop'
function Get-Sha256Lower([string]$Path) {
  return (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLower()
}
$Work = 'C:\Users\Administrator\Documents\Codex\2026-12-01\007_impl_codex_007p01'
$Payload = $args[0]
if (-not $Payload) { throw 'usage: setup_workdir_impl_codex_007p01.ps1 <payload_extracted_dir>' }
$Payload = (Resolve-Path -LiteralPath $Payload).Path
if (-not (Test-Path -LiteralPath (Join-Path $Payload 'PROMPT_IMPL_CODEX_007P01.md'))) {
  throw "payload missing PROMPT: $Payload"
}
if (Test-Path -LiteralPath $Work) {
  $lock = Join-Path $Work 'RUNNING_IMPL_CODEX_007P01.lock'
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
  (Join-Path $Work 'rules'),
  (Join-Path $Work 'runner')
)
foreach ($d in $dirs) {
  if (-not (Test-Path -LiteralPath $d)) { New-Item -ItemType Directory -Path $d | Out-Null }
}
$copies = @(
  @{ Rel = 'PROMPT_IMPL_CODEX_007P01.md'; Dest = 'PROMPT_IMPL_CODEX_007P01.md' },
  @{ Rel = 'runner\run_impl_codex_007p01.py'; Dest = 'runner\run_impl_codex_007p01.py' },
  @{ Rel = 'runner\start_impl_codex_007p01.ps1'; Dest = 'runner\start_impl_codex_007p01.ps1' }
)
Get-ChildItem -LiteralPath (Join-Path $Payload 'materials') -File | ForEach-Object {
  $copies += @{ Rel = ('materials\' + $_.Name); Dest = ('materials\' + $_.Name) }
}
Get-ChildItem -LiteralPath (Join-Path $Payload 'rules') -File | ForEach-Object {
  $copies += @{ Rel = ('rules\' + $_.Name); Dest = ('rules\' + $_.Name) }
}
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
$expect = @{
  'materials\BRIEF_IMPL_007P01.md' = @{ sha = 'b2bfb68fe53a6b7820f4c1f4efe43e64daed214cdc61196d32d334ddc4faaf90'; n = 8192 }
  'materials\TECH_PLAN_007P01.md' = @{ sha = '919ffd39dc4a3f78bd92d48324010075a43d7b061b6596f67b54d7f58acfdcc1'; n = 37818 }
  'materials\FREEZE_TECH_PLAN_007P01.md' = @{ sha = '74175674bd3d0eeb3e5ca3f5a056b4e1a132b1b58ff8ab867f37379d426327dc'; n = 2069 }
  'materials\CREATIVE_PLAN.md' = @{ sha = '7b75bc6a91fb7966cd6c6919eb7d429ee0c016bdfef3013f8aacb570b5463cb1'; n = 20469 }
  'rules\START.md' = @{ sha = '8d963941ca73786278ed445d1755b62d3ba1597bde11ecda553dd9a442a6cc93'; n = 1740 }
  'rules\AGENTS.md' = @{ sha = '0545bd66bad5b5b0a911149e0fb6d83aba82540a01f0a4b4b131f2c96e6520e4'; n = 33773 }
  'rules\K2.md' = @{ sha = '6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505'; n = 2884 }
  'rules\PLAYABLE_DEMO_WORKFLOW.md' = @{ sha = '474a1539392743cde3acc6acecf0e65c27a5ed347f8b2deb339c304ef7adeabc'; n = 12386 }
  'rules\PLAYABLE_COMMON_RULES_v1.1.html' = @{ sha = '55a9da048290a11648221d34b0e139a6e857f81c0137b478aad77fe3d72ae00a'; n = 9602 }
}
$promptFp = Join-Path $Work 'PROMPT_IMPL_CODEX_007P01.md'
$promptSha = Get-Sha256Lower $promptFp
$promptN = (Get-Item -LiteralPath $promptFp).Length
if ($promptSha -ne 'ccdb6e0efc5da7e0397404095012e890518192af74c3886251456796d924491b' -or $promptN -ne 9199) {
  throw "contract mismatch after copy: PROMPT_IMPL_CODEX_007P01.md sha=$promptSha bytes=$promptN"
}
foreach ($k in $expect.Keys) {
  $fp = Join-Path $Work $k
  $got = Get-Sha256Lower $fp
  $n = (Get-Item -LiteralPath $fp).Length
  if ($got -ne $expect[$k].sha -or $n -ne $expect[$k].n) {
    throw "contract mismatch after copy: $k sha=$got bytes=$n"
  }
}
$videoHits = Get-ChildItem -LiteralPath $Work -Recurse -File -ErrorAction SilentlyContinue | Where-Object { $_.Extension -in '.mp4','.mov','.mkv','.avi' -or $_.Name -like '*1614_3588154883786494088*' -or $_.Name -like '1614_20260917*' }
if ($videoHits) { throw ('refusing workdir contains video bytes: ' + ($videoHits.FullName -join ';')) }
Write-Output ("SETUP_OK workdir=" + $Work)
