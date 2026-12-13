@echo off
rem Launched by launchpin (apps\vpx109\app.json). Starts VPX 10.9 and a helper that pulls its window to the
rem foreground: a process started from launchpin's background launcher doesn't get keyboard focus by itself.
cd /d C:\vPinball\VisualPinball-10.9
start "" /min powershell -NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File "%~dp0focus.ps1"
VPinballX_BGFX64.exe
