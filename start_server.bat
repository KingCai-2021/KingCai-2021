@echo off
echo ========================================
echo PDF工具箱 - 启动服务器
echo ========================================
echo.

REM 检查虚拟环境是否存在
if not exist venv (
    echo 错误: 虚拟环境不存在，请先运行 setup_windows.bat
    pause
    exit /b 1
)

REM 激活虚拟环境
call venv\Scripts\activate.bat

REM 创建必要的目录
if not exist static\uploads mkdir static\uploads
if not exist static\temp mkdir static\temp

echo 正在启动服务器...
echo.
echo 服务器地址: http://localhost:5000
echo 按 Ctrl+C 停止服务器
echo.

REM 启动服务器（使用waitress，适合Windows生产环境）
python -c "from waitress import serve; from app import app; serve(app, host='0.0.0.0', port=5000)"
