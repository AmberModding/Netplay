@echo off
chcp 65001 >nul
rem Netplay: writes the host's IP into the Netplay mod of the game in MuMu. Then in the game: MODS - Netplay - JOIN.
rem Options: netplay_join.bat 26.12.34.56 --serial 127.0.0.1:16416
python "%~dp0netplay_join.py" %*
pause
