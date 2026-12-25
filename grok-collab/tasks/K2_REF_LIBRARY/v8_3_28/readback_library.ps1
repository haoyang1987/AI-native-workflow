$ErrorActionPreference = 'Stop'
$dir = 'C:\Users\Administrator\k2_ref_library\v8_3_28_20261224'
$u = 'https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v22.html'
$o = Join-Path $dir 'deployed_v22.html'
$r = Invoke-WebRequest -Uri $u -OutFile $o -PassThru
$txt = [IO.File]::ReadAllText($o, [Text.Encoding]::UTF8)
$fffd = ([regex]::Matches($txt, [string][char]0xFFFD)).Count
Write-Output ('STATUS=' + [int]$r.StatusCode + ' SHA=' + (Get-FileHash -Algorithm SHA256 $o).Hash.ToLower() + ' BYTES=' + (Get-Item $o).Length + ' FFFD=' + $fffd)
