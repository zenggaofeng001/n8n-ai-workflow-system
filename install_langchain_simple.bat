@echo off
chcp 65001 >nul
echo ==========================================
echo 🚀 n8n LangChain 节点简化安装
echo ==========================================

set CONTAINER_NAME=n8n-setup-n8n-1

REM 检查容器是否运行
docker ps | findstr %CONTAINER_NAME% >nul
if errorlevel 1 (
    echo ❌ 容器 %CONTAINER_NAME% 未运行
    pause
    exit /b 1
)

echo ✅ 容器 %CONTAINER_NAME% 正在运行
echo.

echo 📋 方法说明：
echo n8n 的 LangChain 节点从 v1.0+ 开始已经内置
echo 不需要手动安装 npm 包
echo.

echo 🔍 检查 n8n 版本...
docker exec %CONTAINER_NAME% n8n --version
echo.

echo 📦 检查已安装的社区节点...
docker exec %CONTAINER_NAME% n8n list:workflow 2>nul
echo.

echo ==========================================
echo ✅ 检查完成
echo ==========================================
echo.
echo 📋 如果看不到 LangChain 节点，请尝试：
echo.
echo 方法 1: 在 n8n 界面中安装
echo   1. 访问 http://localhost:5679
echo   2. 进入 Settings ^> Community Nodes
echo   3. 点击 "Install a community node"
echo   4. 输入: @n8n/n8n-nodes-langchain
echo   5. 点击 Install
echo.
echo 方法 2: 使用 n8n CLI 安装
echo   运行: install_via_n8n_cli.bat
echo.
pause
