# Install r3 runner files into existing echo_s5d_a2_r2 tree. ASCII. Do not unpack, do not touch r2 zip/A1.
$ErrorActionPreference = 'Stop'
$SEG = 'C:\Users\Administrator\echo_s5d_a2_r2'
$SRC = 'C:\Users\Administrator\_runner_exec\echo_S5d_A2_r3_payload'
if (-not (Test-Path "$SRC\run_s5d_a2_r3.ps1")) { Write-Output 'INSTALL_FAIL missing payload'; exit 1 }
if (-not (Test-Path $SEG)) { Write-Output 'INSTALL_FAIL missing seg'; exit 1 }
New-Item -ItemType Directory -Force "$SEG\runner", "$SEG\runner\logs", "$SEG\in" | Out-Null
# Copy briefs and runner files; do not delete existing r2 runner files or logs.
Copy-Item -Force "$SRC\in\BRIEF_S5d_A2_r3.md" "$SEG\in\BRIEF_S5d_A2_r3.md"
# r2/original briefs should already be present; refresh only if sha matches later prestart.
foreach ($f in @(
  'gate_s5d_a2_r3.py','run_s5d_a2_r3.ps1','prestart_s5d_a2_r3.ps1','_start_s5d_a2_r3.ps1',
  'check_s5d_a2_r3.ps1','wait_header_s5d_a2_r3.ps1','prompt_S5d_A2_r3.md',
  'EXPECTED_SHA_S5d_A2_r3.txt','BASE_SHA256SUMS.txt'
)) {
  Copy-Item -Force "$SRC\$f" "$SEG\runner\$f"
}
Write-Output 'INSTALL_OK'
Get-ChildItem "$SEG\runner\*_r3*" , "$SEG\in\BRIEF_S5d_A2_r3.md" | ForEach-Object { $_.FullName + ' ' + $_.Length }
