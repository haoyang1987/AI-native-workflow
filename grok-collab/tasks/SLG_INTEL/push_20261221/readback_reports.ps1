$ErrorActionPreference = 'Stop'
$dir = 'C:\Users\Administrator\slg_intel\push_20261221'
foreach ($p in @(@('daily','755b24da-ec2c-4bd6-acca-669952a69382'), @('weekly','f50d56d3-495c-44a9-982f-5657aa2f5bd7'))) {
  $u = 'https://adclaw.funplus.com.cn/creativeplus/html_report/' + $p[1] + '/v1.html'
  $o = Join-Path $dir ('deployed_' + $p[0] + '_v1.html')
  $r = Invoke-WebRequest -Uri $u -OutFile $o -PassThru
  $txt = [IO.File]::ReadAllText($o, [Text.Encoding]::UTF8)
  $fffd = ([regex]::Matches($txt, [string][char]0xFFFD)).Count
  Write-Output ($p[0] + ' STATUS=' + [int]$r.StatusCode + ' SHA=' + (Get-FileHash -Algorithm SHA256 $o).Hash.ToLower() + ' BYTES=' + (Get-Item $o).Length + ' FFFD=' + $fffd)
}
