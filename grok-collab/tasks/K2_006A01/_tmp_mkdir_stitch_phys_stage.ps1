$ErrorActionPreference='Stop'
$Stage='C:\Users\Administrator\k2_replica\_stitch_phys_stage'
$Src=Join-Path $Stage 'src'
# never touch _stitch_stage (007) or K2_006A01_stitch (voided)
if (Test-Path $Stage) {
  $items=@(Get-ChildItem -LiteralPath $Stage -Force)
  Write-Output ('STAGE_EXISTS count=' + $items.Count)
} else {
  New-Item -ItemType Directory -Force -Path $Stage | Out-Null
  Write-Output 'STAGE_CREATED'
}
if (-not (Test-Path $Src)) {
  New-Item -ItemType Directory -Force -Path $Src | Out-Null
  Write-Output 'SRC_CREATED'
} else { Write-Output 'SRC_EXISTS' }
Write-Output ('STAGE=' + (Get-Item $Stage).FullName)
Write-Output 'MKDIR_OK'
