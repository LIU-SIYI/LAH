
@echo off
cd /d "%~dp0"
set FLASK_APP=run.py
set FLASK_ENV=development
echo 正在启动 LAH 搜索引擎...
echo 服务器地址: http://localhost:5000
echo.
start http://localhost:5000
.venv\Scripts\python.exe run.py
pause
