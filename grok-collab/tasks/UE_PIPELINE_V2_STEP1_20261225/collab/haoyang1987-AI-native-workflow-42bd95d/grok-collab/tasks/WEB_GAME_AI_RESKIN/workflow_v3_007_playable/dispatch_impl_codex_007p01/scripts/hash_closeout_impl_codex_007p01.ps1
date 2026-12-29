$ErrorActionPreference = 'Stop'
$Work = 'C:\Users\Administrator\Documents\Codex\2026-12-01\007_impl_codex_007p01'
$rels = @(
  'STATUS_IMPL_CODEX_007P01.md',
  'EXIT_IMPL_CODEX_007P01.json',
  'RUNNING_IMPL_CODEX_007P01.lock',
  'RUNNING_IMPL_CODEX_007P01.lock.pc',
  'RUNNING_IMPL_CODEX_007P01.lock.exited',
  'HEADER_IMPL_CODEX_007P01.json',
  'LAUNCH_IMPL_CODEX_007P01.json',
  'DEADLINE_IMPL_CODEX_007P01.json',
  'HEADER_OK.flag',
  'materials\BRIEF_IMPL_007P01.md',
  'materials\TECH_PLAN_007P01.md',
  'materials\FREEZE_TECH_PLAN_007P01.md',
  'materials\CREATIVE_PLAN.md',
  'PROMPT_IMPL_CODEX_007P01.md',
  'rules\AGENTS.md',
  'rules\START.md',
  'rules\K2.md',
  'rules\PLAYABLE_DEMO_WORKFLOW.md',
  'runner\EXIT_runner_IMPL_CODEX_007P01.flag'
)
foreach ($rel in $rels) {
  $fp = Join-Path $Work $rel
  if (Test-Path -LiteralPath $fp) {
    $h = (Get-FileHash -LiteralPath $fp -Algorithm SHA256).Hash.ToLower()
    $n = (Get-Item -LiteralPath $fp).Length
    Write-Output ($h + '  ' + $n + '  ' + $rel)
  } else {
    Write-Output ('MISSING  0  ' + $rel)
  }
}
