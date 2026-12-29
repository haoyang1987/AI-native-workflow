@echo off
rem ue-mat Windows wrapper. Requires Python 3 on PATH.
setlocal
where py >nul 2>nul
if %ERRORLEVEL%==0 (
  py -3 "%~dp0ue_mat.py" %*
) else (
  python "%~dp0ue_mat.py" %*
)
exit /b %ERRORLEVEL%
