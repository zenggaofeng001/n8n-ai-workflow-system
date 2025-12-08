@echo off
echo ========================================
echo  启动 n8n AI 助手（官方克隆版）
echo ========================================
echo.

echo 🚀 启动服务...
echo.
echo 功能：
echo   ✓ 双模式AI（问答 + 构建）
echo   ✓ 8个官方预设模板
echo   ✓ 工作流智能生成
echo.

cd /d h:\n8ngongzuoliu

echo 启动后端服务...
start "n8n AI Backend" cmd /k "python n8n_ai_backend.py"

timeout /t 3 /nobreak >nul

echo.
echo ✅ 服务已启动！
echo.
echo 访问地址：
echo   - API文档: http://localhost:8020/docs
echo   - 健康检查: http://localhost:8020/health
echo   - 模板列表: http://localhost:8020/api/templates
echo.
echo 按任意键打开浏览器...
pause >nul

start http://localhost:8020/docs
