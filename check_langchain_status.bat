@echo off
chcp 65001 >nul
echo ==========================================
echo 🔍 检查 LangChain 节点状态
echo ==========================================

set CONTAINER_NAME=n8n-setup-n8n-1

echo 1️⃣ 检查 n8n 版本...
docker exec %CONTAINER_NAME% n8n --version
echo.

echo 2️⃣ 检查环境变量...
docker exec %CONTAINER_NAME% printenv | findstr "N8N"
echo.

echo 3️⃣ 检查 .n8n 目录结构...
docker exec %CONTAINER_NAME% ls -la /home/node/.n8n/
echo.

echo 4️⃣ 检查已安装的 npm 包...
docker exec %CONTAINER_NAME% sh -c "cd /home/node/.n8n && npm list --depth=0" 2>nul
echo.

echo 5️⃣ 检查 node_modules...
docker exec %CONTAINER_NAME% ls -la /home/node/.n8n/node_modules/ 2>nul | findstr "langchain"
echo.

echo ==========================================
echo ✅ 检查完成
echo ==========================================
pause
