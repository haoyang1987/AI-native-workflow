param(
  [Parameter(Mandatory=$true)][string]$Root,
  [Parameter(Mandatory=$true)][string]$Phase,
  [Parameter(Mandatory=$true)][string]$SessionStart,
  [switch]$HasAsk
)
$ErrorActionPreference = 'Continue'
function Get-Sha256($f){ (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLower() }
$fails = New-Object System.Collections.Generic.List[string]
$checked = New-Object System.Collections.Generic.List[string]
$M = 'C:\Users\Administrator\k2_scn01\v3e_r9_build'
$expA = '9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'
$expMod = '17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
$expFilm = '80e3d7eefd240f2b9fa8b24a11d86195be183ce3fe0f1e820a5a8bf39a0b8823'
$expBlend = '3ad2ac9b571f0cf181189b59293a002b5a73c6cf2080002a43cc7e7582387c23'
$expOrigExit = 'db41eebb640054f05cb5fbf47adba8cb6e2fa798f39a41a3cd74fe0588f86f3c'
$expOrigVal = 'd6660ef0634383677a39fcf3a677f49b59e7c473dd635bdb8a1246cb931b8218'
$forbidSessions = @('unknown','01a1cd90-ea40-7052-940b-faa91d4be9e1')
function Check-Frozen([string]$p,[string]$exp,[string]$label){
  if (-not (Test-Path -LiteralPath $p)) { [void]$fails.Add("MISSING $label $p"); return $null }
  $s = Get-Sha256 $p
  if ($s -ne $exp) { [void]$fails.Add("SHA_MISMATCH $label expected=$exp actual=$s path=$p") } else { [void]$checked.Add("$label $s") }
  return $s
}
$ma = Check-Frozen (Join-Path $M 'K2_SCN01_assembled_v3e_r9.blend') $expA 'assembled'
$mm = Check-Frozen (Join-Path $M 'K2_SCN01_modules_v3e_r9.blend') $expMod 'modules'
[void](Check-Frozen (Join-Path $Root 'out\K2_006A01_g1_phys_L7.mp4') $expFilm 'film')
[void](Check-Frozen (Join-Path $Root 'work\K2_006A01_greybox_g1_phys.blend') $expBlend 'blend')
[void](Check-Frozen (Join-Path $Root 'EXIT_G1_PHYS.json') $expOrigExit 'orig_exit')
[void](Check-Frozen (Join-Path $Root 'EXIT_G1_PHYS.validation.json') $expOrigVal 'orig_validation')

$ex = Join-Path $Root ("EXIT_{0}.json" -f $Phase)
if ($Phase -ne 'G1_PHYS_G5') { [void]$fails.Add("unexpected phase $Phase") }
if ($ex -eq (Join-Path $Root 'EXIT_G1_PHYS.json')) { [void]$fails.Add('refusing to validate original EXIT_G1_PHYS.json') }
$j = $null
if (-not (Test-Path -LiteralPath $ex)) { [void]$fails.Add("missing $ex") }
else {
  try {
    $j = Get-Content -LiteralPath $ex -Raw -Encoding UTF8 | ConvertFrom-Json
    if ($j.stage -ne 'G1_PHYS_G5') { [void]$fails.Add("stage=$($j.stage) expected G1_PHYS_G5") }
    if (-not $j.session) { [void]$fails.Add('EXIT session missing') }
    elseif ($forbidSessions -contains ([string]$j.session).ToLower() -or $forbidSessions -contains [string]$j.session) { [void]$fails.Add("forbidden session $($j.session)") }
    if ($HasAsk -and $j.result -eq 'PASS') { [void]$fails.Add('PASS not allowed while ASK is open') }
    $need = @('film','blend','orig_exit','g5_playback','start_screenshot','end_screenshot','STATUS','base_sha_before','base_sha_after')
    $ev = @($j.evidence)
    if (-not $ev) { [void]$fails.Add('evidence list missing') }
    else {
      $by = @{}
      foreach ($item in $ev) {
        if (-not $item.check -or -not $item.path -or -not $item.sha256) { [void]$fails.Add('evidence item missing check/path/sha256'); continue }
        if (-not (Test-Path -LiteralPath $item.path)) { [void]$fails.Add("evidence missing file $($item.path)"); continue }
        $got = Get-Sha256 $item.path
        if ($got -ne ([string]$item.sha256).ToLower()) { [void]$fails.Add("evidence sha mismatch $($item.check) listed=$($item.sha256) actual=$got") }
        else { [void]$checked.Add("evidence $($item.check) $got") }
        $by[$item.check] = $item
        $leaf = [IO.Path]::GetFileName($item.path)
        if ($leaf -eq 'EXIT_G1_PHYS.json' -or $item.check -eq 'orig_exit') {
          if ($got -ne $expOrigExit) { [void]$fails.Add('original EXIT was modified') }
        }
        if ($leaf -eq 'K2_006A01_g1_phys_L7.mp4' -or $item.check -eq 'film') {
          if ($got -ne $expFilm) { [void]$fails.Add('frozen film sha changed') }
        }
        if ($leaf -eq 'K2_006A01_greybox_g1_phys.blend' -or $item.check -eq 'blend') {
          if ($got -ne $expBlend) { [void]$fails.Add('frozen blend sha changed') }
        }
      }
      foreach ($n in $need) {
        $hit = $false
        foreach ($k in $by.Keys) { if ($k -eq $n -or $k -like "*$n*") { $hit = $true } }
        if (-not $hit) { [void]$fails.Add("evidence missing check $n") }
      }
    }
  } catch { [void]$fails.Add("EXIT unreadable: $_") }
}

$pb = Join-Path $Root 'qa\g5_playback.json'
if (Test-Path -LiteralPath $pb) {
  try {
    $p = Get-Content -LiteralPath $pb -Raw -Encoding UTF8 | ConvertFrom-Json
    $performed = $false
    $muted = $false
    $wall = 0.0
    if ($p.silent_playback) {
      $performed = [bool]$p.silent_playback.performed
      if ($p.silent_playback.muted) { $muted = [bool]$p.silent_playback.muted }
      if ($p.silent_playback.wall_clock_sec) { $wall = [double]$p.silent_playback.wall_clock_sec }
    }
    if ($p.muted) { $muted = $true }
    if ($p.wall_clock_sec) { $wall = [double]$p.wall_clock_sec }
    [void]$checked.Add("g5 performed=$performed muted=$muted wall=$wall")
    if ($performed -and -not $muted) { [void]$fails.Add('g5 playback not muted') }
    if ($performed -and $wall -lt 9.0) { [void]$fails.Add("wall_clock_sec=$wall < 9.0") }
    $ss = $p.start_screenshot; $es = $p.end_screenshot
    if ($performed) {
      if (-not $ss -or -not (Test-Path -LiteralPath $ss)) { [void]$fails.Add('start screenshot missing') } else { [void]$checked.Add(('start_shot ' + (Get-Sha256 $ss))) }
      if (-not $es -or -not (Test-Path -LiteralPath $es)) { [void]$fails.Add('end screenshot missing') } else { [void]$checked.Add(('end_shot ' + (Get-Sha256 $es))) }
    }
    if ($j -and $j.result -eq 'PASS') {
      if (-not $performed) { [void]$fails.Add('PASS requires silent_playback.performed=true') }
      if (-not $muted) { [void]$fails.Add('PASS requires muted playback') }
      if ($wall -lt 9.0) { [void]$fails.Add('PASS requires wall-clock playback >= 9.0s') }
    }
  } catch { [void]$fails.Add("g5_playback unreadable: $_") }
} else { [void]$fails.Add('qa\g5_playback.json missing') }

$stfile = Join-Path $Root 'STATUS.md'
if (Test-Path $stfile) {
  $s = [IO.File]::ReadAllText($stfile,[Text.Encoding]::UTF8)
  if ($s -notmatch '[\u4e00-\u9fff]') { [void]$fails.Add('STATUS has no Chinese (UTF-8 broken?)') }
  if ($s -match '\?{3,}') { [void]$fails.Add('STATUS contains ??? (Chinese lost)') }
} else { [void]$fails.Add('STATUS.md missing') }

$res = [ordered]@{ validated_at=(Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'); session_start=$SessionStart; mother_assembled=$ma; mother_modules=$mm; film=$expFilm; blend=$expBlend; orig_exit=$expOrigExit; checked=$checked; fails=$fails; verdict=$(if($fails.Count -eq 0){'PASS'}else{'FAIL'}) }
$valPath = Join-Path $Root ("EXIT_{0}.validation.json" -f $Phase)
if ($valPath -eq (Join-Path $Root 'EXIT_G1_PHYS.validation.json')) { throw 'refusing to overwrite original validation' }
[IO.File]::WriteAllText($valPath, ($res | ConvertTo-Json -Depth 5), (New-Object Text.UTF8Encoding $false))
if ($fails.Count -gt 0) {
  if (Test-Path $ex) {
    if ([IO.Path]::GetFileName($ex) -eq 'EXIT_G1_PHYS.json') { throw 'refusing to overwrite original EXIT' }
    $bak = $ex + '.bak_' + (Get-Date -Format 'yyyyMMdd_HHmmss')
    Copy-Item -LiteralPath $ex -Destination $bak -Force
    Write-Output ("BACKED_UP_EXIT $bak")
  }
  if ($j) { $j.result = 'FAIL'; $j | Add-Member -NotePropertyName runner_fail_reasons -NotePropertyValue @($fails) -Force; $out = $j }
  else { $out = [ordered]@{ result='FAIL'; stage=$Phase; runner_fail_reasons=@($fails) } }
  [IO.File]::WriteAllText($ex, ($out | ConvertTo-Json -Depth 6), (New-Object Text.UTF8Encoding $false))
  Write-Output ("VALIDATION FAIL: " + ($fails -join ' | '))
} else { Write-Output 'VALIDATION PASS' }
