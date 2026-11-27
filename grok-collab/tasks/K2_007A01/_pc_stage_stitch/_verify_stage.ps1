# Verify _stitch_stage SHAs against the current dispatch pack. Read-only.
$ErrorActionPreference='Stop'
$Stage='C:\Users\Administrator\k2_replica\_stitch_stage'
function Get-Sha256($f){ (Get-FileHash $f -Algorithm SHA256).Hash.ToLower() }
$exp = @{
  'AGENTS.md'='0b557dc3de500a39318b863997141d89a509b2423734806f58363bfa5723acfc'
  'BRIEF.md'='20b48cbed9e514be505d77fcad3e8c00cb4ecf3e4c982148e2313cfc5c2fa737'
  'K2.md'='6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505'
  'TASK.md'='941ff76cf0ec78a4b25b7fd65c2e0b14ae2babcc8be0a793f04afd6480734a4d'
  'check_header.ps1'='4fcb0cf4339c15169620568bc999f003b9356a47c1a1fa799aa591ca239e4a54'
  'launch.ps1'='a85f90a69077f4e0addeb0198f94ef050c8e20dbf317027f1c25a4f6c484fd13'
  'launch_if_free.ps1'='cf08760a0282c0a31b6986d183d7253b50bce2c8c9acbfa3e866c10d9e563627'
  'prompt_STITCH.txt'='1fed84d26cfa4abf43d628852b0f39e0bba038b0f5992d0816ebfd357b95277f'
  'run_codex_stitch.ps1'='2abc458d44dda127464971ef07c4e3432725418a03e6d6f9d956e89ddfbea260'
  'run_live_playback.py'='20c359b85095aff7f2d0dbda332c2969cf0dcead05a4f762ee92f23963ad4597'
  'setup_stitch.ps1'='090cc69f60a7b7dda3ecafc9a38e8fa5c223ec80adbfe2028e9e7a252ad820f4'
  'validate_exit.ps1'='eb72d7b1e67e7dd096994bdb5757fb93ee5b990cd2ffb0d9e5db50c92e9735ef'
  'wait_header.ps1'='0a6ca6360412b76f6c08432491c2805865299b45eaad6c82977227c12c782673'
}
$bad=0
foreach ($name in ($exp.Keys | Sort-Object)) {
  $f = Join-Path $Stage $name
  if (-not (Test-Path $f)) { Write-Output ("MISSING " + $name); $bad++; continue }
  $h = Get-Sha256 $f
  if ($h -eq $exp[$name]) { Write-Output ("OK " + $name + " " + $h) }
  else { Write-Output ("MISMATCH " + $name + " got=" + $h + " exp=" + $exp[$name]); $bad++ }
}
if ($bad -gt 0) { Write-Output ("VERIFY_FAIL count=" + $bad); exit 2 }
Write-Output 'VERIFY_OK'
