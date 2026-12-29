$ErrorActionPreference = 'Stop'
function Get-Sha256Lower([string]$Path) {
  return (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLower()
}
$Preferred = 'C:\Program Files\WindowsApps\OpenAI.Codex_26.1120.6357.0_x64__2p2nqsd0c76g0\app\resources\codex.exe'
$ForbiddenExe = 'C:\Users\Administrator\AppData\Local\OpenAI\Codex\bin'
$Py = 'C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe'
$Work = 'C:\Users\Administrator\Documents\Codex\2026-12-01\007_impl_codex_007p01'
$ImplLockName = 'RUNNING_IMPL_CODEX_007P01.lock'
$ForbiddenWork = @(
  'C:\Users\Administrator\Documents\Codex\2026-12-01\007_tech_plan_007p01',
  'C:\Users\Administrator\Documents\Codex\2026-12-01\006_layout_inertia_v1_5_astra_ultra',
  'C:\Users\Administrator\Documents\Codex\2026-11-30\006_layout_inertia_v1_5',
  'C:\Users\Administrator\Documents\Codex\2026-11-30\006_expand_combat_v1_4',
  'C:\Users\Administrator\Documents\Codex\2026-11-30\006_editor_compare'
)
$info = [ordered]@{
  time = (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz')
  hostname = $env:COMPUTERNAME
  whoami = ([System.Security.Principal.WindowsIdentity]::GetCurrent().Name)
  whoami_output = (whoami)
  official_exe_exists = (Test-Path -LiteralPath $Preferred)
  official_exe = $Preferred
  official_version = $null
  python_exists = (Test-Path -LiteralPath $Py)
  python = $Py
  workdir_exists = (Test-Path -LiteralPath $Work)
  workdir = $Work
  workdir_lock_alive = $false
  workdir_lock_pid = $null
  workdir_lock_state = $null
  discovered_windowsapps = @()
  forbidden_bin_not_used = $true
}
if (Test-Path -LiteralPath $Preferred) {
  $info.official_version = (& $Preferred --version | Out-String).Trim()
}
$root = 'C:\Program Files\WindowsApps'
if (Test-Path -LiteralPath $root) {
  Get-ChildItem -LiteralPath $root -Directory -ErrorAction SilentlyContinue | Where-Object { $_.Name -like 'OpenAI.Codex_*' } | ForEach-Object {
    $exe = Join-Path $_.FullName 'app\resources\codex.exe'
    if (Test-Path -LiteralPath $exe) { $info.discovered_windowsapps += $exe }
  }
}
if (Test-Path -LiteralPath $Work) {
  $lock = Join-Path $Work $ImplLockName
  if (Test-Path -LiteralPath $lock) {
    try {
      $lk = Get-Content -LiteralPath $lock -Raw | ConvertFrom-Json
      $info.workdir_lock_pid = $lk.pid
      $info.workdir_lock_state = $lk.state
      if ($lk.pid) {
        $proc = Get-Process -Id $lk.pid -ErrorAction SilentlyContinue
        if ($proc) { $info.workdir_lock_alive = $true }
      }
    } catch {
      $info.workdir_lock_parse_error = $_.Exception.Message
    }
  }
}
$info.forbidden_workdirs_exist = @()
foreach ($d in $ForbiddenWork) {
  $info.forbidden_workdirs_exist += @{ path = $d; exists = (Test-Path -LiteralPath $d) }
}
$codexRoot = 'C:\Users\Administrator\Documents\Codex\2026-12-01'
$info.codex_2026_12_01_dirs = @()
if (Test-Path -LiteralPath $codexRoot) {
  Get-ChildItem -LiteralPath $codexRoot -Directory -ErrorAction SilentlyContinue | ForEach-Object {
    $info.codex_2026_12_01_dirs += $_.Name
  }
}
$info | ConvertTo-Json -Depth 6
