<#
.SYNOPSIS
  安装或更新 ue-material skill。
.DESCRIPTION
  只认团队包的版本。默认使用本地包，或用 -Ref 指定对应的仓库发布引用，
  复制到本机 Codex skills 目录（默认 %USERPROFILE%\.agents\skills\ue-material）。
  同时安装知识包和 UE 说明。首次安装优先使用随包配置，更新保留本机配置。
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
        git -C $tmp sparse-checkout set ".agents/skills/$SkillName" knowledge workflow/lines topics/ue-asset-library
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
    # 从解压包、仓库或已安装的独立副本定位同版资料。写入前先检查完整性。
    $src = (Get-Item -LiteralPath $src).FullName
    $docs = $src
    if (-not (Test-Path -LiteralPath (Join-Path $src "knowledge"))) {
        $docs = Split-Path -Parent $src
        if ((Split-Path -Leaf $docs) -eq "skills" -and (Split-Path -Leaf (Split-Path -Parent $docs)) -eq ".agents") {
            $docs = Split-Path -Parent (Split-Path -Parent $docs)
        }
    }
    $files = @(
        "knowledge/README.md", "knowledge/creative-playbook.md", "knowledge/ue-production-lessons.md",
        "knowledge/project-snapshots/K1.md", "knowledge/project-snapshots/K2.md", "knowledge/project-snapshots/K3.md",
        "workflow/lines/ue.md", "workflow/lines/ue-spec-card.md", "workflow/lines/ue-ai-review.md",
        "topics/ue-asset-library/README.md"
    )
    foreach ($file in $files) {
        if (-not (Test-Path -LiteralPath (Join-Path $docs $file) -PathType Leaf)) {
            throw "缺少 $file，请从完整团队包安装。"
        }
    }
    $before = Get-SkillVersion $Dest

    New-Item -ItemType Directory -Force -Path $Dest | Out-Null
    Get-ChildItem -LiteralPath $src -Force | Where-Object { $_.Name -notin @("local.config.json", "__pycache__", "knowledge", "workflow", "topics") } | ForEach-Object {
        Copy-Item -LiteralPath $_.FullName -Destination $Dest -Recurse -Force
    }
    # 所有资料留在本 skill 内，不在用户主目录建仓库目录或影响其他 skill。
    foreach ($file in $files) {
        $target = Join-Path $Dest $file
        New-Item -ItemType Directory -Force -Path (Split-Path -Parent $target) | Out-Null
        Copy-Item -LiteralPath (Join-Path $docs $file) -Destination $target -Force
    }
    foreach ($file in @("SKILL.md", "workflow/lines/ue.md")) {
        $target = (Get-Item -LiteralPath (Join-Path $Dest $file)).FullName
        $text = [IO.File]::ReadAllText($target)
        $text = $text.Replace("](../../../", "](").Replace("](../../.agents/skills/$SkillName/", "](../../")
        [IO.File]::WriteAllText($target, $text, [Text.UTF8Encoding]::new($false))
    }

    if (Test-Path -LiteralPath $LocalConfig) {
        Write-Host "已保留原有 local.config.json。"
    } elseif (Test-Path -LiteralPath (Join-Path $src "local.config.json") -PathType Leaf) {
        Copy-Item -LiteralPath (Join-Path $src "local.config.json") -Destination $LocalConfig
        Write-Host "首次安装：已复制团队包 local.config.json，请核对本机设置。"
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
