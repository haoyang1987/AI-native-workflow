$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new()
$OutputEncoding = [Console]::OutputEncoding
chcp 65001 | Out-Null

function Get-Sha256([string]$Path) {
  return (Get-FileHash -Algorithm SHA256 -Path $Path).Hash.ToLower()
}

$dir = 'C:\Users\Administrator\k2_ref_library\v8_3_1_20261123'
$file = Join-Path $dir 'k2_ref_library_v8_3_1.html'
$metaPath = Join-Path $dir 'upload_meta.json'
$listOut = Join-Path $dir 'report_list_before.json'
$out = Join-Path $dir 'update_library.json'

$meta = Get-Content -Raw -Encoding UTF8 $metaPath | ConvertFrom-Json
$sha = Get-Sha256 $file
Write-Output ("LIB_SHA=" + $sha)
if ($sha -ne $meta.expectSha) { throw "library sha mismatch: $sha" }

$id = 'c7ff5ea9-1201-4c52-b8e1-de30127ee996'
Write-Output "LIST_BEFORE"
$list = & adclaw-cli report list --keyword c7ff5ea9 --json
if ($list -is [System.Array]) { $listText = ($list -join [Environment]::NewLine) } else { $listText = [string]$list }
Set-Content -Path $listOut -Value $listText -Encoding utf8
Write-Output $listText

Write-Output ("UPDATE_START=" + $meta.title)
# Official list is currently version 2; use numeric form first (v8.2.2 used if_version=1).
$json = & adclaw-cli report update $id --if-version 2 --file $file --title $meta.title --summary $meta.summary --json
$code = $LASTEXITCODE
if ($json -is [System.Array]) { $text = ($json -join [Environment]::NewLine) } else { $text = [string]$json }
Set-Content -Path $out -Value $text -Encoding utf8
Write-Output $text
Write-Output ("UPDATE_EXIT=" + $code)
if ($code -ne 0) { throw "adclaw-cli update failed exit=$code output=$text" }
Write-Output ("UPDATE_OK=" + $out)
