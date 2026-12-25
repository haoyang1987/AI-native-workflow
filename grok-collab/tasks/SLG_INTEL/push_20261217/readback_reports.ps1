$ErrorActionPreference = 'Stop'
$d = 'C:\Users\Administrator\slg_intel\push_20261217'
$u = 'https://adclaw.funplus.com.cn/creativeplus/html_report/6a819207-57a9-4e7d-be46-816fd4b0a83d/v1.html'
$o = Join-Path $d 'deployed_daily_v1.html'
$r = Invoke-WebRequest -Uri $u -OutFile $o -PassThru
$txt = [IO.File]::ReadAllText($o, [Text.Encoding]::UTF8)
Write-Output ('STATUS=' + [int]$r.StatusCode + ' SHA=' + (Get-FileHash -Algorithm SHA256 $o).Hash.ToLower() + ' BYTES=' + (Get-Item $o).Length + ' CTYPE=' + $r.Headers['Content-Type'] + ' FFFD=' + ([regex]::Matches($txt, [string][char]0xFFFD).Count))
