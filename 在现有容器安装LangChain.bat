@echo off
chcp 65001 >nul
echo ==========================================
echo 🚀 在现有 n8n 容器中安装 LangChain 社区节点
echo ==========================================
echo.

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

echo 📋 安装方法说明：
echo n8n 社区节点应该通过 n8n 界面安装，而不是 npm
echo.

echo 🔍 检查当前 n8n 版本...
docker exec %CONTAINER_NAME% n8n --version
echo.

echo 📦 方法 1: 通过 n8n 界面安装（推荐）
echo ==========================================
echo.
echo 1. 访问 http://localhost:5679
echo 2. 点击右上角的 Settings (设置)
echo 3. 选择 "Community Nodes"
echo 4. 点击 "Install a community node"
echo 5. 输入包名: @n8n/n8n-nodes-langchain
echo 6. 点击 Install
echo.
echo 按任意键继续尝试命令行安装...
pause >nul
echo.

echo 📦 方法 2: 使用 n8n CLI 命令安装
echo ==========================================
echo.

echo 尝试在容器的 .n8n 目录中安装...
docker exec -u root %CONTAINER_NAME% sh -c "cd /home/node/.n8n && npm install @n8n/n8n-nodes-langchain"

if errorlevel 1 (
    echo.
    echo ⚠️  CLI 安装失败，这是正常的
    echo.
    echo 📋 请使用界面安装方法：
    echo 1. 访问 http://localhost:5679
    echo 2. Settings ^> Community Nodes ^> Install
    echo 3. 输入: @n8n/n8n-nodes-langchain
    echo.
) else (
    echo.
    echo ✅ 安装命令执行完成
    echo.
    echo 🔄 重启容器以应用更改...
    docker restart %CONTAINER_NAME%
    echo.
    echo ⏳ 等待容器重启 (15秒)...
    timeout /t 15 /nobreak >nul
    echo.
    echo ✅ 容器已重启
)

echo.
echo ==========================================
echo 📋 验证安装
echo ==========================================
echo.
echo 1. 访问 http://localhost:5679
echo 2. 创建新工作流
echo 3. 搜索 "AI" 或 "LangChain"
echo 4. 查看是否有以下节点：
echo    • AI Agent
echo    • OpenAI Chat Model
echo    • Basic LLM Chain
echo    • Vector Store
echo.
echo 💡 提示：
echo 如果看不到节点，说明 LangChain 已经内置在 n8n 1.122.4 中
echo 不需要额外安装社区节点包
echo.
pause
