param([string]$Root,[string]$Phase,[string]$SessionStart,[switch]$HasAsk)
$ErrorActionPreference='Stop'
$ex=Join-Path $Root 'EXIT_SEAM_R1.json'; $fails=New-Object Collections.Generic.List[string]
function Sha($p){(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower()}
try {
  if(!(Test-Path $ex)){throw 'EXIT_SEAM_R1.json missing'}
  $j=[IO.File]::ReadAllText($ex,[Text.Encoding]::UTF8)|ConvertFrom-Json
  $lock=[IO.File]::ReadAllText((Join-Path $Root 'RUNNING.lock'))|ConvertFrom-Json
  $banned=@('01a220d7-8c28-7160-b917-4939d3ee58ae','01a21faa-8829-74a3-882a-73268b8c21d4','01a21e20-c5bf-7972-a599-7a834fc17977','01a2087e-b17d-7d23-bc62-2fdadae911e8','01a2255e-93b2-77f3-b4e0-71dc168bf903')
  if(!$j.session -or $j.session -ne $lock.session -or ($banned -contains $j.session)){$fails.Add('session mismatch or banned resume')}
  if($HasAsk -or (Test-Path (Join-Path $Root 'ASK_SEAM_R1.json'))){
    if($j.result -eq 'PASS'){$fails.Add('open ASK cannot be PASS')}
  } elseif($j.result -ne 'PASS' -or $j.stage -ne 'SEAM_R1'){
    $fails.Add('EXIT not SEAM_R1 PASS')
  }
  $start=[DateTimeOffset]::Parse($SessionStart)
  if($j.result -eq 'PASS'){
    if(@($j.evidence).Count -eq 0){$fails.Add('empty evidence')}
    foreach($e in @($j.evidence)){
      if(!(Test-Path -LiteralPath $e.path)){$fails.Add("missing $($e.path)");continue}
      if((Sha $e.path) -ne $e.sha256.ToLower()){$fails.Add("SHA mismatch $($e.path)")}
      if((Get-Item -LiteralPath $e.path).LastWriteTimeUtc -le $start.UtcDateTime){$fails.Add("stale $($e.path)")}
    }
    $need=@('out\K2_007A01_v0_full_seam_r1.mp4','qa\ffprobe.json','qa\base_sha_before.json','qa\base_sha_after.json','qa\greybox_review.json','STATUS.md','work\K2_007A01_seam_r1.blend')
    foreach($n in $need){$p=Join-Path $Root $n;if(!(@($j.evidence)|Where-Object {$_.path -ieq $p})){$fails.Add("missing required evidence $n")}}
  }
  # Frozen inputs must remain unchanged regardless of PASS/FAIL/ASK
  $frozen=@(
    @{p='C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg6\work\K2_007A01_rerender_rg6.blend';s='604f8211f606f8e18186d7c94e66f8eee4e672e288e15c4e6c91aaf3e987ea43';n='work_rg6_source'},
    @{p=(Join-Path $Root 'raw\K2_007A01_full_0-26.mp4');s='2a1c82f0b319922c5ab62d8c0ac9abb04fae84901a1ab2cfb5561d486d05c169';n='film_0_26_copy'},
    @{p=(Join-Path $Root 'raw\K2_007A01_v0_rg6_S07-S10.mp4');s='e514d241d51f56fcd4bc4c39512dc9fce7470fb4fd4d6b25b8beede0cb05a7f9';n='film_rg6_copy'},
    @{p=(Join-Path $Root 'raw\K2_007A01_v0_full_preview_rg6.mp4');s='32ebe4614b250e0a014d326dc662d5b159a9d153dec7062d495d93ea5538907e';n='film_full_preview_copy'},
    @{p='C:\Users\Administrator\k2_scn01\v3e_r9_build\K2_SCN01_assembled_v3e_r9.blend';s='9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297';n='assembled'},
    @{p='C:\Users\Administrator\k2_scn01\v3e_r9_build\K2_SCN01_modules_v3e_r9.blend';s='17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399';n='modules'}
  )
  foreach($i in $frozen){ if(!(Test-Path -LiteralPath $i.p)){ $fails.Add("frozen missing $($i.n)"); continue }; if((Sha $i.p) -ne $i.s){ $fails.Add("frozen mutated $($i.n)") } }
} catch {$fails.Add($_.Exception.Message)}
$enc=New-Object Text.UTF8Encoding $false
if($fails.Count -gt 0){
  if(Test-Path $ex){Copy-Item $ex ($ex+'.prev_gate_'+(Get-Date -Format yyyyMMdd_HHmmssfff))}
  try{$j=[IO.File]::ReadAllText($ex)|ConvertFrom-Json}catch{$j=[pscustomobject]@{result='FAIL';stage='SEAM_R1';session='pending';evidence=@()}}
  $j|Add-Member -NotePropertyName result -NotePropertyValue FAIL -Force
  $j|Add-Member -NotePropertyName runner_gate_failures -NotePropertyValue @($fails.ToArray()) -Force
  [IO.File]::WriteAllText($ex,($j|ConvertTo-Json -Depth 50),$enc)
}
[IO.File]::WriteAllText((Join-Path $Root 'EXIT_SEAM_R1.runner_gate.json'),([ordered]@{at=(Get-Date -Format o);verdict=$(if($fails.Count){'FAIL'}else{'PASS'});fails=@($fails.ToArray())}|ConvertTo-Json -Depth 5),$enc)
if($fails.Count){Write-Output ('RUNNER_GATE FAIL '+($fails -join '; '));exit 1}else{Write-Output 'RUNNER_GATE PASS';exit 0}
