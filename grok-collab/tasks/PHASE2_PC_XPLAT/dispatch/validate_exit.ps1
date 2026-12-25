# EXIT machine gate for PHASE2_PC_XPLAT. Backs up EXIT before overwrite on FAIL rewrite.
param([string]$Root,[string]$Phase,[string]$SessionStart,[switch]$HasAsk)
$ErrorActionPreference = 'Continue'
$ex = Join-Path $Root ("EXIT_{0}.json" -f $Phase)
$start = [DateTimeOffset]::Parse($SessionStart).LocalDateTime
$fails = New-Object System.Collections.ArrayList
$checked = New-Object System.Collections.ArrayList
function Get-Sha256($f){ (Get-FileHash $f -Algorithm SHA256).Hash.ToLower() }

$j = $null
if (-not (Test-Path $ex)) { [void]$fails.Add('EXIT file missing') }
else {
  try { $j = Get-Content $ex -Raw -Encoding UTF8 | ConvertFrom-Json } catch { [void]$fails.Add('EXIT not valid JSON') }
}
if ($j) {
  if ([string]$j.stage -ne $Phase) { [void]$fails.Add("stage=$($j.stage) != $Phase") }
  if ($j.result -ne 'PASS') { [void]$fails.Add("codex result=$($j.result)") }
  if ($HasAsk) { [void]$fails.Add('open ASK in this session') }
  $sess = [string]$j.session
  if (-not $sess -or $sess -match '(?i)^(unknown|pending)$') { [void]$fails.Add("session invalid: $sess") }
  $paths = @()
  foreach ($e in @($j.evidence)) {
    $p = [string]$e.path; $paths += $p
    $row = [ordered]@{ check=$e.check; path=$p; claimed=$e.sha256; actual=$null; fresh=$null; ok=$false }
    if (-not (Test-Path -LiteralPath $p)) { [void]$fails.Add("missing $p") }
    else {
      $row.actual = Get-Sha256 $p
      $row.fresh = ((Get-Item -LiteralPath $p).LastWriteTime -gt $start)
      if ($row.actual -ne ([string]$e.sha256).ToLower()) { [void]$fails.Add("sha mismatch $p") }
      elseif (-not $row.fresh) { [void]$fails.Add("stale (older than session) $p") }
      else { $row.ok = $true }
    }
    [void]$checked.Add($row)
  }
  $reqChecks = @(
    'encoder_probe','ocr_local','approval_token','preflight_check',
    'factoryctl_submit_status','factoryctl_artifacts','factoryctl_approve_test_token',
    'factoryctl_cancel_or_idempotency','STATUS.md'
  )
  $have = @($j.evidence | ForEach-Object { [string]$_.check })
  foreach ($c in $reqChecks) {
    if (-not ($have | Where-Object { $_ -ieq $c -or $_ -like "*$c*" })) {
      # allow STATUS.md check name variants
      if ($c -eq 'STATUS.md') {
        if (-not ($have | Where-Object { $_ -match '(?i)status' }) -and -not ($paths | Where-Object { $_ -match '(?i)STATUS\.md$' })) {
          [void]$fails.Add("required evidence check missing: $c")
        }
      } else {
        [void]$fails.Add("required evidence check missing: $c")
      }
    }
  }
  $stfile = Join-Path $Root 'STATUS.md'
  if (-not (Test-Path $stfile)) { [void]$fails.Add('STATUS.md missing') }
  else {
    $s = [IO.File]::ReadAllText($stfile,[Text.Encoding]::UTF8)
    if ($s -notmatch '[\u4e00-\u9fff]') { [void]$fails.Add('STATUS has no Chinese (UTF-8 broken?)') }
    if ($s -match '\?{3,}') { [void]$fails.Add('STATUS contains ??? (Chinese lost)') }
    if (-not ($paths | Where-Object { $_ -ieq $stfile })) { [void]$fails.Add('STATUS.md not listed in evidence') }
  }
}

$report = Join-Path $Root ("logs\VALIDATE_{0}.json" -f $Phase)
New-Item -ItemType Directory -Force (Join-Path $Root 'logs') | Out-Null
$out = [ordered]@{
  validated_at = (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz')
  phase = $Phase
  session_start = $SessionStart
  fail_count = $fails.Count
  fails = @($fails)
  checked = @($checked)
  result = $(if ($fails.Count -eq 0) { 'VALIDATION_PASS' } else { 'VALIDATION_FAIL' })
}
[IO.File]::WriteAllText($report, ($out | ConvertTo-Json -Depth 6), (New-Object Text.UTF8Encoding $false))
Write-Output ($out.result + ' fail_count=' + $fails.Count)
if ($fails.Count -gt 0) {
  $bak = "$ex.bak_" + (Get-Date -Format 'yyyyMMdd_HHmmss')
  if (Test-Path $ex) { Copy-Item $ex $bak -Force }
  $failObj = $null
  try { $failObj = Get-Content $ex -Raw -Encoding UTF8 | ConvertFrom-Json } catch {}
  if (-not $failObj) { $failObj = [ordered]@{} }
  $failObj | Add-Member -NotePropertyName result -NotePropertyValue 'FAIL' -Force
  $failObj | Add-Member -NotePropertyName stage -NotePropertyValue $Phase -Force
  $failObj | Add-Member -NotePropertyName validator_fails -NotePropertyValue @($fails) -Force
  [IO.File]::WriteAllText($ex, ($failObj | ConvertTo-Json -Depth 8), (New-Object Text.UTF8Encoding $false))
  exit 1
}
exit 0
