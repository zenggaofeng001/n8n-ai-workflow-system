@echo off
chcp 65001 >nul
cls
echo.
echo ========================================
echo    n8n AI 完整功能测试
echo    (自动启动所有服务)
echo ========================================
echo.

echo [1/4] 检查 Python 环境...
python --version >nul 2>&1
if errorlevel 1 (
    echo ✗ Python 未安装
    pause
    exit /b 1
)
echo ✓ Python 已安装

echo.
echo [2/4] 检查依赖包...
pip show requests >nul 2>&1
if errorlevel 1 (
    echo 安装 requests...
    pip install requests >nul 2>&1
)
echo ✓ 依赖包已就绪

echo.
echo [3/4] 检查并启动 AI 后端服务...

REM 检查服务是否已运行
curl -s http://localhost:8020/health >nul 2>&1
if %errorlevel% equ 0 (
    echo ✓ AI 后端已在运行
) else (
    echo 启动 AI 后端服务...
    start "n8n AI Backend" cmd /k python n8n_ai_backend_v2.py
    echo ✓ AI 后端启动命令已执行
    echo   (在新窗口中运行)
    
    echo.
    echo 等待服务就绪...
    timeout /t 15 /nobreak >nul
    echo ✓ 等待完成
)

echo.
echo [4/4] 运行端到端测试...
echo ========================================
echo.

python test_n8n_ai_e2e.py

echo.
echo ========================================
echo 测试完成！
echo ========================================
echo.
echo 查看详细报告:
echo   - n8n_ai_e2e_test_report.json
echo.
echo 提示: AI 后端服务在另一个窗口运行
echo       关闭该窗口可停止服务
echo.
pause
