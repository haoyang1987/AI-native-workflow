# BOARD_NEXT company PC precheck + extract. Creates board_next and log under _transfer only.
$ErrorActionPreference = "Continue"
$log = "C:\Users\Administrator\codex-runs\_transfer\board_next_precheck.log"
function W($m) { $line = ("{0:yyyy-MM-ddTHH:mm:ss}+08:00 {1}" -f (Get-Date), $m); Add-Content -LiteralPath $log -Value $line -Encoding UTF8; Write-Output $line }

New-Item -ItemType Directory -Force -Path "C:\Users\Administrator\codex-runs\_transfer" | Out-Null
W ("HOST=" + $env:COMPUTERNAME)
W ("USER=" + $env:USERNAME)

$cli = "C:\Program Files\WindowsApps\OpenAI.Codex_26.1120.6357.0_x64__2p2nqsd0c76g0\app\resources\codex.exe"
W ("CLI_EXISTS=" + (Test-Path -LiteralPath $cli))
if (Test-Path -LiteralPath $cli) {
  $ver = ((& $cli --version 2>&1 | Out-String).Trim())
  W ("CLI_VER=" + $ver)
  if ($ver -notmatch "0\.171\.0-alpha\.13\.2") { W "FAIL CLI_VER"; exit 10 }
} else { W "FAIL CLI_MISSING"; exit 11 }

$py="C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe"
$git="C:\Program Files\Git\cmd\git.exe"
$node="C:\Program Files\nodejs\node.exe"
foreach ($x in @($py,$git,$node)) {
  W ("EXISTS " + $x + " = " + (Test-Path -LiteralPath $x))
}
if (Test-Path $py) { W ("PY=" + ((& $py --version 2>&1 | Out-String).Trim())) }
if (Test-Path $git) { W ("GIT=" + ((& $git --version 2>&1 | Out-String).Trim())) }
if (Test-Path $node) { W ("NODE=" + ((& $node --version 2>&1 | Out-String).Trim())) }

$wd="C:\Users\Administrator\codex-runs\board_next"
W ("WD_EXISTS=" + (Test-Path -LiteralPath $wd))
if (Test-Path -LiteralPath $wd) {
  Get-ChildItem -LiteralPath $wd -Force | ForEach-Object { W ("WD_ITEM " + $_.Name) }
}

W "--- codex-runs names ---"
Get-ChildItem "C:\Users\Administrator\codex-runs" -Force | ForEach-Object { W ("RUNS " + $_.Name) }

$caches = @(
  "C:\Users\Administrator\.codex\models_cache.json",
  "C:\Users\Administrator\AppData\Roaming\Codex\models_cache.json",
  "C:\Users\Administrator\AppData\Local\OpenAI\Codex\models_cache.json"
)
$hasAstra = $false
foreach ($c in $caches) {
  if (Test-Path -LiteralPath $c) {
    $hit = Select-String -LiteralPath $c -Pattern "gpt-6.2-astra" -SimpleMatch -Quiet
    W ("CACHE " + $c + " has_astra=" + $hit)
    if ($hit) { $hasAstra = $true }
  }
}
if (-not $hasAstra) {
  $hit2 = Get-ChildItem -Path "C:\Users\Administrator\.codex" -Filter "models_cache.json" -Recurse -ErrorAction SilentlyContinue | Select-Object -First 8
  foreach ($f in $hit2) {
    $hit = Select-String -LiteralPath $f.FullName -Pattern "gpt-6.2-astra" -SimpleMatch -Quiet
    W ("CACHE " + $f.FullName + " has_astra=" + $hit)
    if ($hit) { $hasAstra = $true }
  }
}
if (-not $hasAstra) { W "FAIL NO_GPT_6_2_ASTRA"; exit 12 }

$tgz = "C:\Users\Administrator\codex-runs\_transfer\board_next_pack_company.tgz"
if (-not (Test-Path -LiteralPath $tgz)) { W "FAIL PACK_MISSING"; exit 13 }

if (Test-Path -LiteralPath (Join-Path $wd "in\BRIEF_BOARD_NEXT.md")) {
  W "WD already has BRIEF; will not overwrite. STOP."
  exit 14
}

New-Item -ItemType Directory -Force -Path $wd | Out-Null
$tar = Get-Command tar -ErrorAction SilentlyContinue
if ($tar) {
  & tar -xzf $tgz -C $wd
  if ($LASTEXITCODE -ne 0) { W ("FAIL TAR " + $LASTEXITCODE); exit 15 }
} else {
  W "FAIL TAR_MISSING"
  exit 15
}

function Sha256([string]$path) {
  return (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLower()
}
$checks = @{
  "in\BRIEF_BOARD_NEXT.md" = "f7aa7ea99f9f3fc2142ecb3266dcf7d55497e5a05a9ed37e9404055a4d632169"
  "in\anomaly_audit_20261126.md" = "ccdccfb9485e7cbf75be3b8fec2cfc4f5174480523f322fbaeacbf14566744f8"
  "ref\s2_gen_board.py" = "4d6b84f3635210b861547fcfda11203a119fe8d65baef6d0c2e6e9a345d28e81"
  "ref\s2_index.html" = "8545f199e9d309cebfd9b31c3d0144e73a39d56f5a64670606cf34e02b926031"
  "ref\s2_render_cards.py" = "b0ef1c0ec0973d4ee014ebcead0e2cb229fbc3531c59d34d6dc4a8b141bb022e"
  "ref\s2_refresh.sh" = "d0140074f0069375b22f3efb563a71fd33beff107c951e4608748a6ec865e79a"
  "ref\AGENTS.md" = "6241e678c55e243400445113c0f1b2b04cc4fec3c38ee5ddf84260ca53e1acb9"
  "runner\run_board_next.ps1" = "9c0707ac3ffde90499c3e09a54630e2fe9adf2d1b4b09a0871553b1017fe0e74"
}
$bad = @()
foreach ($k in $checks.Keys) {
  $pp = Join-Path $wd $k
  if (-not (Test-Path -LiteralPath $pp)) { $bad += "missing $k"; continue }
  $h = Sha256 $pp
  if ($h -ne $checks[$k]) { $bad += "$k got=$h" } else { W ("SHA_OK $k") }
}
if ($bad.Count -gt 0) { W ("FAIL EXTRACT_SHA " + ($bad -join "; ")); exit 16 }
W "PRECHECK_EXTRACT_OK"
exit 0
