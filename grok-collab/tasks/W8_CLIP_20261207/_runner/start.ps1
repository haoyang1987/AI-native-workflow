$ErrorActionPreference = 'Stop'
$wd = 'C:\Users\Administrator\Documents\Codex\W8_CLIP_20261207'
$codex = 'C:\Program Files\WindowsApps\OpenAI.Codex_26.1201.5006.0_x64__2p2nqsd0c76g0\app\resources\codex.exe'
$pyCmd = Get-Command python -ErrorAction SilentlyContinue
if (-not $pyCmd) { $pyCmd = Get-Command python3 -ErrorAction SilentlyContinue }
if (-not $pyCmd) { throw 'python_not_found' }
$py = $pyCmd.Source
if (-not (Test-Path $codex)) { throw "codex_missing: $codex" }
if (Test-Path (Join-Path $wd 'RUNNING.lock')) { throw 'existing_RUNNING.lock' }
$runner = Join-Path $wd '_runner\runner.py'
New-Item -ItemType Directory -Force -Path (Join-Path $wd 'logs') | Out-Null
$outLog = Join-Path $wd 'logs\runner_launch.out.log'
$errLog = Join-Path $wd 'logs\runner_launch.err.log'
$psi = New-Object System.Diagnostics.ProcessStartInfo
$psi.FileName = $py
$psi.Arguments = '-u "' + $runner + '" --model gpt-6.2-astra --effort max --tier default --codex "' + $codex + '" --workdir "' + $wd + '"'
$psi.WorkingDirectory = $wd
$psi.UseShellExecute = $false
$psi.RedirectStandardOutput = $true
$psi.RedirectStandardError = $true
$psi.CreateNoWindow = $true
$p = New-Object System.Diagnostics.Process
$p.StartInfo = $psi
[void]$p.Start()
# Fire-and-forget drains so Start-Process-like return is immediate
$outFs = [System.IO.StreamWriter]::new($outLog, $false, [Text.UTF8Encoding]::new($false))
$errFs = [System.IO.StreamWriter]::new($errLog, $false, [Text.UTF8Encoding]::new($false))
Register-ObjectEvent -InputObject $p -EventName OutputDataReceived -MessageData $outFs -Action {
  if ($null -ne $EventArgs.Data) { $Event.MessageData.WriteLine($EventArgs.Data); $Event.MessageData.Flush() }
} | Out-Null
Register-ObjectEvent -InputObject $p -EventName ErrorDataReceived -MessageData $errFs -Action {
  if ($null -ne $EventArgs.Data) { $Event.MessageData.WriteLine($EventArgs.Data); $Event.MessageData.Flush() }
} | Out-Null
$p.BeginOutputReadLine()
$p.BeginErrorReadLine()
$msg = "started pid=$($p.Id) at $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')"
Set-Content -Path (Join-Path $wd 'logs\start_pid.txt') -Value $msg -Encoding UTF8
Write-Output $msg
Write-Output $p.Id
