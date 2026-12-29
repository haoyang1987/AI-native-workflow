# EXIT machine gate validator for K2_007A01 layout L2. Rewrites EXIT_L2.json to FAIL if any check fails.
param([string]$Root,[string]$Phase,[string]$SessionStart,[switch]$HasAsk)
$ErrorActionPreference = 'Continue'
$expA='9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'; $expM='17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
$Mo='C:\Users\Administrator\k2_scn01\v3e_r9_build'
$ex = Join-Path $Root ("EXIT_{0}.json" -f $Phase)
$start = [DateTimeOffset]::Parse($SessionStart).LocalDateTime
$fails = New-Object System.Collections.ArrayList; $checked = New-Object System.Collections.ArrayList
function Get-Sha256($f){ (Get-FileHash $f -Algorithm SHA256).Hash.ToLower() }
$ma = Get-Sha256 "$Mo\K2_SCN01_assembled_v3e_r9.blend"; $mm = Get-Sha256 "$Mo\K2_SCN01_modules_v3e_r9.blend"
if ($ma -ne $expA) { [void]$fails.Add("mother assembled changed: $ma") }
if ($mm -ne $expM) { [void]$fails.Add("mother modules changed: $mm") }
$j = $null
if (-not (Test-Path $ex)) { [void]$fails.Add('EXIT file missing') } else { try { $j = Get-Content $ex -Raw -Encoding UTF8 | ConvertFrom-Json } catch { [void]$fails.Add('EXIT not valid JSON') } }
if ($j) {
  if ($j.result -ne 'PASS') { [void]$fails.Add("codex result=$($j.result)") }
  if ($HasAsk) { [void]$fails.Add('open ASK in this session') }
  $paths = @()
  foreach ($e in @($j.evidence)) {
    $p = [string]$e.path; $paths += $p
    $row = [ordered]@{ check=$e.check; path=$p; claimed=$e.sha256; actual=$null; fresh=$null; ok=$false }
    if (-not (Test-Path $p)) { [void]$fails.Add("missing $p") }
    else {
      $row.actual = Get-Sha256 $p; $row.fresh = ((Get-Item $p).LastWriteTime -gt $start)
      if ($row.actual -ne ([string]$e.sha256).ToLower()) { [void]$fails.Add("sha mismatch $p") }
      elseif (-not $row.fresh) { [void]$fails.Add("stale (older than session) $p") }
      else { $row.ok = $true }
    }
    [void]$checked.Add($row)
  }
  $req = @('out\K2_007A01_layout_overview.png','out\K2_007A01_shotlist.json','out\K2_007A01_tile_note.md','qa\base_sha_before.json','qa\base_sha_after.json','STATUS.md')
  foreach ($r in $req) { $full = Join-Path $Root $r; if (-not ($paths | ? { $_ -ieq $full })) { [void]$fails.Add("required evidence not listed: $r") } }
  $outDir = Join-Path $Root 'out'
  $shots = Get-ChildItem $outDir -Filter 'K2_007A01_layout_S*.png' -ErrorAction SilentlyContinue
  if (-not $shots -or $shots.Count -lt 2) { [void]$fails.Add('fewer than 2 per-shot layout PNGs (need retreat + Boss coverage)') }
  foreach ($s in @($shots)) { if (-not ($paths | ? { $_ -ieq $s.FullName })) { [void]$fails.Add("shot png not in evidence: $($s.Name)") } }
  # long edge >= 1600 for overview + shots
  try {
    Add-Type -AssemblyName System.Drawing
    $pngs = @()
    if (Test-Path (Join-Path $Root 'out\K2_007A01_layout_overview.png')) { $pngs += (Get-Item (Join-Path $Root 'out\K2_007A01_layout_overview.png')) }
    if ($shots) { $pngs += $shots }
    foreach ($s in $pngs) {
      $img = $null
      try {
        $img = [System.Drawing.Image]::FromFile($s.FullName)
        $long = [Math]::Max($img.Width, $img.Height)
        if ($long -lt 1600) { [void]$fails.Add(("png long edge {0}px < 1600: {1}" -f $long, $s.Name)) }
      } finally { if ($img) { $img.Dispose() } }
    }
  } catch { [void]$fails.Add("png size check failed: $($_.Exception.Message)") }
  $sl = Join-Path $Root 'out\K2_007A01_shotlist.json'
  if (Test-Path $sl) {
    try {
      $sj = Get-Content $sl -Raw -Encoding UTF8 | ConvertFrom-Json
      $items = @()
      if ($sj.shots) { $items = @($sj.shots) } elseif ($sj -is [System.Array]) { $items = @($sj) } else { $items = @($sj) }
      $hasRetreat = $false; $hasBoss = $false
      foreach ($it in $items) {
        $a = $null; $b = $null
        try { $a = [double]$it.t_start } catch {}
        try { $b = [double]$it.t_end } catch {}
        if ($a -ne $null -and $b -ne $null) {
          if ($a -lt 26 -and $b -gt 0) { $hasRetreat = $true }
          if ($a -lt 51 -and $b -gt 26) { $hasBoss = $true }
        }
      }
      if (-not $hasRetreat) { [void]$fails.Add('shotlist has no shot covering retreat ~0-26s') }
      if (-not $hasBoss) { [void]$fails.Add('shotlist has no shot covering Boss ~26-51s') }
    } catch { [void]$fails.Add('shotlist unreadable JSON') }
  }
  foreach ($bp in @('qa\base_sha_before.json','qa\base_sha_after.json')) { $f = Join-Path $Root $bp; if (Test-Path $f) { $txt = (Get-Content $f -Raw -Encoding UTF8).ToLower(); if ($txt -notmatch $expA) { [void]$fails.Add("$bp lacks mother assembled sha") } } }
  $st = Join-Path $Root 'STATUS.md'
  if (Test-Path $st) { $s = [IO.File]::ReadAllText($st,[Text.Encoding]::UTF8); if ($s -notmatch '[\u4e00-\u9fff]') { [void]$fails.Add('STATUS has no Chinese (UTF-8 broken?)') }; if ($s -match '\?{3,}') { [void]$fails.Add('STATUS contains ??? (Chinese lost)') } }
}
$res = [ordered]@{ validated_at=(Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'); session_start=$SessionStart; mother_assembled=$ma; mother_modules=$mm; checked=$checked; fails=$fails; verdict=$(if($fails.Count -eq 0){'PASS'}else{'FAIL'}) }
[IO.File]::WriteAllText((Join-Path $Root ("EXIT_{0}.validation.json" -f $Phase)), ($res | ConvertTo-Json -Depth 5), (New-Object Text.UTF8Encoding $false))
if ($fails.Count -gt 0) {
  if ($j) { $j.result = 'FAIL'; $j | Add-Member -NotePropertyName runner_fail_reasons -NotePropertyValue @($fails) -Force; $out = $j }
  else { $out = [ordered]@{ result='FAIL'; stage=$Phase; runner_fail_reasons=@($fails) } }
  [IO.File]::WriteAllText($ex, ($out | ConvertTo-Json -Depth 6), (New-Object Text.UTF8Encoding $false))
  Write-Output ("VALIDATION FAIL: " + ($fails -join ' | '))
} else { Write-Output 'VALIDATION PASS' }
