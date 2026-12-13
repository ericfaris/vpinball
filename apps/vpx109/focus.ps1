# Bring VPX 10.9's playfield window to the foreground so it gets the cab's buttons, then exit.
Add-Type @"
using System;
using System.Runtime.InteropServices;
public static class Fg {
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
  [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
  [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h, int cmd);
  [DllImport("user32.dll")] public static extern void keybd_event(byte vk, byte scan, uint flags, UIntPtr extra);
  [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h, out uint pid);
  [DllImport("user32.dll")] public static extern bool AttachThreadInput(uint a, uint b, bool attach);
  [DllImport("kernel32.dll")] public static extern uint GetCurrentThreadId();
}
"@
$deadline = (Get-Date).AddSeconds(45)
$wins = 0
while ((Get-Date) -lt $deadline -and $wins -lt 4) {
  $p = Get-Process VPinballX_BGFX64 -ErrorAction SilentlyContinue | Where-Object { $_.MainWindowHandle -ne 0 } | Select-Object -First 1
  if ($p) {
    $h = $p.MainWindowHandle
    if ([Fg]::GetForegroundWindow() -ne $h) {
      [Fg]::keybd_event(0x12, 0, 0, [UIntPtr]::Zero)        # Alt down/up unlocks SetForegroundWindow
      [Fg]::keybd_event(0x12, 0, 2, [UIntPtr]::Zero)
      $fg = [Fg]::GetForegroundWindow(); $pid2 = 0
      $t = [Fg]::GetWindowThreadProcessId($fg, [ref]$pid2); $me = [Fg]::GetCurrentThreadId()
      [void][Fg]::AttachThreadInput($me, $t, $true)
      [void][Fg]::SetForegroundWindow($h)
      [void][Fg]::AttachThreadInput($me, $t, $false)
    } else { $wins++ }
  }
  Start-Sleep -Milliseconds 700
}
