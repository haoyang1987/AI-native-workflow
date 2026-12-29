$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new()
$OutputEncoding = [Console]::OutputEncoding
chcp 65001 | Out-Null

function Get-Sha256([string]$Path) {
  return (Get-FileHash -Algorithm SHA256 -Path $Path).Hash.ToLower()
}

$dir = 'C:\Users\Administrator\k2_ref_library\v8_3_1_20261123'
$src = Join-Path $dir 'k2_ref_library_v8_3_1.html'
$dep = Join-Path $dir 'deployed_v3.html'
$headers = Join-Path $dir 'deployed_v3.headers.txt'
$listOut = Join-Path $dir 'report_list_after.json'

Write-Output 'LIST_AFTER'
$list = & adclaw-cli report list --keyword '当前入口' --json
if ($list -is [System.Array]) { $listText = ($list -join [Environment]::NewLine) } else { $listText = [string]$list }
Set-Content -Path $listOut -Value $listText -Encoding utf8
Write-Output $listText

$url = 'https://adclaw.funplus.com.cn/creativeplus/html_report/c7ff5ea9-1201-4c52-b8e1-de30127ee996/v3.html'
Write-Output ("GET=" + $url)
# -L follow, dump headers, write body as binary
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
Write-Output 'HEADERS_HEAD'
Get-Content $headers -TotalCount 25

# Count U+FFFD in UTF-8 text
$py = @'
import pathlib,sys
p=pathlib.Path(sys.argv[1])
b=p.read_bytes()
t=b.decode("utf-8", errors="surrogateescape")
print("FFFD", t.count("�"))
print("HAS_CHARSET", "charset=utf-8" in t.lower() or "charset=\"utf-8\"" in t.lower() or "charset='utf-8'" in t.lower())
print("TITLE_OK", "v8.3.1" in t)
print("DAILY40", '灵感日报（40）' in t)
print("DAILY23", 'id="daily-2026-11-23"' in t)
print("W6", 'id="dir-inc-w6-84"' in t and 'id="dir-inc-w6-93"' in t)
print("CARDS", t.count('class="card daily-card"'))
'@
$pyPath = Join-Path $dir 'check_deployed.py'
Set-Content -Path $pyPath -Value $py -Encoding utf8
python $pyPath $dep
