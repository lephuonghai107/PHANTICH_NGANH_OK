@echo off
rem Intake phan tich nganh tu vn-equity-report-intelligence (Windows).
rem Vi du: scripts\nganh_intake.bat --sector ngan-hang
setlocal
cd /d "%~dp0.."
py -3 scripts\nganh_intake.py %*
exit /b %ERRORLEVEL%
