$ErrorActionPreference = 'Stop'
$dst = 'C:\Users\Administrator\k2_008p01\dispatch_presets'
$base = 'C:\Users\Administrator\k2_008p01'
function Mv($from, $to) {
  if (-not (Test-Path $from)) { throw "missing $from" }
  New-Item -ItemType Directory -Force -Path (Split-Path $to) | Out-Null
  Move-Item -Force $from $to
}
Mv (Join-Path $base '_xfer_BRIEF.md') (Join-Path $dst 'BRIEF.md')
Copy-Item -Force (Join-Path $dst 'BRIEF.md') (Join-Path $dst 'BRIEF_PRESETS_CODEX_008P01.md')
Mv (Join-Path $base '_xfer_prompt_PRESETS.txt') (Join-Path $dst 'prompt_PRESETS.txt')
Mv (Join-Path $base '_xfer_TASK.md') (Join-Path $dst 'TASK.md')
Mv (Join-Path $base '_xfer_AGENTS.md') (Join-Path $dst '_rules\AGENTS.md')
Mv (Join-Path $base '_xfer_PRESET_SPEC.md') (Join-Path $dst 'materials\PRESET_SPEC.md')
Mv (Join-Path $base '_xfer_GEMINI_STATUS.md') (Join-Path $dst 'materials\GEMINI_STATUS.md')
Mv (Join-Path $base '_xfer_KOA_NOTES.md') (Join-Path $dst 'materials\KOA_18888U01_NOTES_FROM_FRAMES.md')
Mv (Join-Path $base '_xfer_lastwar_refs.md') (Join-Path $dst 'materials\lastwar_gate_refs_20261017.md')
Mv (Join-Path $base '_xfer_CREATIVE_PLAN.md') (Join-Path $dst 'materials\CREATIVE_PLAN.md')
Mv (Join-Path $base '_xfer_CREATIVE_PLAN.html') (Join-Path $dst 'materials\CREATIVE_PLAN.html')
(Get-Item (Join-Path $dst 'TASK.md')).LastWriteTime = (Get-Date).AddMinutes(-2)
(Get-Item (Join-Path $dst 'BRIEF.md')).LastWriteTime = Get-Date
$head = (git -C (Join-Path $base 'AI-native-workflow') rev-parse HEAD).Trim()
if ($head -ne 'dbdf988bab2689434712e36fb5f191f524a15bff') { throw "HEAD $head" }
Write-Output ('BRIEF_SHA=' + (Get-FileHash (Join-Path $dst 'BRIEF.md') -Algorithm SHA256).Hash)
Write-Output ('PRESET_SPEC_SHA=' + (Get-FileHash (Join-Path $dst 'materials\PRESET_SPEC.md') -Algorithm SHA256).Hash)
Write-Output ('CREATIVE_MD_SHA=' + (Get-FileHash (Join-Path $dst 'materials\CREATIVE_PLAN.md') -Algorithm SHA256).Hash)
Write-Output ('HEAD=' + $head)
Get-ChildItem $dst -Recurse -File | ForEach-Object { $_.FullName.Replace($dst + '\','') }

# launch script
$launch = @'
$ErrorActionPreference = "Stop"
$Root = "C:\Users\Administrator\k2_008p01\dispatch_presets"
$runner = Join-Path $Root "run_codex_presets.ps1"
$prompt = Join-Path $Root "prompt_PRESETS.txt"
$log = Join-Path $Root "logs\launcher_presets.out.log"
New-Item -ItemType Directory -Force (Join-Path $Root "logs") | Out-Null
$argList = @(
  "-NoProfile","-ExecutionPolicy","Bypass","-File",$runner,
  "-Phase","PRESETS",
  "-Prompt",$prompt,
  "-Model","gpt-6.2-astra",
  "-Effort","ultra",
  "-Speed","default",
  "-Hop","1",
  "-Root",$Root,
  "-Repo","C:\Users\Administrator\k2_008p01\AI-native-workflow",
  "-Validator",(Join-Path $Root "validate_exit.ps1")
)
$p = Start-Process -FilePath powershell.exe -ArgumentList $argList -WorkingDirectory $Root -WindowStyle Hidden -PassThru -RedirectStandardOutput $log -RedirectStandardError (Join-Path $Root "logs\launcher_presets.err.log")
Set-Content -Path (Join-Path $Root "logs\launcher_pid.txt") -Value $p.Id -Encoding ASCII
Write-Output ("launcher_pid=" + $p.Id)
'@
[IO.File]::WriteAllText((Join-Path $dst 'launch_presets.ps1'), $launch, (New-Object Text.UTF8Encoding $false))

# dry-run first
& powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $dst 'run_codex_presets.ps1') -Phase PRESETS -Prompt (Join-Path $dst 'prompt_PRESETS.txt') -Model gpt-6.2-astra -Effort ultra -Speed default -Hop 1 -Root $dst -Repo (Join-Path $base 'AI-native-workflow') -Validator (Join-Path $dst 'validate_exit.ps1') -DryRun
if ($LASTEXITCODE -ne 0) { throw "DryRun failed $LASTEXITCODE" }
Write-Output 'DRYRUN_OK'

# real launch
& powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $dst 'launch_presets.ps1')
Start-Sleep -Seconds 8
if (Test-Path (Join-Path $dst 'RUNNING.lock')) {
  Write-Output 'LOCK:'
  Get-Content (Join-Path $dst 'RUNNING.lock') -Raw
} else {
  Write-Output 'NO_LOCK_YET'
  if (Test-Path (Join-Path $dst 'logs\launcher_presets.out.log')) { Get-Content (Join-Path $dst 'logs\launcher_presets.out.log') -Raw }
  if (Test-Path (Join-Path $dst 'logs\launcher_presets.err.log')) { Get-Content (Join-Path $dst 'logs\launcher_presets.err.log') -Raw }
  if (Test-Path (Join-Path $dst 'logs\codex_PRESETS_exec.log')) { Get-Content (Join-Path $dst 'logs\codex_PRESETS_exec.log') -Tail 40 }
}
