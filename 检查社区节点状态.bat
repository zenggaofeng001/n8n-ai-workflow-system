@echo off
chcp 65001 >nul
echo ==========================================
echo 🔍 检查 n8n 社区节点状态
echo ==========================================
echo.

set CONTAINER_NAME=n8n-setup-n8n-1

echo 1️⃣ 检查 n8n 版本
echo ------------------------------------------
docker exec %CONTAINER_NAME% n8n --version
echo.

echo 2️⃣ 检查环境变量
echo ------------------------------------------
docker exec %CONTAINER_NAME% printenv | findstr "N8N_COMMUNITY"
echo.

echo 3️⃣ 检查 .n8n 目录结构
echo ------------------------------------------
docker exec %CONTAINER_NAME% ls -la /home/node/.n8n/
echo.

echo 4️⃣ 检查已安装的社区节点
echo ------------------------------------------
docker exec %CONTAINER_NAME% sh -c "ls -la /home/node/.n8n/nodes/ 2>nul || echo '未找到 nodes 目录'"
echo.

echo 5️⃣ 检查 node_modules 中的 LangChain
echo ------------------------------------------
docker exec %CONTAINER_NAME% sh -c "ls -la /home/node/.n8n/node_modules/ 2>nul | findstr langchain || echo '未找到 langchain 包'"
echo.

echo 6️⃣ 检查全局 node_modules
echo ------------------------------------------
docker exec %CONTAINER_NAME% sh -c "ls /usr/local/lib/node_modules/n8n/node_modules/ 2>nul | findstr -i 'langchain ai' || echo '在全局模块中未找到'"
echo.

echo ==========================================
echo 📊 总结
echo ==========================================
echo.
echo 💡 重要提示：
echo n8n 1.122.4 版本已经内置了 AI/LangChain 节点
echo 这些节点是 n8n 核心的一部分，不是社区节点
echo.
echo 📋 验证方法：
echo 1. 访问 http://localhost:5679
echo 2. 创建新工作流
echo 3. 搜索 "AI" - 应该能看到内置的 AI 节点
echo.
echo 🔧 如果看不到 AI 节点：
echo 1. 重启容器: docker restart %CONTAINER_NAME%
echo 2. 清除浏览器缓存
echo 3. 使用无痕模式访问
echo.
pause
