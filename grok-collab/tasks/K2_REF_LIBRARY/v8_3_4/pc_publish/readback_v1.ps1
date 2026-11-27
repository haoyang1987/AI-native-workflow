$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new()
$OutputEncoding = [Console]::OutputEncoding
chcp 65001 | Out-Null

function Get-Sha256([string]$Path) {
  return (Get-FileHash -Algorithm SHA256 -Path $Path).Hash.ToLower()
}

$dir = 'C:\Users\Administrator\k2_ref_library\v8_3_4_20261125'
$src = Join-Path $dir 'k2_ref_library_v8_3_4.html'
$dep = Join-Path $dir 'deployed_new_v1.html'
$headers = Join-Path $dir 'deployed_new_v1.headers.txt'
$listNew = Join-Path $dir 'report_list_after_v834.json'
$listOld = Join-Path $dir 'report_list_after_v831.json'
$listId = Join-Path $dir 'report_list_after_newid.json'
$url = 'https://adclaw.funplus.com.cn/creativeplus/html_report/7cb15bca-102d-4bb7-9bac-bd558eceaf01/v1.html'
$newId = '7cb15bca-102d-4bb7-9bac-bd558eceaf01'

Write-Output ("WHEN=" + (Get-Date -Format 'yyyy-MM-dd HH:mm:ss zzz'))
Write-Output "==== LIST_KEYWORD_v834 ===="
$a = & adclaw-cli report list --keyword "v8.3.4" --json
if ($a -is [System.Array]) { $aText = ($a -join [Environment]::NewLine) } else { $aText = [string]$a }
Write-Output $aText
Set-Content -Path $listNew -Value $aText -Encoding utf8

Write-Output "==== LIST_KEYWORD_NEWID ===="
$b = & adclaw-cli report list --keyword $newId --json
if ($b -is [System.Array]) { $bText = ($b -join [Environment]::NewLine) } else { $bText = [string]$b }
Write-Output $bText
Set-Content -Path $listId -Value $bText -Encoding utf8

Write-Output "==== LIST_KEYWORD_v831 ===="
$c = & adclaw-cli report list --keyword "v8.3.1" --json
if ($c -is [System.Array]) { $cText = ($c -join [Environment]::NewLine) } else { $cText = [string]$c }
Write-Output $cText
Set-Content -Path $listOld -Value $cText -Encoding utf8

Write-Output ("GET=" + $url)
curl.exe -sS -L -D $headers -o $dep --url $url
if ($LASTEXITCODE -ne 0) { throw "curl failed $LASTEXITCODE" }

$srcSha = Get-Sha256 $src
$depSha = Get-Sha256 $dep
$srcLen = (Get-Item $src).Length
$depLen = (Get-Item $dep).Length
Write-Output ("SRC_SHA=" + $srcSha)
Write-Output ("SRC_BYTES=" + $srcLen)
Write-Output ("DEP_SHA=" + $depSha)
Write-Output ("DEP_BYTES=" + $depLen)
Write-Output ("SHA_EQUAL=" + ($srcSha -eq $depSha))
Write-Output 'HEADERS'
Get-Content $headers | Write-Output

Write-Output '==== CONTENT_CHECK ===='
$pyPath = Join-Path $dir 'check_deployed_v1.py'
python $pyPath $dep


$nodeOut = Join-Path $dir 'deployed_new_v1_node_check.txt'
try {
  & node --check $dep 2>&1 | Set-Content -Path $nodeOut -Encoding utf8
  Write-Output ("NODE_CHECK_EXIT=" + $LASTEXITCODE)
} catch {
  Write-Output ("NODE_CHECK_ERROR=" + $_)
}
if (Test-Path $nodeOut) { Get-Content $nodeOut | Write-Output }

Write-Output "READBACK_DONE"
