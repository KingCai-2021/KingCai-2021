@echo off
echo ========================================
echo PDF工具箱 - 创建应用图标
echo ========================================
echo.

REM 检查虚拟环境
if not exist venv (
    echo 错误: 虚拟环境不存在，请先运行 setup_windows.bat
    pause
    exit /b 1
)

REM 激活虚拟环境
call venv\Scripts\activate.bat

echo 正在创建应用图标...
python create_icon.py

if %errorlevel% neq 0 (
    echo 错误: 图标创建失败
    pause
    exit /b 1
)

echo.
echo 图标创建成功！
echo 文件位置: icon.ico
echo.
echo 现在可以运行 build.bat 或 build_onefile.bat 进行打包
echo.
pause
