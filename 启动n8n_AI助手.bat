@echo off
chcp 65001 >nul
cls
echo.
echo ========================================
echo    启动 n8n AI 助手服务
echo ========================================
echo.

echo [1/3] 检查环境...
python --version >nul 2>&1
if errorlevel 1 (
    echo ✗ Python 未安装
    pause
    exit /b 1
)
echo ✓ Python 已安装

echo.
echo [2/3] 安装依赖...
pip install fastapi uvicorn google-generativeai requests pydantic >nul 2>&1
echo ✓ 依赖已安装

echo.
echo [3/3] 启动服务...
echo.
echo ========================================
echo 服务信息:
echo ========================================
echo 后端 API: http://localhost:8020
echo API 文档: http://localhost:8020/docs
echo n8n 界面: http://localhost:5679
echo ========================================
echo.
echo 提示: 在 n8n 界面中安装 Tampermonkey 脚本
echo 脚本文件: n8n-ai-integration.user.js
echo.
echo 按 Ctrl+C 停止服务
echo ========================================
echo.

python n8n_ai_backend.py

pause
