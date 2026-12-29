# K2_006A01 G1_FLAIL_CACHE_DYNAMIC_r1 independent diagnostic EXIT gate. UTF-8 WITH BOM for Windows PowerShell 5.1.
# Does not reuse production render/G5/collision/furniture gates. Does not change r10 results (remain ASK).
# Writes only under this W. Never writes old trees.
param([string]$Root,[string]$Phase,[string]$SessionStart,[switch]$HasAsk)
$ErrorActionPreference='Continue'
if (-not $Root) { $Root = 'C:\Users\Administrator\k2_replica\K2_006A01_cache_dynamic_r1_20261117_1726' }
if (-not $Phase) { $Phase = 'CACHE_DYNAMIC_r1' }

$expR10Exit='d075157b1ce2c9858fd943f3405bfb5cb4774c834a87fb9eb463bd18fefd271a'
$expR10Val='1fa47b8390ef448a4cbb9be3557d38c010ce65c126b60998f228f8c9efd86304'
$expR10Ask='39c15693d193fe27896bb6ed1e6d2ab6c29782c8bd6189b45894872d4f28a1ea'
$expR10Blend='16f6627be1a01c2941d1824fd63d0773867688a6db290d3351fa7f402900d6a8'
$expR10Reopen='6dcf2f7c5e7e64e8a710f89f53225b36175a8404904c5f07b2b38a0df1f467ab'
$expR9exit='baf6953d5b727ff729482ee56aadad9baa50e86a80ec04084c6de4c3553dd579'
$expR8exit='ae6f6fee89386e4397287704ca294024efc3d262401f33a7478ecea815396b94'
$expR7exit='036c35438c79c9c103e92165cc126790d9cdace2c10231ac117a81fae3f60dce'
$expAgents='d2b1993858b8baf4b8aa4027d0868ae471ca7c3ef298b973931657bbc3aeca96'
$expK2='6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505'
$expSkill='6b440d7188acec76b7b943e0a634e0bfda7e2d40054f931c2f96f93901aa6e3b'
$expGrey='e33af2a4fa7441e30ad2fb15f8691abc033ddaff962a5c2e48c918288158f16e'
$expPlan='ca8d3b4430a96c8991771e40a6a7390ef543c325085e5d1e1649393571ae58fb'
$expBrief='5a76e730c6dbb5c96dcefb49e02281f21b2b36691f62c299af028288394a571f'
$R10='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r10'
$R9='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r9'
$R8='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r8'
$R7='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r7'

$forbidSessions = @(
  'unknown',
  '01a1cd90-ea40-7052-940b-faa91d4be9e1',
  '01a1d427-6b87-7762-8011-300dd92734bc',
  '01a1d495-2825-7cf1-bef7-dd49dc2db98a',
  '01a1d4f8-7005-7180-9965-20a2f116f3bb',
  '01a1d55e-799e-7fb1-9148-0449626d62df',
  '01a1d0ab-be05-71d3-bc79-b0525fc38f0d',
  '01a1d58c-2245-7892-9d0c-7973c65159f5',
  '01a1d5f0-f940-7b82-bba3-521837043812',
  '01a1d8f4-b7e5-7a20-a735-2dbf6d04e946',
  '01a1dd77-909c-7e80-86d5-d4fd4776feae',
  '01a1ddee-e34e-7273-bcce-13f4c35cb4dc',
  '01a1e482-a9be-7673-9cde-66997152ab18',
  '01a1e415-9c29-73c0-868e-607b72f2ad3e',
  '01a1e3a6-8014-73d2-b193-fc23f65291c8',
  '01a1e336-31dd-75d0-8d4d-93a63d65a9ee',
  '01a1e788-b72c-7c91-8e29-47e7a2971d48',
  '01a1e82c-9a4d-7b83-ab48-1720486e7567'
)

$start = Get-Date
if ($SessionStart) { try { $start = [DateTimeOffset]::Parse($SessionStart).LocalDateTime } catch {} }
$fails = New-Object System.Collections.ArrayList
$checked = New-Object System.Collections.ArrayList
function Get-Sha256($f){ (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLower() }
function Assert-SafeTarget([string]$p){
  $full = [IO.Path]::GetFullPath($p)
  $rootFull = [IO.Path]::GetFullPath($Root)
  if (-not $rootFull.EndsWith('\')) { $rootFull = $rootFull + '\' }
  $forbidden = @(
    'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r10\',
    'C:\Users\Administrator\k2_replica\K2_006A01_g1_flail_cache_cause_r1\',
    'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r9\',
    'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r8\',
    'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r7\',
    'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r6\',
    'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r5\',
    'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r4\',
    'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r3\',
    'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2\',
    'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail\',
    'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1\',
    'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys\',
    'C:\Users\Administrator\k2_scn01\v3e_r9_build\'
  )
  foreach ($f in $forbidden) {
    if ($full.StartsWith($f, [System.StringComparison]::OrdinalIgnoreCase)) { throw "refusing to write outside W: $full" }
  }
  if (-not $full.StartsWith($rootFull, [System.StringComparison]::OrdinalIgnoreCase)) {
    if ($full -ne ([IO.Path]::GetFullPath($Root))) { throw "refusing to write outside W: $full" }
  }
}

function Check-Frozen([string]$p,[string]$exp,[string]$label){
  if (-not (Test-Path -LiteralPath $p)) { [void]$fails.Add("$label missing $p"); return }
  $g=Get-Sha256 $p
  if ($g -ne $exp) { [void]$fails.Add("$label mutated sha=$g expected=$exp") } else { [void]$checked.Add("$label frozen") }
}

$exitPath = Join-Path $Root 'EXIT_CACHE_DYNAMIC_r1.json'
$valPath  = Join-Path $Root 'EXIT_CACHE_DYNAMIC_r1.validation.json'
try { Assert-SafeTarget $valPath } catch { [void]$fails.Add("$_"); }

Check-Frozen (Join-Path $Root '_rules\AGENTS.md') $expAgents 'AGENTS'
Check-Frozen (Join-Path $Root '_rules\K2.md') $expK2 'K2'
Check-Frozen (Join-Path $Root '_rules\codex-dispatch.md') $expSkill 'codex-dispatch'
Check-Frozen (Join-Path $Root '_rules\blender-greybox-delivery.md') $expGrey 'blender-greybox-delivery'
Check-Frozen (Join-Path $Root '_rules\PLAN_CACHE_DYNAMIC_r1.md') $expPlan 'PLAN'
Check-Frozen (Join-Path $Root 'BRIEF.md') $expBrief 'BRIEF'

Check-Frozen (Join-Path $R10 'EXIT_G1_FLAIL_r10.json') $expR10Exit 'r10 EXIT'
Check-Frozen (Join-Path $R10 'EXIT_G1_FLAIL_r10.validation.json') $expR10Val 'r10 validation'
Check-Frozen (Join-Path $R10 'ASK_G1_FLAIL_r10.json') $expR10Ask 'r10 ASK'
Check-Frozen (Join-Path $R10 'work\K2_006A01_greybox_g1_flail.blend') $expR10Blend 'r10 work blend'
Check-Frozen (Join-Path $R10 'qa\cache_reopened.json') $expR10Reopen 'r10 cache_reopened'
if (Test-Path -LiteralPath (Join-Path $R9 'EXIT_G1_FLAIL_r9.json')) { Check-Frozen (Join-Path $R9 'EXIT_G1_FLAIL_r9.json') $expR9exit 'r9 EXIT' }
if (Test-Path -LiteralPath (Join-Path $R8 'EXIT_G1_FLAIL_r8.json')) { Check-Frozen (Join-Path $R8 'EXIT_G1_FLAIL_r8.json') $expR8exit 'r8 EXIT' }
if (Test-Path -LiteralPath (Join-Path $R7 'EXIT_G1_FLAIL_r7.json')) { Check-Frozen (Join-Path $R7 'EXIT_G1_FLAIL_r7.json') $expR7exit 'r7 EXIT' }
if (Test-Path -LiteralPath (Join-Path $R10 'RUNNING.lock')) { [void]$fails.Add('r10 live RUNNING.lock reappeared') }

if (Test-Path -LiteralPath (Join-Path $Root '_mcp\state\host_ready.json')) { [void]$fails.Add('unexpected MCP host_ready.json; MCP/9876 forbidden') }
$mcpLogs = @(Get-ChildItem -LiteralPath (Join-Path $Root 'logs') -Filter 'mcp_host_*.log' -ErrorAction SilentlyContinue)
if ($mcpLogs.Count -gt 0) { [void]$fails.Add('unexpected mcp_host log present') }
$busy = Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue
if ($busy) { [void]$fails.Add('port 9876 busy; MCP/9876 forbidden') }

$required = @(
  @{check='STATUS'; path='STATUS.md'},
  @{check='input_manifest'; path='input_manifest.json'},
  @{check='preflight'; path='preflight.json'}
)
$freshNames = @($required | ForEach-Object { $_.check })

$j = $null
if (-not (Test-Path -LiteralPath $exitPath)) {
  [void]$fails.Add('EXIT_CACHE_DYNAMIC_r1.json missing')
} else {
  try { $j = Get-Content -LiteralPath $exitPath -Raw -Encoding UTF8 | ConvertFrom-Json }
  catch { [void]$fails.Add('EXIT unreadable JSON') }
}

if ($j) {
  if ($HasAsk) {
    if ([string]$j.result -eq 'PASS') { [void]$fails.Add('ASK session cannot be PASS') }
  }
  if (-not $j.session) { [void]$fails.Add('EXIT session missing') }
  elseif ($forbidSessions -contains ([string]$j.session).ToLower() -or $forbidSessions -contains [string]$j.session) { [void]$fails.Add("forbidden session $($j.session)") }
  if (-not $HasAsk -and $j.result -ne 'PASS') { [void]$fails.Add("codex result=$($j.result)") }
  if ([string]$j.stage -ne 'G1_FLAIL_CACHE_DYNAMIC_r1') { [void]$fails.Add("stage=$($j.stage) expected G1_FLAIL_CACHE_DYNAMIC_r1") }
  if ([string]$j.scope -ne 'limited_dynamic_observation') { [void]$fails.Add("scope=$($j.scope) expected limited_dynamic_observation") }
  if ([string]$j.production_r10_result -ne 'ASK') { [void]$fails.Add("production_r10_result=$($j.production_r10_result) expected ASK") }
  if ([string]$j.internal_cause -ne 'unknown') { [void]$fails.Add("internal_cause=$($j.internal_cause) expected unknown") }
  [void]$checked.Add('EXIT shape stage/scope/production_r10_result/internal_cause')

  $ev = @()
  if ($j.evidence) { $ev = @($j.evidence) }
  foreach ($req in $required) {
    $ck=$req.check; $rel=$req.path
    $hit = $ev | Where-Object { $_.check -eq $ck -or $_.path -eq $rel -or (([string]$_.path) -replace '/','\') -eq $rel }
    $p = Join-Path $Root $rel
    if (-not $hit) {
      if (-not (Test-Path -LiteralPath $p)) { [void]$fails.Add("missing evidence $ck $rel") }
      else { [void]$fails.Add("EXIT evidence missing row $ck") }
      continue
    }
    $rowPath = [string]$hit.path
    if ([IO.Path]::IsPathRooted($rowPath)) { $p = $rowPath } else { $p = Join-Path $Root $rowPath }
    try {
      $full=[IO.Path]::GetFullPath($p)
      $rootFull=[IO.Path]::GetFullPath($Root)
      if (-not $full.StartsWith($rootFull, [System.StringComparison]::OrdinalIgnoreCase)) { [void]$fails.Add("evidence path outside W $p"); continue }
    } catch { [void]$fails.Add("bad evidence path $p") }
    if (-not (Test-Path -LiteralPath $p)) { [void]$fails.Add("missing file $p"); continue }
    $got=Get-Sha256 $p
    $claim = ([string]$hit.sha256).ToLower()
    if (-not $claim -or $claim.Length -lt 64) { [void]$fails.Add("incomplete sha for $ck") }
    elseif ($got -ne $claim) { [void]$fails.Add("sha mismatch $ck claimed=$claim actual=$got") }
    $fresh = ((Get-Item -LiteralPath $p).LastWriteTime -gt $start)
    if ($freshNames -contains $ck -and -not $fresh) { [void]$fails.Add("stale (older than session) $p") }
    else { [void]$checked.Add("evidence $ck") }
  }
}

if ($HasAsk) {
  $keep = New-Object System.Collections.ArrayList
  foreach ($f in @($fails)) {
    $keepIt = $false
    if ($f -match 'mutated' -or $f -match 'forbidden session' -or $f -match 'ASK session cannot be PASS' -or $f -match 'REFUSING' -or $f -match 'wrote ' -or $f -match 'old tree' -or $f -match 'outside W' -or $f -match 'host_ready' -or $f -match 'mcp_host' -or $f -match '9876' -or $f -match 'live RUNNING.lock') { $keepIt = $true }
    if ($keepIt) { [void]$keep.Add($f) }
  }
  $fails = $keep
}

$verdict = 'FAIL'
if ($HasAsk -and $fails.Count -eq 0) { $verdict = 'ASK' }
elseif (-not $HasAsk -and $fails.Count -eq 0) { $verdict = 'PASS' }

$res = [ordered]@{
  validated_at=(Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz')
  session_start=$SessionStart
  phase=$Phase
  stage='G1_FLAIL_CACHE_DYNAMIC_r1'
  scope='limited_dynamic_observation'
  production_r10_result='ASK'
  internal_cause='unknown'
  has_ask=[bool]$HasAsk
  verdict=$verdict
  fails=@($fails)
  checked=@($checked)
}
try { Assert-SafeTarget $valPath } catch { }
[IO.File]::WriteAllText($valPath, ($res | ConvertTo-Json -Depth 6), (New-Object Text.UTF8Encoding $false))
Write-Output ("VALIDATION verdict=$verdict fails=$($fails.Count)")
foreach ($f in $fails) { Write-Output ("FAIL $f") }
if ($verdict -eq 'FAIL') { exit 2 } else { exit 0 }
