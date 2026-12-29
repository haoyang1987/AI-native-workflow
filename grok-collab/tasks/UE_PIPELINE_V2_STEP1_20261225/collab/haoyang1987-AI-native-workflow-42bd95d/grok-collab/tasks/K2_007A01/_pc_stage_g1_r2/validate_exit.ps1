# EXIT machine gate validator for K2_007A01 G1_r2 (G5 live silent playback only).
# Backs up EXIT_G1_r2.json before any overwrite. Frozen film/blend/collision/mother/L2 must not change.
param([string]$Root,[string]$Phase,[string]$SessionStart,[switch]$HasAsk)
$ErrorActionPreference = 'Continue'
$expA='9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'
$expM='17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
$expFilm='182246d2c166a437b4adb8778a13d127475814cf6309ad90fcb2c65fce36168b'
$expBlend='9d1bff579aa08d5e84d758da98bf09eb6115703e78819cd66603e406f7c44c92'
$expCol='7d03ab02bce589248c87bb21b21230b7fea68d09f78b62cf0301fa5e80d584b8'
$expL2='8bbe03d2dfd6ef33f0db4ccbb3893e9917e5d57b54116817cbc05a819e4df6f2'
$expOrigExit='3353fe01f8be46e555d61e325c536e98092e201321ba0a54cdb38dcc840b37ef'
$expOrigSession='01a1cd63-aa7c-7803-829b-23ebe248bf1a'
$Mo='C:\Users\Administrator\k2_scn01\v3e_r9_build'
$L2='C:\Users\Administrator\k2_replica\K2_007A01_layout_l2\work\K2_007A01_layout_l2_copy.blend'
$ex = Join-Path $Root ("EXIT_{0}.json" -f $Phase)
$start = [DateTimeOffset]::Parse($SessionStart).LocalDateTime
$fails = New-Object System.Collections.ArrayList; $checked = New-Object System.Collections.ArrayList
function Get-Sha256($f){ (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLower() }
function FrozenOk([string]$p,[string]$exp,[string]$label){
  if (-not (Test-Path -LiteralPath $p)) { [void]$fails.Add("missing frozen $label $p"); return }
  $s=Get-Sha256 $p
  if ($s -ne $exp) { [void]$fails.Add("frozen $label mutated: $s") }
}
$ma = Get-Sha256 "$Mo\K2_SCN01_assembled_v3e_r9.blend"; $mm = Get-Sha256 "$Mo\K2_SCN01_modules_v3e_r9.blend"
if ($ma -ne $expA) { [void]$fails.Add("mother assembled changed: $ma") }
if ($mm -ne $expM) { [void]$fails.Add("mother modules changed: $mm") }
FrozenOk (Join-Path $Root 'out\K2_007A01_g1_S01-S04.mp4') $expFilm 'film'
FrozenOk (Join-Path $Root 'work\K2_007A01_greybox_g1.blend') $expBlend 'blend'
FrozenOk (Join-Path $Root 'qa\K2_007A01_g1_collision_summary.json') $expCol 'collision'
FrozenOk $L2 $expL2 'l2copy'
if (Test-Path (Join-Path $Root 'qa\g1_r2_preflight.json')) {
  try {
    $pre = Get-Content (Join-Path $Root 'qa\g1_r2_preflight.json') -Raw -Encoding UTF8 | ConvertFrom-Json
    $csv = Join-Path $Root 'qa\K2_007A01_g1_collision_per_frame.csv'
    if ($pre.collision_csv -and $pre.collision_csv -ne 'ABSENT' -and (Test-Path $csv)) {
      $cs=Get-Sha256 $csv
      if ($cs -ne ([string]$pre.collision_csv).ToLower()) { [void]$fails.Add("collision csv mutated: $cs") }
    }
  } catch { [void]$fails.Add('g1_r2_preflight unreadable') }
}

$j = $null
if (-not (Test-Path $ex)) { [void]$fails.Add('EXIT file missing') } else { try { $j = Get-Content $ex -Raw -Encoding UTF8 | ConvertFrom-Json } catch { [void]$fails.Add('EXIT not valid JSON') } }
if ($j) {
  if ($j.result -ne 'PASS') { [void]$fails.Add("codex result=$($j.result)") }
  if ($HasAsk) { [void]$fails.Add('open ASK in this session') }
  if ([string]$j.stage -ne 'G1_r2') { [void]$fails.Add("stage=$($j.stage) != G1_r2") }
  $sess = [string]$j.session
  if (-not $sess -or $sess -eq 'unknown' -or $sess -eq $expOrigSession) { [void]$fails.Add("session invalid: $sess") }
  if ([string]$j.orig_session -ne $expOrigSession) { [void]$fails.Add("orig_session mismatch $($j.orig_session)") }
  if (([string]$j.orig_exit_sha256).ToLower() -ne $expOrigExit) { [void]$fails.Add("orig_exit_sha256 mismatch $($j.orig_exit_sha256)") }
  $paths = @()
  $frozenNames = @('K2_007A01_g1_S01-S04.mp4','K2_007A01_greybox_g1.blend','K2_007A01_g1_collision_summary.json','K2_007A01_g1_collision_per_frame.csv')
  foreach ($e in @($j.evidence)) {
    $p = [string]$e.path; $paths += $p
    $row = [ordered]@{ check=$e.check; path=$p; claimed=$e.sha256; actual=$null; fresh=$null; ok=$false }
    if (-not (Test-Path -LiteralPath $p)) { [void]$fails.Add("missing $p") }
    else {
      $row.actual = Get-Sha256 $p; $row.fresh = ((Get-Item -LiteralPath $p).LastWriteTime -gt $start)
      $leaf = Split-Path $p -Leaf
      $isFrozen = $frozenNames -contains $leaf
      if ($row.actual -ne ([string]$e.sha256).ToLower()) { [void]$fails.Add("sha mismatch $p") }
      elseif ((-not $row.fresh) -and (-not $isFrozen)) { [void]$fails.Add("stale (older than session) $p") }
      else { $row.ok = $true }
      if ($leaf -eq 'K2_007A01_g1_S01-S04.mp4' -and $row.actual -ne $expFilm) { [void]$fails.Add("evidence film sha not frozen value: $($row.actual)") }
      if ($leaf -eq 'K2_007A01_greybox_g1.blend' -and $row.actual -ne $expBlend) { [void]$fails.Add("evidence blend sha not frozen value: $($row.actual)") }
      if ($leaf -eq 'K2_007A01_g1_collision_summary.json' -and $row.actual -ne $expCol) { [void]$fails.Add("evidence collision sha not frozen value: $($row.actual)") }
    }
    [void]$checked.Add($row)
  }
  $req = @(
    'out\K2_007A01_g1_S01-S04.mp4',
    'work\K2_007A01_greybox_g1.blend',
    'qa\K2_007A01_g1_collision_summary.json',
    'qa\greybox_review.json',
    'qa\g5_playback_r2.json',
    'qa\base_sha_before.json',
    'qa\base_sha_after.json',
    'STATUS.md'
  )
  foreach ($r in $req) {
    $full = Join-Path $Root $r
    if (-not ($paths | Where-Object { $_ -ieq $full })) { [void]$fails.Add("required evidence not listed: $r") }
  }
  foreach ($bp in @('qa\base_sha_before.json','qa\base_sha_after.json')) {
    $f = Join-Path $Root $bp
    if (Test-Path $f) {
      $txt = (Get-Content $f -Raw -Encoding UTF8).ToLower()
      if ($txt -notmatch $expA) { [void]$fails.Add("$bp lacks mother assembled sha") }
      if ($txt -notmatch $expFilm) { [void]$fails.Add("$bp lacks frozen film sha") }
      if ($txt -notmatch $expBlend) { [void]$fails.Add("$bp lacks frozen blend sha") }
    }
  }
  $pb = Join-Path $Root 'qa\g5_playback_r2.json'
  $performed = $false
  $wall = 0.0
  if (Test-Path $pb) {
    try {
      $pj = Get-Content $pb -Raw -Encoding UTF8 | ConvertFrom-Json
      $sp = $pj.silent_playback
      if (-not $sp) { $sp = $pj }
      if ($sp.performed -eq $true -or [string]$sp.performed -eq 'true') { $performed = $true }
      $wallField = $null
      foreach ($n in @('wall_clock_sec','wall_clock_seconds','duration_sec','elapsed_sec','wallclock_sec')) {
        if ($sp.PSObject.Properties.Name -contains $n) { $wallField = $sp.$n; break }
        if ($pj.PSObject.Properties.Name -contains $n) { $wallField = $pj.$n; break }
      }
      if ($null -eq $wallField) { [void]$fails.Add('g5_playback_r2 missing wall_clock_sec') }
      else { $wall = [double]$wallField }
      $player = $null
      foreach ($n in @('player','player_name','app')) {
        if ($sp.PSObject.Properties.Name -contains $n -and $sp.$n) { $player = [string]$sp.$n; break }
        if ($pj.PSObject.Properties.Name -contains $n -and $pj.$n) { $player = [string]$pj.$n; break }
      }
      $cmd = $null
      foreach ($n in @('command','player_command','cmdline')) {
        if ($sp.PSObject.Properties.Name -contains $n -and $sp.$n) { $cmd = [string]$sp.$n; break }
        if ($pj.PSObject.Properties.Name -contains $n -and $pj.$n) { $cmd = [string]$pj.$n; break }
      }
      if (-not $player -and -not $cmd) { [void]$fails.Add('g5_playback_r2 missing player name/command') }
      $muted = $false
      foreach ($n in @('muted','silent','mute')) {
        if ($sp.PSObject.Properties.Name -contains $n -and ($sp.$n -eq $true -or [string]$sp.$n -eq 'true')) { $muted = $true }
        if ($pj.PSObject.Properties.Name -contains $n -and ($pj.$n -eq $true -or [string]$pj.$n -eq 'true')) { $muted = $true }
      }
      if (-not $muted) { [void]$fails.Add('g5_playback_r2 muted/silent not true') }
      $shots = @()
      foreach ($n in @('start_screenshot','end_screenshot','screenshot_start','screenshot_end','start_image','end_image')) {
        $v = $null
        if ($sp.PSObject.Properties.Name -contains $n) { $v = [string]$sp.$n }
        elseif ($pj.PSObject.Properties.Name -contains $n) { $v = [string]$pj.$n }
        if ($v) { $shots += $v }
      }
      if ($pj.screenshots) { foreach ($s in @($pj.screenshots)) { if ($s.path) { $shots += [string]$s.path } elseif ($s -is [string]) { $shots += [string]$s } } }
      if ($sp.screenshots) { foreach ($s in @($sp.screenshots)) { if ($s.path) { $shots += [string]$s.path } elseif ($s -is [string]) { $shots += [string]$s } } }
      $shots = @($shots | Select-Object -Unique)
      if ($shots.Count -lt 2) { [void]$fails.Add('g5_playback_r2 needs start and end screenshots') }
      foreach ($s in $shots) {
        $fp = $s
        if (-not [IO.Path]::IsPathRooted($fp)) { $fp = Join-Path $Root $fp }
        if (-not (Test-Path -LiteralPath $fp)) { [void]$fails.Add("missing screenshot $fp") }
        elseif ((Get-Item -LiteralPath $fp).LastWriteTime -le $start) { [void]$fails.Add("stale screenshot $fp") }
        elseif (-not ($paths | Where-Object { $_ -ieq $fp })) { [void]$fails.Add("screenshot not listed in EXIT evidence: $fp") }
      }
      if ($performed -and $wall -lt 16.0) { [void]$fails.Add("wall_clock_sec=$wall < 16.0") }
      if ($j.result -eq 'PASS') {
        if (-not $performed) { [void]$fails.Add('PASS requires silent_playback.performed=true') }
        if ($wall -lt 16.0) { [void]$fails.Add('PASS requires wall-clock playback >= 16.0s') }
      }
    } catch { [void]$fails.Add("g5_playback_r2 unreadable: $_") }
  } else { [void]$fails.Add('qa\g5_playback_r2.json missing') }
  $stfile = Join-Path $Root 'STATUS.md'
  if (Test-Path $stfile) {
    $s = [IO.File]::ReadAllText($stfile,[Text.Encoding]::UTF8)
    if ($s -notmatch '[\u4e00-\u9fff]') { [void]$fails.Add('STATUS has no Chinese (UTF-8 broken?)') }
    if ($s -match '\?{3,}') { [void]$fails.Add('STATUS contains ??? (Chinese lost)') }
  }
}

$res = [ordered]@{ validated_at=(Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'); session_start=$SessionStart; mother_assembled=$ma; mother_modules=$mm; film=$expFilm; blend=$expBlend; checked=$checked; fails=$fails; verdict=$(if($fails.Count -eq 0){'PASS'}else{'FAIL'}) }
[IO.File]::WriteAllText((Join-Path $Root ("EXIT_{0}.validation.json" -f $Phase)), ($res | ConvertTo-Json -Depth 5), (New-Object Text.UTF8Encoding $false))
if ($fails.Count -gt 0) {
  if (Test-Path $ex) {
    $bak = $ex + '.bak_' + (Get-Date -Format 'yyyyMMdd_HHmmss')
    Copy-Item -LiteralPath $ex -Destination $bak -Force
    Write-Output ("BACKED_UP_EXIT $bak")
  }
  if ($j) { $j.result = 'FAIL'; $j | Add-Member -NotePropertyName runner_fail_reasons -NotePropertyValue @($fails) -Force; $out = $j }
  else { $out = [ordered]@{ result='FAIL'; stage=$Phase; runner_fail_reasons=@($fails) } }
  [IO.File]::WriteAllText($ex, ($out | ConvertTo-Json -Depth 6), (New-Object Text.UTF8Encoding $false))
  Write-Output ("VALIDATION FAIL: " + ($fails -join ' | '))
} else { Write-Output 'VALIDATION PASS' }
