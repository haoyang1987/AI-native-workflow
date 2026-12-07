$ErrorActionPreference = 'Stop'
$Work = 'C:\Users\Administrator\Documents\Codex\2026-12-01\007_tech_plan_007p01'
$rels = @(
  'TECH_PLAN_007P01.md',
  'STATUS_TECH_PLAN_007P01.md',
  'EXIT_TECH_PLAN_007P01.json',
  'RUNNING_TECH_PLAN_007P01.lock',
  'HEADER_TECH_PLAN_007P01.json',
  'LAUNCH_TECH_PLAN_007P01.json',
  'HEADER_OK.flag',
  'materials\BRIEF_TECH_PLAN_007P01.md',
  'materials\CREATIVE_PLAN.md',
  'materials\TASK.md',
  'PROMPT_TECH_PLAN_007P01.md',
  'rules\AGENTS.md',
  'rules\START.md',
  'rules\K2.md',
  'rules\PLAYABLE_DEMO_WORKFLOW.md',
  'runner\EXIT_runner_TECH_PLAN_007P01.flag'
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
