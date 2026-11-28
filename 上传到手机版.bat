@echo off
chcp 65001 >nul
cd /d "D:\学习总站"
echo [1/2] 提交改动...
git add -A
git -c user.name="启明" -c user.email="qicongwu888@users.noreply.github.com" commit -m "update: %date% %time%" >nul 2>&1
echo [2/2] 推到 GitHub...
git push origin main
if errorlevel 1 goto fail
echo.
echo DONE. 手机刷新 https://qicongwu888.github.io/study-hub/ 就能看到（约 1 分钟）。
pause
exit /b 0
:fail
echo.
echo FAILED. 把上面的报错发给助手。
pause
exit /b 1