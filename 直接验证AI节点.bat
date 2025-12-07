@echo off
chcp 65001 >nul
echo ==========================================
echo 🔍 直接验证 n8n AI 节点是否可用
echo ==========================================
echo.

set CONTAINER_NAME=n8n-setup-n8n-1

echo 1️⃣ n8n 版本
echo ------------------------------------------
docker exec %CONTAINER_NAME% n8n --version
echo.

echo 2️⃣ 搜索 AI 相关的节点文件
echo ------------------------------------------
echo 正在搜索 n8n 核心中的 AI 节点...
docker exec %CONTAINER_NAME% sh -c "find /usr/local/lib/node_modules/n8n -name '*Agent*.node.js' -o -name '*OpenAi*.node.js' -o -name '*Anthropic*.node.js' 2>/dev/null | head -10"
echo.

echo 3️⃣ 检查 n8n 包中的 LangChain 依赖
echo ------------------------------------------
docker exec %CONTAINER_NAME% sh -c "cat /usr/local/lib/node_modules/n8n/package.json 2>/dev/null | grep -i 'langchain\|@langchain' | head -5"
echo.

echo 4️⃣ 列出 n8n 的 AI 相关模块
echo ------------------------------------------
docker exec %CONTAINER_NAME% sh -c "ls /usr/local/lib/node_modules/n8n/node_modules/ 2>/dev/null | grep -i 'langchain\|openai\|anthropic' | head -10"
echo.

echo ==========================================
echo 📋 最终验证方法
echo ==========================================
echo.
echo ✅ 最可靠的验证方法是直接在界面中查看：
echo.
echo 1. 打开浏览器访问: http://localhost:5679
echo 2. 点击 "New Workflow" (新建工作流)
echo 3. 点击 "+" 添加节点
echo 4. 在搜索框输入: AI
echo.
echo 💡 如果能看到以下节点，说明 AI 功能已可用：
echo    • AI Agent
echo    • AI Transform
echo    • OpenAI Chat Model
echo    • Basic LLM Chain
echo.
echo 🔧 如果看不到这些节点：
echo    1. 清除浏览器缓存
echo    2. 使用无痕模式访问
echo    3. 重启容器: docker restart %CONTAINER_NAME%
echo.
echo 按任意键打开浏览器...
pause >nul
start http://localhost:5679
