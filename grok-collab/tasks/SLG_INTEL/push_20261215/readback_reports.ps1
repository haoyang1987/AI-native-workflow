$ErrorActionPreference = 'Stop'
$dir = 'C:\Users\Administrator\slg_intel\push_20261215'
$pairs = New-Object System.Collections.ArrayList
[void]$pairs.Add(@('daily','7bb96ed2-c5ce-4fc5-beec-22de882e5d79'))
foreach ($p in $pairs) {
  $u = 'https://adclaw.funplus.com.cn/creativeplus/html_report/' + $p[1] + '/v1.html'
  $o = Join-Path $dir ('deployed_' + $p[0] + '_v1.html')
  $r = Invoke-WebRequest -Uri $u -OutFile $o -PassThru
  Write-Output ($p[0] + ' URL=' + $u + ' STATUS=' + [int]$r.StatusCode + ' SHA=' + (Get-FileHash -Algorithm SHA256 $o).Hash.ToLower() + ' BYTES=' + (Get-Item $o).Length + ' CTYPE=' + $r.Headers['Content-Type'])
}
