$ErrorActionPreference = 'Stop'
$dir = 'C:\Users\Administrator\slg_intel\push_20261229'
$u = 'https://adclaw.funplus.com.cn/creativeplus/html_report/251cf7b1-5835-4b49-b6cd-e15f41b7868c/v1.html'
$o = Join-Path $dir 'deployed_daily_v1.html'
$r = Invoke-WebRequest -Uri $u -OutFile $o -PassThru
$txt = [IO.File]::ReadAllText($o, [Text.Encoding]::UTF8)
$fffd = ([regex]::Matches($txt, [string][char]0xFFFD)).Count
Write-Output ('STATUS=' + [int]$r.StatusCode + ' SHA=' + (Get-FileHash -Algorithm SHA256 $o).Hash.ToLower() + ' BYTES=' + (Get-Item $o).Length + ' FFFD=' + $fffd)
Write-Output ('HOST=' + $env:COMPUTERNAME)
