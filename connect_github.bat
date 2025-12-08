@echo off
echo ========================================
echo  连接 GitHub 远程仓库
echo ========================================
echo.

REM 请将下面的 URL 替换为您在 GitHub 上创建的仓库 URL
set REPO_URL=https://github.com/zenggaofeng001/n8n-ai-workflow-system.git

echo 当前操作:
echo 1. 添加远程仓库地址
echo 2. 推送代码到 GitHub
echo.

cd /d h:\n8ngongzuoliu

echo 添加远程仓库...
git remote add origin %REPO_URL%

echo.
echo 推送到 GitHub...
git push -u origin main

echo.
echo ========================================
echo  完成! 代码已推送到 GitHub
echo ========================================
pause
