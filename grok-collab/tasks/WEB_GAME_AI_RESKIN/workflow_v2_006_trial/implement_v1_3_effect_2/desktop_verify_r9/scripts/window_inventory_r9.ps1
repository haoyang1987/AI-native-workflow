# Read-only window inventory for r9 stop decision. No keys, no focus steal, no deletes.
$ErrorActionPreference = 'Stop'
$base = 'C:\Users\Administrator\Documents\Codex\2026-11-29\006_v1.3_effect_2_desktop_verify_r9'
$cap = Join-Path $base 'capture_r9'
New-Item -ItemType Directory -Force -Path $cap | Out-Null
$runLog = Join-Path $cap 'window_inventory.log'
function L([string]$msg) {
  $line = '[{0}] {1}' -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss.fff'), $msg
  Add-Content -LiteralPath $runLog -Value $line -Encoding UTF8
  Write-Host $line
}
Add-Type -AssemblyName System.Windows.Forms
Add-Type @"
using System;
using System.Runtime.InteropServices;
using System.Text;
public class NativeInvR9 {
  [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
  [DllImport("user32.dll")] public static extern int GetWindowText(IntPtr hWnd, StringBuilder text, int count);
  [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr hWnd, out uint processId);
  [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr hWnd, out RECT lpRect);
  [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr hWnd);
  [DllImport("user32.dll")] public static extern bool IsIconic(IntPtr hWnd);
  [DllImport("user32.dll")] public static extern bool IsZoomed(IntPtr hWnd);
  [DllImport("user32.dll")] public static extern bool EnumWindows(EnumProc lpEnumFunc, IntPtr lParam);
  [DllImport("user32.dll")] public static extern bool GetLastInputInfo(ref LASTINPUTINFO plii);
  public delegate bool EnumProc(IntPtr hWnd, IntPtr lParam);
  [StructLayout(LayoutKind.Sequential)] public struct RECT { public int Left; public int Top; public int Right; public int Bottom; }
  [StructLayout(LayoutKind.Sequential)] public struct LASTINPUTINFO { public uint cbSize; public uint dwTime; }
  public static uint GetIdleMs() {
    LASTINPUTINFO lii = new LASTINPUTINFO();
    lii.cbSize = (uint)Marshal.SizeOf(lii);
    GetLastInputInfo(ref lii);
    return ((uint)Environment.TickCount) - lii.dwTime;
  }
}
"@
L '==== window inventory r9 (read-only) ===='
L ('time_iso=' + (Get-Date -Format o))
L ('host=' + $env:COMPUTERNAME)
L ('idle_ms=' + [NativeInvR9]::GetIdleMs())
$pb = [System.Windows.Forms.Screen]::PrimaryScreen.Bounds
L ('primary=' + $pb.ToString())
$script:lines = New-Object System.Collections.Generic.List[string]
$handler = [NativeInvR9+EnumProc]{
  param($h, $lp)
  if (-not [NativeInvR9]::IsWindowVisible($h)) { return $true }
  $sb = New-Object System.Text.StringBuilder 512
  [void][NativeInvR9]::GetWindowText($h, $sb, 512)
  $title = $sb.ToString()
  $procId = [uint32]0
  [void][NativeInvR9]::GetWindowThreadProcessId($h, [ref]$procId)
  $proc = Get-Process -Id $procId -ErrorAction SilentlyContinue
  $name = $(if ($proc) { $proc.ProcessName } else { '' })
  if ([string]::IsNullOrWhiteSpace($title) -and $name -eq 'explorer') { return $true }
  $r = New-Object NativeInvR9+RECT
  [void][NativeInvR9]::GetWindowRect($h, [ref]$r)
  $w = $r.Right - $r.Left
  $hgt = $r.Bottom - $r.Top
  if ($w -le 0 -or $hgt -le 0) { return $true }
  $iconic = [NativeInvR9]::IsIconic($h)
  $zoomed = [NativeInvR9]::IsZoomed($h)
  $overlapW = [Math]::Max(0, [Math]::Min($r.Right, $pb.Right) - [Math]::Max($r.Left, $pb.Left))
  $overlapH = [Math]::Max(0, [Math]::Min($r.Bottom, $pb.Bottom) - [Math]::Max($r.Top, $pb.Top))
  $area = $pb.Width * $pb.Height
  $frac = 0
  if ($area -gt 0) { $frac = ($overlapW * $overlapH) / $area }
  $fg = [NativeInvR9]::GetForegroundWindow()
  $isFg = ($h -eq $fg)
  $line = ('win hwnd=' + $h + ' pid=' + $procId + ' name=' + $name + ' title=' + $title + ' rect=' + $r.Left + ',' + $r.Top + ',' + $r.Right + ',' + $r.Bottom + ' iconic=' + $iconic + ' zoomed=' + $zoomed + ' primary_overlap_frac=' + ([math]::Round($frac,4)) + ' is_fg=' + $isFg)
  $script:lines.Add($line)
  L $line
  return $true
}
[void][NativeInvR9]::EnumWindows($handler, [IntPtr]::Zero)
($script:lines -join "`n") | Set-Content -LiteralPath (Join-Path $cap 'window_inventory.txt') -Encoding UTF8
L '==== inventory end ===='
