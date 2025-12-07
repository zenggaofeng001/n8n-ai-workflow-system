@echo off
chcp 65001 >nul
echo ==========================================
echo 🚀 启用 n8n LangChain 节点
echo ==========================================
echo.
echo 📋 n8n 版本 1.122.4 已内置 LangChain 节点
echo 无需额外安装，只需确保环境变量正确配置
echo.

set CONTAINER_NAME=n8n-setup-n8n-1

echo 1️⃣ 检查当前环境变量...
docker exec %CONTAINER_NAME% printenv | findstr "N8N"
echo.

echo 2️⃣ 设置必要的环境变量...
echo.

REM 创建临时脚本来设置环境变量
echo export N8N_COMMUNITY_PACKAGES_ENABLED=true > temp_env.sh
echo export N8N_AI_ENABLED=true >> temp_env.sh
echo printenv ^| grep N8N >> temp_env.sh

docker cp temp_env.sh %CONTAINER_NAME%:/tmp/temp_env.sh
docker exec %CONTAINER_NAME% sh /tmp/temp_env.sh
del temp_env.sh

echo.
echo ==========================================
echo ✅ 配置完成
echo ==========================================
echo.
echo 📋 验证 LangChain 节点：
echo.
echo 1. 访问 http://localhost:5679
echo 2. 创建新工作流 (New Workflow)
echo 3. 点击 + 添加节点
echo 4. 搜索以下关键词查看可用节点：
echo    - "AI"
echo    - "Chat"
echo    - "OpenAI"
echo    - "Agent"
echo    - "Vector"
echo.
echo 💡 可用的 AI 节点包括：
echo    - OpenAI Chat Model
echo    - Agent
echo    - Basic LLM Chain
echo    - Vector Store
echo    - Document Loader
echo    - Text Splitter
echo    等等...
echo.
echo 🔧 如果仍然看不到节点，请重启容器：
echo    docker restart %CONTAINER_NAME%
echo.
pause
