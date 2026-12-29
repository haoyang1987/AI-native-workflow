$ErrorActionPreference = 'Stop'
$dir = 'C:\Users\Administrator\k2_ref_library\v8_3_32_20261229'
$u = 'https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v25.html'
$o = Join-Path $dir 'deployed_v25.html'
$r = Invoke-WebRequest -Uri $u -OutFile $o -PassThru
$bytes = [IO.File]::ReadAllBytes($o)
$txt = [Text.Encoding]::UTF8.GetString($bytes)
$fffd = ([regex]::Matches($txt, [string][char]0xFFFD)).Count
Write-Output ('STATUS=' + [int]$r.StatusCode + ' SHA=' + (Get-FileHash -Algorithm SHA256 $o).Hash.ToLower() + ' BYTES=' + $bytes.Length + ' FFFD=' + $fffd)
Write-Output ('BOM=' + ($(if ($bytes.Length -ge 3 -and $bytes[0] -eq 0xEF -and $bytes[1] -eq 0xBB -and $bytes[2] -eq 0xBF) { 'yes' } else { 'no' })))
