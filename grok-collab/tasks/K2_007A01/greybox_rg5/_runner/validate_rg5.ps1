# RG5 adaptation of ref/templates/validate_exit_RG2.ps1. The outer runner owns EXIT.
param([Parameter(Mandatory=$true)][string]$Root,[string]$Phase='RG5',
      [Parameter(Mandatory=$true)][string]$SessionStart,[switch]$HasAsk)
$ErrorActionPreference='Stop'
$fails=New-Object 'Collections.Generic.List[string]'
$checked=New-Object 'Collections.Generic.List[string]'
try {
  if($Phase -ne 'RG5' -or $HasAsk -or (Test-Path -LiteralPath (Join-Path $Root 'ASK_RG5.json'))){throw 'stage or ASK'}
  $ex=Get-Content -LiteralPath (Join-Path $Root 'EXIT_RG5.json') -Raw -Encoding UTF8 | ConvertFrom-Json
  $status=[IO.File]::ReadAllText((Join-Path $Root 'STATUS.md'),[Text.Encoding]::UTF8)
  $start=[DateTimeOffset]::Parse($SessionStart).UtcDateTime
  if($ex.result -ne 'PASS' -or $ex.stage -ne $Phase -or $ex.session -notmatch '^[0-9a-f-]{36}$'){throw 'missing PASS/session'}
  $head=Get-Content -LiteralPath (Join-Path $Root 'logs/HEADER_RG5.txt') -Raw -Encoding UTF8 | ConvertFrom-StringData
  if($head.session -ne $ex.session -or $head.result -ne 'HEADER_OK' -or $head.model -ne 'gpt-6.2-astra' -or $head.effort -ne 'ultra'){throw 'session header'}
  foreach($e in $ex.evidence){
    $p=[IO.Path]::GetFullPath($e.path)
    if(!$p.StartsWith(([IO.Path]::GetFullPath($Root).TrimEnd('\')+'\'),[StringComparison]::OrdinalIgnoreCase)){throw "outside W: $p"}
    if($checked.Contains($p) -or !$e.check){throw "invalid evidence: $p"}
    $actual=(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower()
    if($e.sha256 -cne $actual -or (Get-Item -LiteralPath $p).LastWriteTimeUtc -le $start){throw "stale or SHA: $p"}
    if($p -ne (Join-Path $Root 'STATUS.md') -and (!$status.Contains($p) -or !$status.Contains($actual))){throw "STATUS missing evidence: $p"}
    $checked.Add($p)
  }
  if($status -notmatch '[\u4e00-\u9fff]' -or $status -notmatch 'failures=0'){throw 'STATUS'}
  & python -B (Join-Path $Root '_runner/rg5_semantics.py') $Root final
  if($LASTEXITCODE -ne 0){throw 'RG5 semantic check failed'}
}catch{$fails.Add($_.Exception.Message)}
$result=if($fails.Count){'FAIL'}else{'PASS'}
$record=[ordered]@{verdict=$result;session_start=$SessionStart;validated_at=(Get-Date -Format o);checked=$checked.ToArray();fails=$fails.ToArray()}
[IO.File]::WriteAllText((Join-Path $Root 'EXIT_RG5.validation.json'),($record|ConvertTo-Json -Depth 5),(New-Object Text.UTF8Encoding $false))
Write-Output ("RG5 validation " + $result + " " + ($fails -join ' | '))
if($fails.Count){exit 1}
exit 0
