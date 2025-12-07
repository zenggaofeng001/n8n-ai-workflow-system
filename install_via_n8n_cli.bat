@echo off
chcp 65001 >nul
echo ==========================================
echo 🚀 通过 n8n CLI 安装社区节点
echo ==========================================

set CONTAINER_NAME=n8n-setup-n8n-1

echo 📦 使用 n8n 命令安装社区节点...
echo.

REM 方法1: 使用 n8n 的社区节点安装命令
echo 尝试方法 1: n8n community install...
docker exec -u root %CONTAINER_NAME% sh -c "cd /home/node/.n8n && npm install @n8n/n8n-nodes-langchain"

echo.
echo 🔄 重启容器...
docker restart %CONTAINER_NAME%

echo.
echo ⏳ 等待容器重启 (10秒)...
timeout /t 10 /nobreak >nul

echo.
echo ==========================================
echo ✅ 安装完成
echo ==========================================
echo.
echo 📋 验证步骤：
echo 1. 访问 http://localhost:5679
echo 2. 创建新工作流
echo 3. 搜索 "AI" 或 "Chat" 查看节点
echo.
pause
