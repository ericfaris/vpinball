@echo off
rem Launched by launchpin (apps\vpx109\app.json). Starts VPX 10.9 and a helper that pulls its window to the
rem foreground: a process started from launchpin's background launcher doesn't get keyboard focus by itself.
cd /d C:\vPinball\VisualPinball-10.9
start "" /min powershell -NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File "%~dp0focus.ps1"
rem One-shot: a table path in C:\temp\vpx109-play.txt is played instead of opening the wheel (used to test tables remotely).
set "PLAY="
if exist C:\temp\vpx109-play.txt set /p PLAY=<C:\temp\vpx109-play.txt
if exist C:\temp\vpx109-play.txt del C:\temp\vpx109-play.txt
if defined PLAY goto play
VPinballX_BGFX64.exe
exit /b
:play
VPinballX_BGFX64.exe -play "%PLAY%"
