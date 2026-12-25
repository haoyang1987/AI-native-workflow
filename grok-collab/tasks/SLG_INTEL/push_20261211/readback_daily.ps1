$ErrorActionPreference = 'Stop'
$u = 'https://adclaw.funplus.com.cn/creativeplus/html_report/f92386d0-65f8-4dd1-9d6e-bdb4aa34e3fe/v1.html'
$o = 'C:\Users\Administrator\slg_intel\push_20261211\deployed_daily_v1.html'
$r = Invoke-WebRequest -Uri $u -OutFile $o -PassThru
Write-Output ('STATUS=' + [int]$r.StatusCode)
Write-Output ('CT=' + $r.Headers['Content-Type'])
Write-Output ('SHA=' + (Get-FileHash -Algorithm SHA256 $o).Hash.ToLower())
Write-Output ('BYTES=' + (Get-Item $o).Length)
