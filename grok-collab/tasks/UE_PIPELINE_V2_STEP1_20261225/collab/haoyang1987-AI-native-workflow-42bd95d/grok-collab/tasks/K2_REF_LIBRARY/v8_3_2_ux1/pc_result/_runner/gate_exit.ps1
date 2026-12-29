param([string]$Root,[string]$Phase,[string]$SessionStart,[switch]$HasAsk)
$ErrorActionPreference='Stop'
$ep=Join-Path $Root "EXIT_$Phase.json"
$fails=New-Object System.Collections.ArrayList
$checked=New-Object System.Collections.ArrayList
$start=[DateTimeOffset]::Parse($SessionStart).LocalDateTime
$j=$null
try {
 if(-not (Test-Path $ep)){throw 'EXIT missing'}
 $j=Get-Content $ep -Raw -Encoding UTF8 | ConvertFrom-Json
 if($HasAsk){throw 'ASK unresolved'}
 if($j.result -ne 'PASS'){throw "result=$($j.result)"}
 if($j.stage -ne $Phase){throw 'stage mismatch'}
 if(-not $j.session -or $j.session -eq 'pending'){throw 'session missing'}
 $h=Get-Content (Join-Path $Root "logs\HEADER_$Phase.txt") -Raw -Encoding UTF8
 if($h -notmatch 'result=HEADER_OK' -or $h -notmatch 'model=gpt-6.2-sol' -or $h -notmatch 'effort=max'){throw 'HEADER mismatch'}
 if(@($j.evidence).Count -lt 4){throw 'evidence too few'}
 foreach($e in $j.evidence){
  $p=[string]$e.path
  if(-not [IO.Path]::IsPathRooted($p)){$p=Join-Path $Root $p}
  if(-not ([IO.Path]::GetFullPath($p)).StartsWith(([IO.Path]::GetFullPath($Root)+'\'),[StringComparison]::OrdinalIgnoreCase)){throw "outside root: $p"}
  if(-not (Test-Path -LiteralPath $p)){throw "missing: $p"}
  $sha=(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower()
  if($sha -ne ([string]$e.sha256).ToLower()){throw "sha mismatch: $p"}
  if((Get-Item -LiteralPath $p).LastWriteTime -le $start){throw "stale: $p"}
  [void]$checked.Add(@{check=$e.check;path=$p;sha256=$sha})
 }
 foreach($name in @('STATUS.md','PRESERVATION.md','VALIDATION.json','PUBLISH_PREP.md','output\k2_ref_library_v8_3_2.html')){
  $p=Join-Path $Root $name
  if(-not (Test-Path $p)){throw "required missing: $name"}
  if(-not (@($checked | Where-Object {$_.path -eq $p}).Count)){throw "required evidence absent: $name"}
 }
 $html=Join-Path $Root 'output\k2_ref_library_v8_3_2.html'
 $sha=(Get-FileHash $html -Algorithm SHA256).Hash.ToLower()
 $status=Get-Content (Join-Path $Root 'STATUS.md') -Raw -Encoding UTF8
 if($status -notmatch $sha){throw 'STATUS missing matching HTML sha'}
 $manifest=Get-Content (Join-Path $Root 'input_manifest.json') -Raw -Encoding UTF8 | ConvertFrom-Json
 foreach($m in $manifest){$sha=(Get-FileHash (Join-Path $Root $m.path) -Algorithm SHA256).Hash.ToLower(); if($sha -ne $m.sha256){throw "input mutated $($m.path)"}}
}catch{[void]$fails.Add([string]$_)}
if($fails.Count -gt 0){if(-not $j){$j=[pscustomobject]@{result='FAIL';session='unknown';stage=$Phase;evidence=@()}}; $j.result='FAIL'; $j | Add-Member -NotePropertyName runner_failures -NotePropertyValue @($fails) -Force; [IO.File]::WriteAllText($ep,($j|ConvertTo-Json -Depth 12),(New-Object Text.UTF8Encoding $false))}
$v=[ordered]@{verdict=$(if($fails.Count){'FAIL'}else{'PASS'});checked_at=(Get-Date).ToString('o');session_start=$SessionStart;checked=@($checked);fails=@($fails)}
[IO.File]::WriteAllText((Join-Path $Root 'EXIT_UX1.runner_validation.json'),($v|ConvertTo-Json -Depth 12),(New-Object Text.UTF8Encoding $false))
Write-Output ($v|ConvertTo-Json -Depth 12)
if($fails.Count){exit 2}else{exit 0}
