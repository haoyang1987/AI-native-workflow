$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new()
$OutputEncoding = [Console]::OutputEncoding
chcp 65001 | Out-Null

$dir = 'C:\Users\Administrator\k2_ref_library\workbench_aihot_20261210'
$file = Join-Path $dir 'slg_creative_workbench.html'
$out = Join-Path $dir 'report_upload.json'
$expect = '0dd4679df5a528169300c691de16c4e19cb4295bb67ee978cbfd6a0b35b24426'

if (Test-Path $out) {
  Write-Output 'REFUSE: upload receipt already exists; will not upload again'
  Get-Content -Raw -Encoding UTF8 $out | Write-Output
  exit 2
}

$sha = (Get-FileHash -Algorithm SHA256 -Path $file).Hash.ToLower()
$bytes = (Get-Item $file).Length
Write-Output ("WHEN=" + (Get-Date -Format 'yyyy-MM-dd HH:mm:ss zzz'))
Write-Output ("HOST=" + $env:COMPUTERNAME)
Write-Output ("SHA=" + $sha)
Write-Output ("BYTES=" + $bytes)
if ($sha -ne $expect) { throw "sha mismatch $sha" }

Write-Output "LIST_BEFORE"
$list = & adclaw-cli report list --keyword "创意库工作台" --json
if ($list -is [System.Array]) { $listText = ($list -join [Environment]::NewLine) } else { $listText = [string]$list }
Write-Output $listText

$title = 'SLG 创意库工作台（AIHOT 阅读逻辑）'
$summary = '本地 v2：前端按事件看今日值得跟、热点和日报，方向卡与新孵化嵌在页内；后台含信源、内容与人工改分、SelectBench、运行记录、模型与预算。未替换创意库当前入口。'
Write-Output "UPLOAD_START"
$json = & adclaw-cli report upload --file $file --title $title --summary $summary --json
$code = $LASTEXITCODE
if ($json -is [System.Array]) { $text = ($json -join [Environment]::NewLine) } else { $text = [string]$json }
Set-Content -Path $out -Value $text -Encoding utf8
Write-Output $text
Write-Output ("UPLOAD_EXIT=" + $code)
