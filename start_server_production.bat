@echo off
echo ========================================
echo PDF工具箱 - 生产环境启动脚本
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

REM 设置生产环境变量
set FLASK_ENV=production
set SECRET_KEY=please-change-this-to-a-random-secret-key

echo 正在启动生产服务器...
echo.
echo 服务器地址: http://localhost:8080
echo.
echo 提示: 建议配置IIS反向代理或使用其他Web服务器
echo.

REM 启动服务器（生产环境使用更多worker）
python -c "from waitress import serve; from app import app; serve(app, host='0.0.0.0', port=8080, threads=4)"
