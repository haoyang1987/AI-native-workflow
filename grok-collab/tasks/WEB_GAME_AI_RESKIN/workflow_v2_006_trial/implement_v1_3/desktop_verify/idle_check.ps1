$logon = @(Get-Process LogonUI -ErrorAction SilentlyContinue).Count
Add-Type @"
using System;
using System.Runtime.InteropServices;
using System.Text;
public class IdleChk2 {
  [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
  [DllImport("user32.dll")] public static extern int GetWindowText(IntPtr hWnd, StringBuilder text, int count);
  [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr hWnd, out uint processId);
  [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr hWnd, out RECT r);
  [DllImport("user32.dll")] public static extern int GetSystemMetrics(int n);
  public struct RECT { public int L; public int T; public int R; public int B; }
}
"@
$h = [IdleChk2]::GetForegroundWindow()
$sb = New-Object System.Text.StringBuilder 512
[void][IdleChk2]::GetWindowText($h, $sb, 512)
$procId = [uint32]0
[void][IdleChk2]::GetWindowThreadProcessId($h, [ref]$procId)
$proc = Get-Process -Id $procId -ErrorAction SilentlyContinue
$r = New-Object IdleChk2+RECT
[void][IdleChk2]::GetWindowRect($h, [ref]$r)
$sw = [IdleChk2]::GetSystemMetrics(0)
$sh = [IdleChk2]::GetSystemMetrics(1)
$wow = @(Get-Process -ErrorAction SilentlyContinue | Where-Object { $_.ProcessName -match 'Wow|Warcraft' }).Count
Write-Output ("logonui=" + $logon)
Write-Output ("fg_pid=" + $procId)
Write-Output ("fg_name=" + $proc.ProcessName)
Write-Output ("fg_title=" + $sb.ToString())
Write-Output ("fg_rect=" + $r.L.ToString() + "," + $r.T.ToString() + "," + $r.R.ToString() + "," + $r.B.ToString())
Write-Output ("primary=" + $sw.ToString() + "x" + $sh.ToString())
Write-Output ("wow_procs=" + $wow)
Get-Process -ErrorAction SilentlyContinue | Where-Object { $_.ProcessName -match 'Wow|Warcraft|chrome|msedge' } | ForEach-Object { Write-Output ("proc=" + $_.ProcessName + ":" + $_.Id + ":" + $_.MainWindowTitle) }
