$ErrorActionPreference = 'Stop'
$dir = 'C:\Users\Administrator\slg_intel\push_20261228'
$items = @(
  @{ u = 'https://adclaw.funplus.com.cn/creativeplus/html_report/dc1f69ab-4e93-41af-bf25-a709fb8e4286/v1.html'; o = 'deployed_daily_v1.html' },
  @{ u = 'https://adclaw.funplus.com.cn/creativeplus/html_report/48fba999-3a30-4911-8a5f-b0bbc66083f4/v1.html'; o = 'deployed_weekly_v1.html' }
)
foreach ($it in $items) {
  $o = Join-Path $dir $it.o
  $r = Invoke-WebRequest -Uri $it.u -OutFile $o -PassThru
  $txt = [IO.File]::ReadAllText($o, [Text.Encoding]::UTF8)
  $fffd = ([regex]::Matches($txt, [string][char]0xFFFD)).Count
  Write-Output ($it.o + ' STATUS=' + [int]$r.StatusCode + ' SHA=' + (Get-FileHash -Algorithm SHA256 $o).Hash.ToLower() + ' BYTES=' + (Get-Item $o).Length + ' FFFD=' + $fffd)
}
Write-Output ('HOST=' + $env:COMPUTERNAME)
