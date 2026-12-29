$rd = 'C:\Users\Administrator\inc_b_v0_2_3_gate'
foreach ($pf in @("$rd\codex_incb023_gate_wrapper.pid")) {
  if (Test-Path $pf) {
    $old = Get-Content $pf
    if (Get-Process -Id $old -ErrorAction SilentlyContinue) {
      Write-Output ('ALREADY_RUNNING pid=' + $old + ' (' + $pf + ')')
      exit 0
    }
  }
}
$runner = "$rd\run_incb023_gate.ps1"
$p = Start-Process -FilePath powershell.exe -ArgumentList @('-NoProfile','-ExecutionPolicy','Bypass','-WindowStyle','Hidden','-File',$runner) -WorkingDirectory $rd -WindowStyle Hidden -PassThru
Write-Output ("STARTED pid={0}" -f $p.Id)
