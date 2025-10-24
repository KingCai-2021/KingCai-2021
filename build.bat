@echo off
echo ========================================
echo PDF工具箱 - 打包脚本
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

echo 开始打包应用...
echo.

REM 清理旧的构建文件
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist

REM 使用PyInstaller打包
echo 正在使用PyInstaller打包...
pyinstaller pdf_toolbox.spec

if %errorlevel% neq 0 (
    echo.
    echo 错误: 打包失败
    pause
    exit /b 1
)

echo.
echo ========================================
echo 打包完成！
echo ========================================
echo.
echo 可执行文件位置: dist\PDFToolbox\PDFToolbox.exe
echo.
echo 使用说明:
echo 1. 将 dist\PDFToolbox 文件夹复制到目标位置
echo 2. 双击 PDFToolbox.exe 启动应用
echo 3. 应用将在系统托盘显示
echo 4. 右键托盘图标可设置开机启动
echo.
pause
