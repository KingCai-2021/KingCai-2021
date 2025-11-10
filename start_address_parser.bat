@echo off
chcp 65001 > nul
echo ========================================
echo 中国地址批量解析工具
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未找到Python，请先安装Python 3.8或更高版本
    echo 下载地址: https://www.python.org/downloads/
    pause
    exit /b 1
)

REM Check if virtual environment exists
if not exist "venv\" (
    echo [提示] 虚拟环境不存在，正在创建...
    python -m venv venv
    if errorlevel 1 (
        echo [错误] 创建虚拟环境失败
        pause
        exit /b 1
    )
    echo [成功] 虚拟环境创建完成
)

REM Activate virtual environment
echo [提示] 激活虚拟环境...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo [错误] 激活虚拟环境失败
    pause
    exit /b 1
)

REM Install dependencies
echo [提示] 检查并安装依赖包...
pip install streamlit pandas openpyxl cpca -q
if errorlevel 1 (
    echo [警告] 部分依赖安装可能失败，尝试继续...
)

echo.
echo ========================================
echo 正在启动地址解析工具...
echo ========================================
echo.
echo 提示: 
echo - 浏览器将自动打开应用界面
echo - 如未自动打开，请访问: http://localhost:8501
echo - 按 Ctrl+C 可停止服务
echo.

REM Start Streamlit app
streamlit run address_parser_app.py

pause
