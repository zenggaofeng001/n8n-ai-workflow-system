@echo off
chcp 65001 >nul
cls
echo.
echo ========================================
echo    n8n AI 快速测试
echo ========================================
echo.

REM 检查 AI 后端是否运行
echo [1/2] 检查 AI 后端状态...
curl -s http://localhost:8020/health >nul 2>&1

if %errorlevel% equ 0 (
    echo ✓ AI 后端已在运行
    goto :run_test
)

echo ✗ AI 后端未运行
echo.
echo [启动] AI 后端服务...
echo.
echo 请在新窗口中运行以下命令:
echo   python n8n_ai_backend_v2.py
echo.
echo 或者按任意键自动启动...
pause >nul

start "n8n AI Backend" cmd /k "python n8n_ai_backend_v2.py"
echo.
echo ✓ 已在新窗口启动 AI 后端
echo.
echo 等待服务就绪 (15秒)...
timeout /t 15 /nobreak >nul

:run_test
echo.
echo [2/2] 运行测试...
echo ========================================
echo.

python test_n8n_ai_e2e.py

echo.
echo ========================================
echo 测试完成！
echo ========================================
echo.
pause
