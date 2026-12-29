<#
.SYNOPSIS
  安装或更新 ue-material skill。
.DESCRIPTION
  只认团队包的版本。默认使用本地包，或用 -Ref 指定对应的仓库发布引用，
  复制到本机 Codex skills 目录（默认 %USERPROFILE%\.agents\skills\ue-material）。
  已有的 local.config.json 会保留，不会被覆盖。
  也可以用 -SourceDir 指定已经拿到的团队包目录，从本地安装。
.EXAMPLE
  powershell -ExecutionPolicy Bypass -File .\install_or_update.ps1
#>
param(
    [string]$RepoUrl = "https://github.com/haoyang1987/AI-native-workflow.git",
    [string]$Ref = "",
    [string]$DestRoot = (Join-Path $HOME ".agents\skills"),
    [string]$SourceDir = ""
)

$ErrorActionPreference = "Stop"
$SkillName = "ue-material"
$Dest = Join-Path $DestRoot $SkillName
$LocalConfig = Join-Path $Dest "local.config.json"

function Get-SkillVersion([string]$dir) {
    $f = Join-Path $dir "SKILL.md"
    if (-not (Test-Path $f)) { return "未知" }
    $line = Select-String -Path $f -Pattern 'skill 版本' -Encoding UTF8 | Select-Object -First 1
    if ($line -and $line.Line -match '(\d+\.\d+\.\d+)') { return $Matches[1] }
    return "未知"
}

$tmp = $null
try {
    if (-not $SourceDir -and -not $Ref) { $SourceDir = $PSScriptRoot }
    if ($SourceDir) {
        $src = $SourceDir
        if (Test-Path (Join-Path $src ".agents\skills\$SkillName")) {
            $src = Join-Path $src ".agents\skills\$SkillName"
        } elseif (Test-Path (Join-Path $src $SkillName)) {
            $src = Join-Path $src $SkillName
        }
    } else {
        if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
            throw "没有找到 git，请先安装 git，或用 -SourceDir 指定本地团队包。"
        }
        $tmp = Join-Path ([IO.Path]::GetTempPath()) ("ue-material-" + [guid]::NewGuid().ToString("N"))
        git clone --quiet --depth 1 --branch $Ref --filter=blob:none --sparse $RepoUrl $tmp
        if ($LASTEXITCODE -ne 0) { throw "下载仓库失败。" }
        git -C $tmp sparse-checkout set ".agents/skills/$SkillName"
        if ($LASTEXITCODE -ne 0) { throw "读取 skill 目录失败。" }
        $src = Join-Path $tmp ".agents\skills\$SkillName"
    }

    if (-not (Test-Path (Join-Path $src "SKILL.md"))) {
        throw "来源目录里没有 SKILL.md：$src"
    }

    if ([IO.Path]::GetFullPath($src) -eq [IO.Path]::GetFullPath($Dest)) {
        throw "请从解压后的团队包执行，或用 -SourceDir 指定团队包目录。"
    }
    $cli = Join-Path $src "ue_mat_lib\__init__.py"
    $version = Get-SkillVersion $src
    if ($version -eq "未知" -or -not (Test-Path $cli) -or
        -not (Select-String -LiteralPath $cli -Pattern ('^VERSION = "' + [regex]::Escape($version) + '"$') -Encoding UTF8)) {
        throw "skill 与 CLI 版本缺失或不一致，请按团队包重新更新。"
    }
    $before = Get-SkillVersion $Dest
    $saved = $null
    if (Test-Path $LocalConfig) {
        $saved = Join-Path ([IO.Path]::GetTempPath()) ("local.config." + [guid]::NewGuid().ToString("N") + ".json")
        Copy-Item -LiteralPath $LocalConfig -Destination $saved -Force
    }

    New-Item -ItemType Directory -Force -Path $Dest | Out-Null
    Get-ChildItem -LiteralPath $src -Force | Where-Object { $_.Name -ne "local.config.json" -and $_.Name -ne "__pycache__" } | ForEach-Object {
        Copy-Item -LiteralPath $_.FullName -Destination $Dest -Recurse -Force
    }

    if ($saved) {
        Copy-Item -LiteralPath $saved -Destination $LocalConfig -Force
        Remove-Item -LiteralPath $saved -Force
        Write-Host "已保留原有 local.config.json。"
    } elseif (Test-Path (Join-Path $Dest "config.example.json")) {
        Copy-Item -LiteralPath (Join-Path $Dest "config.example.json") -Destination $LocalConfig
        Write-Host "首次安装：已用 config.example.json 生成 local.config.json，请按本机情况填写。"
    }

    $after = Get-SkillVersion $Dest
    Write-Host ("ue-material 安装完成：{0} -> {1}" -f $before, $after)
    Write-Host ("位置：{0}" -f $Dest)
} finally {
    if ($tmp -and (Test-Path $tmp)) { Remove-Item -LiteralPath $tmp -Recurse -Force }
}
