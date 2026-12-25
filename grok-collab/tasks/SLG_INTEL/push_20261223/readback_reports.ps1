$ErrorActionPreference = 'Stop'
$dir = 'C:\Users\Administrator\slg_intel\push_20261223'
$u = 'https://adclaw.funplus.com.cn/creativeplus/html_report/ca9a09ee-9540-4795-9351-52c2a49d42ab/v1.html'
$o = Join-Path $dir 'deployed_daily_v1.html'
$r = Invoke-WebRequest -Uri $u -OutFile $o -PassThru
$txt = [IO.File]::ReadAllText($o, [Text.Encoding]::UTF8)
$fffd = ([regex]::Matches($txt, [string][char]0xFFFD)).Count
Write-Output ('STATUS=' + [int]$r.StatusCode + ' SHA=' + (Get-FileHash -Algorithm SHA256 $o).Hash.ToLower() + ' BYTES=' + (Get-Item $o).Length + ' FFFD=' + $fffd)
Write-Output ('HOST=' + $env:COMPUTERNAME)
