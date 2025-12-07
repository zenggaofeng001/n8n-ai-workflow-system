@echo off
chcp 65001 >nul
cls
echo.
echo ========================================
echo    n8n AI 完整功能测试
echo ========================================
echo.
echo 测试内容:
echo   1. n8n 服务连接 (5679端口)
echo   2. AI 后端服务
echo   3. 创建简单工作流
echo   4. 创建复杂工作流 (RAG)
echo   5. 节点搜索
echo   6. 节点解释
echo   7. 工作流优化
echo   8. 浏览器集成
echo.
echo ========================================
echo.

echo [检查] Python 环境...
python --version >nul 2>&1
if errorlevel 1 (
    echo ✗ Python 未安装
    pause
    exit /b 1
)
echo ✓ Python 已安装

echo.
echo [检查] 依赖包...
pip show requests >nul 2>&1
if errorlevel 1 (
    echo 安装 requests...
    pip install requests >nul 2>&1
)
echo ✓ 依赖包已就绪

echo.
echo [启动] 端到端测试...
echo.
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
pause
