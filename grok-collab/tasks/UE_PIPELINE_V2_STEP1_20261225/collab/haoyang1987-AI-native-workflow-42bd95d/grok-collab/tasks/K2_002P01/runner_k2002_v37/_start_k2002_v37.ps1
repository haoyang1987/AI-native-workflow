$runner = 'C:\Users\Administrator\k2_002_v3_7\run_k2002_v37.ps1'
$pidFile = 'C:\Users\Administrator\k2_002_v3_7\codex_k2002_v37_wrapper.pid'
if (Test-Path $pidFile) {
  $old = [int]((Get-Content $pidFile -Raw).Trim())
  $pr = Get-Process -Id $old -ErrorAction SilentlyContinue
  if ($pr -and $pr.ProcessName -match 'powershell') { Write-Output ("ALREADY_RUNNING pid={0}" -f $old); exit 0 }
}
$p = Start-Process -FilePath powershell.exe -ArgumentList @('-NoProfile','-ExecutionPolicy','Bypass','-WindowStyle','Hidden','-File',$runner) -WorkingDirectory 'C:\Users\Administrator\k2_002_v3_7' -WindowStyle Hidden -PassThru
Write-Output ("STARTED pid={0}" -f $p.Id)
