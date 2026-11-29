@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo 打开后浏览器会自动跳到 http://127.0.0.1:8766/
echo 用完关掉这个窗口就停止。
python 笔记服务.py
pause