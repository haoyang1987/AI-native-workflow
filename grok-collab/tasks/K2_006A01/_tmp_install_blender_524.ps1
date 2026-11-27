$ErrorActionPreference='Stop'
$out = 'C:\Users\Administrator\blender\install_5.2.4.log'
New-Item -ItemType Directory -Force 'C:\Users\Administrator\blender' | Out-Null
function W([string]$m){
  $line = ('[{0}] {1}' -f (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'), $m)
  Add-Content -LiteralPath $out -Value $line -Encoding UTF8
  Write-Output $line
}
function Get-Sha256($f){ (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLower() }

$expZip = 'bbd78f8931dc940444da4ff2983374930f9f5c092ae0e330588e9760bb9d967c'
$url = 'https://download.blender.org/release/Blender5.2/blender-5.2.4-windows-x64.zip'
$destDir = 'C:\Users\Administrator\blender'
$zip = Join-Path $destDir 'blender-5.2.4-windows-x64.zip'
$extractRoot = $destDir
$expectExe = 'C:\Users\Administrator\blender\blender-5.2.4-windows-x64\blender.exe'
$oldExe = 'C:\Program Files\Blender Foundation\Blender 5.2\blender.exe'
$oldShaBefore = $null
if (Test-Path $oldExe) { $oldShaBefore = Get-Sha256 $oldExe }
W ('OLD_521_SHA_BEFORE=' + $oldShaBefore)

# If already installed correctly, skip download
if ((Test-Path $expectExe) -and (Test-Path $zip)) {
  $got = Get-Sha256 $zip
  if ($got -eq $expZip) {
    $ver = & $expectExe --version 2>&1 | Out-String
    W ('EXISTING_ZIP_SHA_OK ' + $got)
    W $ver.TrimEnd()
    if ($ver -match 'Blender 5\.2\.4') {
      if ($oldShaBefore -and ((Get-Sha256 $oldExe) -ne $oldShaBefore)) { W 'FAIL_521_MUTATED'; exit 2 }
      W 'ALREADY_INSTALLED_OK'
      exit 0
    }
  }
}

if (Test-Path $zip) {
  $got = Get-Sha256 $zip
  W ('EXISTING_ZIP_SHA=' + $got + ' bytes=' + (Get-Item $zip).Length)
  if ($got -ne $expZip) {
    W 'EXISTING_ZIP_SHA_MISMATCH removing'
    Remove-Item -LiteralPath $zip -Force
  }
}

if (-not (Test-Path $zip)) {
  W ('DOWNLOAD_START ' + $url)
  $curl = 'C:\Windows\System32\curl.exe'
  if (-not (Test-Path $curl)) { $curl = 'curl.exe' }
  $tmp = $zip + '.partial'
  if (Test-Path $tmp) { Remove-Item -LiteralPath $tmp -Force }
  $p = Start-Process -FilePath $curl -ArgumentList @('-L','--fail','--retry','5','--retry-delay','5','-o',$tmp,$url) -Wait -PassThru -NoNewWindow
  if ($p.ExitCode -ne 0) { W ('DOWNLOAD_FAIL rc=' + $p.ExitCode); exit 2 }
  Move-Item -LiteralPath $tmp -Destination $zip -Force
  W ('DOWNLOAD_DONE bytes=' + (Get-Item $zip).Length)
}

$got = Get-Sha256 $zip
W ('ZIP_SHA=' + $got)
if ($got -ne $expZip) {
  W 'ZIP_SHA_MISMATCH stop, will not extract'
  exit 2
}
W 'ZIP_SHA_OK'

# Extract without extra nesting
$target = 'C:\Users\Administrator\blender\blender-5.2.4-windows-x64'
if (Test-Path $target) {
  W 'TARGET_EXISTS removing incomplete tree before extract'
  Remove-Item -LiteralPath $target -Recurse -Force
}

W 'EXTRACT_START'
Add-Type -AssemblyName System.IO.Compression.FileSystem
$zipFile = [System.IO.Compression.ZipFile]::OpenRead($zip)
try {
  $names = @($zipFile.Entries | ForEach-Object { $_.FullName })
  $top = $names | ForEach-Object { ($_ -split '/')[0] } | Select-Object -First 20
  W ('ZIP_SAMPLE_TOP=' + (($names | Select-Object -First 5) -join ' | '))
  $hasTop = $true
  foreach ($n in $names) {
    if ($n -and -not ($n.StartsWith('blender-5.2.4-windows-x64/') -or $n.StartsWith('blender-5.2.4-windows-x64\'))) { $hasTop = $false; break }
  }
  W ('ZIP_HAS_TOPDIR=' + $hasTop)
} finally { $zipFile.Dispose() }

if ($hasTop) {
  [System.IO.Compression.ZipFile]::ExtractToDirectory($zip, $extractRoot)
} else {
  New-Item -ItemType Directory -Force $target | Out-Null
  [System.IO.Compression.ZipFile]::ExtractToDirectory($zip, $target)
}
W 'EXTRACT_DONE'

if (-not (Test-Path $expectExe)) {
  W ('MISSING_EXE after extract, listing')
  if (Test-Path $destDir) {
    Get-ChildItem $destDir -Recurse -Filter blender.exe | ForEach-Object { W ('FOUND_EXE ' + $_.FullName) }
  }
  exit 2
}

$ver = & $expectExe --version 2>&1 | Out-String
W '--- --version ---'
W $ver.TrimEnd()
if ($ver -notmatch 'Blender 5\.2\.4') {
  W 'VERSION_FAIL not 5.2.4'
  exit 2
}

$oldShaAfter = $null
if (Test-Path $oldExe) { $oldShaAfter = Get-Sha256 $oldExe }
W ('OLD_521_SHA_AFTER=' + $oldShaAfter)
if ($oldShaBefore -and ($oldShaAfter -ne $oldShaBefore)) {
  W 'FAIL_521_MUTATED_AFTER_INSTALL'
  exit 2
}
W ('EXE_PATH=' + $expectExe)
W 'INSTALL_OK'
exit 0
