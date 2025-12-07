@echo off
chcp 65001 >nul
echo ==========================================
echo 🚀 开始安装 n8n LangChain 社区节点
echo ==========================================

set CONTAINER_NAME=n8n-setup-n8n-1

REM 检查容器是否运行
docker ps | findstr %CONTAINER_NAME% >nul
if errorlevel 1 (
    echo ❌ 容器 %CONTAINER_NAME% 未运行
    echo 请先启动容器: docker-compose -f docker-compose-n8n-ai.yml up -d
    pause
    exit /b 1
)

echo ✅ 容器 %CONTAINER_NAME% 正在运行
echo.

echo 📦 安装 @n8n/n8n-nodes-langchain 节点包...
docker exec -u root -it %CONTAINER_NAME% npm install -g @n8n/n8n-nodes-langchain

echo.
echo 📦 安装 @langchain/community 节点包...
docker exec -u root -it %CONTAINER_NAME% npm install -g @langchain/community

echo.
echo 📦 安装 langchain 核心依赖...
docker exec -u root -it %CONTAINER_NAME% npm install -g langchain

echo.
echo 📦 安装 @langchain/core...
docker exec -u root -it %CONTAINER_NAME% npm install -g @langchain/core

echo.
echo 📦 安装 @langchain/openai...
docker exec -u root -it %CONTAINER_NAME% npm install -g @langchain/openai

echo.
echo 📦 安装 @langchain/anthropic...
docker exec -u root -it %CONTAINER_NAME% npm install -g @langchain/anthropic

echo.
echo 🔄 重启 n8n 容器以应用更改...
docker restart %CONTAINER_NAME%

echo.
echo ⏳ 等待容器重启 (15秒)...
timeout /t 15 /nobreak >nul

echo.
echo ==========================================
echo ✅ LangChain 节点安装完成！
echo ==========================================
echo.
echo 📋 验证步骤：
echo 1. 访问 http://localhost:5679
echo 2. 登录 (admin/admin123)
echo 3. 创建新工作流
echo 4. 搜索 'langchain' 或 'AI' 查看可用节点
echo.
echo 🔍 查看容器日志：
echo    docker logs -f %CONTAINER_NAME%
echo.
pause
