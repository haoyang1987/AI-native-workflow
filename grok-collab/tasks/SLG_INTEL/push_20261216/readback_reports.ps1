$ErrorActionPreference = 'Stop'
$d = 'C:\Users\Administrator\slg_intel\push_20261216'
$u = 'https://adclaw.funplus.com.cn/creativeplus/html_report/12bf6ade-4208-46c0-8a3c-369b307bdbf8/v1.html'
$o = Join-Path $d 'deployed_daily_v1.html'
$r = Invoke-WebRequest -Uri $u -OutFile $o -PassThru
$txt = [IO.File]::ReadAllText($o, [Text.Encoding]::UTF8)
Write-Output ('STATUS=' + [int]$r.StatusCode + ' SHA=' + (Get-FileHash -Algorithm SHA256 $o).Hash.ToLower() + ' BYTES=' + (Get-Item $o).Length + ' CTYPE=' + $r.Headers['Content-Type'] + ' FFFD=' + ([regex]::Matches($txt, [string][char]0xFFFD).Count))
