$ErrorActionPreference = 'Stop'
$wd = 'C:\Users\Administrator\AINW_AUDIT_JAR53'
$repo = 'C:\Users\Administrator\AINW_AUDIT_JAR53\AI-native-workflow'
$codex = 'C:\Program Files\WindowsApps\OpenAI.Codex_26.1201.5006.0_x64__2p2nqsd0c76g0\app\resources\codex.exe'
if (-not (Test-Path $codex)) {
  $cx = Get-ChildItem 'C:\Program Files\WindowsApps' -Directory -Filter 'OpenAI.Codex_*' -ErrorAction SilentlyContinue |
    ForEach-Object { $p = Join-Path $_.FullName 'app\resources\codex.exe'; if (Test-Path $p) { Get-Item $p } } |
    Sort-Object { [version]((($_.FullName -split 'OpenAI.Codex_')[1] -split '_')[0]) } -Descending | Select-Object -First 1
  if ($cx) { $codex = $cx.FullName }
}
$pyCmd = Get-Command python -ErrorAction SilentlyContinue
if (-not $pyCmd) { $pyCmd = Get-Command python3 -ErrorAction SilentlyContinue }
if (-not $pyCmd) { throw 'python_not_found' }
$py = $pyCmd.Source
if (-not (Test-Path $codex)) { throw "codex_missing: $codex" }
if (-not (Test-Path $wd)) { throw "workdir_missing: $wd" }
if (-not (Test-Path $repo)) { throw "repo_missing: $repo" }
if (Test-Path (Join-Path $wd 'RUNNING.lock')) { throw 'existing_RUNNING.lock' }
$runner = Join-Path $wd '_runner\runner.py'
New-Item -ItemType Directory -Force -Path (Join-Path $wd 'logs') | Out-Null
$outLog = Join-Path $wd 'logs\runner_launch.out.log'
$errLog = Join-Path $wd 'logs\runner_launch.err.log'
$psi = New-Object System.Diagnostics.ProcessStartInfo
$psi.FileName = $py
$psi.Arguments = '-u "' + $runner + '" --model gpt-6.2-astra --effort ultra --tier default --codex "' + $codex + '" --workdir "' + $wd + '" --repo "' + $repo + '"'
$psi.WorkingDirectory = $wd
$psi.UseShellExecute = $false
$psi.RedirectStandardOutput = $true
$psi.RedirectStandardError = $true
$psi.CreateNoWindow = $true
$p = New-Object System.Diagnostics.Process
$p.StartInfo = $psi
[void]$p.Start()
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
$msg = "started pid=$($p.Id) codex=$codex at $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')"
Set-Content -Path (Join-Path $wd 'logs\start_pid.txt') -Value $msg -Encoding UTF8
Write-Output $msg
Write-Output $p.Id
