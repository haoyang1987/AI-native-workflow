$ErrorActionPreference = 'Stop'
$dir = 'C:\Users\Administrator\slg_intel\push_20261214'
foreach ($p in @(@('daily','a58ae480-bde7-491b-91a0-80ed23bf2e47'), @('weekly','c50540c6-f49a-4e55-800e-32610e5b397b'))) {
  $u = 'https://adclaw.funplus.com.cn/creativeplus/html_report/' + $p[1] + '/v1.html'
  $o = Join-Path $dir ('deployed_' + $p[0] + '_v1.html')
  $r = Invoke-WebRequest -Uri $u -OutFile $o -PassThru
  Write-Output ($p[0] + ' STATUS=' + [int]$r.StatusCode + ' SHA=' + (Get-FileHash -Algorithm SHA256 $o).Hash.ToLower() + ' BYTES=' + (Get-Item $o).Length)
}
