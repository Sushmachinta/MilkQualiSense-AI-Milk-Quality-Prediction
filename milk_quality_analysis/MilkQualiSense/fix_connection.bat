@echo off
echo Attempting to open Port 5000 for MilkQualiSense...
netsh advfirewall firewall add rule name="Allow MilkQualiSense" dir=in action=allow protocol=TCP localport=5000
if %errorlevel% equ 0 (
    echo.
    echo SUCCESS: Port 5000 is now open!
    echo You should be able to connect from your mobile now.
) else (
    echo.
    echo FAILURE: You must run this script as Administrator.
    echo Right-click on this file and select 'Run as administrator'.
)
pause
