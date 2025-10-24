@echo off
chcp 65001 >nul
echo ========================================
echo PDF工具箱 - 一键打包工具
echo ========================================
echo.
echo 本脚本将自动完成以下步骤:
echo 1. 检查虚拟环境
echo 2. 创建应用图标
echo 3. 打包为可执行程序
echo.
echo 请选择打包方式:
echo [1] 标准打包（文件夹，推荐）
echo [2] 单文件打包（单个exe，体积大）
echo.
set /p choice=请输入选择 (1 或 2): 

if "%choice%"=="1" goto standard
if "%choice%"=="2" goto onefile
echo 无效选择，默认使用标准打包
goto standard

:standard
echo.
echo ========================================
echo 开始标准打包流程
echo ========================================
echo.

REM 检查虚拟环境
if not exist venv (
    echo [1/4] 创建虚拟环境...
    python -m venv venv
    call venv\Scripts\activate.bat
    python -m pip install --upgrade pip
    pip install -r requirements.txt
) else (
    echo [1/4] 虚拟环境已存在
    call venv\Scripts\activate.bat
)

echo.
echo [2/4] 创建应用图标...
python create_icon.py
if %errorlevel% neq 0 (
    echo 警告: 图标创建失败，将使用默认图标
)

echo.
echo [3/4] 清理旧文件...
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist

echo.
echo [4/4] 开始打包...
echo 这可能需要几分钟时间，请耐心等待...
pyinstaller pdf_toolbox.spec

if %errorlevel% neq 0 (
    echo.
    echo ❌ 打包失败！请检查错误信息
    pause
    exit /b 1
)

goto success

:onefile
echo.
echo ========================================
echo 开始单文件打包流程
echo ========================================
echo.

REM 检查虚拟环境
if not exist venv (
    echo [1/4] 创建虚拟环境...
    python -m venv venv
    call venv\Scripts\activate.bat
    python -m pip install --upgrade pip
    pip install -r requirements.txt
) else (
    echo [1/4] 虚拟环境已存在
    call venv\Scripts\activate.bat
)

echo.
echo [2/4] 创建应用图标...
python create_icon.py
if %errorlevel% neq 0 (
    echo 警告: 图标创建失败，将使用默认图标
)

echo.
echo [3/4] 清理旧文件...
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist

echo.
echo [4/4] 开始打包（单文件模式）...
echo 注意: 单文件打包需要更长时间（5-10分钟），请耐心等待...
pyinstaller pdf_toolbox_onefile.spec

if %errorlevel% neq 0 (
    echo.
    echo ❌ 打包失败！请检查错误信息
    pause
    exit /b 1
)

goto success

:success
echo.
echo ========================================
echo ✅ 打包完成！
echo ========================================
echo.

if "%choice%"=="2" (
    echo 📦 可执行文件位置: dist\PDFToolbox.exe
    echo 📏 文件大小: 
    for %%F in (dist\PDFToolbox.exe) do echo    %%~zF 字节
    echo.
    echo 使用说明:
    echo 1. 复制 PDFToolbox.exe 到任意位置
    echo 2. 双击运行即可
    echo 3. 首次运行会解压临时文件
) else (
    echo 📦 可执行文件位置: dist\PDFToolbox\
    echo 📂 文件夹大小: 
    for /f "tokens=3" %%a in ('dir /s /a "dist\PDFToolbox\" ^| find "个文件"') do echo    %%a 字节
    echo.
    echo 使用说明:
    echo 1. 复制整个 PDFToolbox 文件夹到目标位置
    echo 2. 双击 PDFToolbox.exe 运行
)

echo.
echo 💡 应用功能:
echo    • 双击启动，自动在浏览器打开
echo    • 显示在系统托盘
echo    • 右键托盘图标可设置开机启动
echo    • 再次右键选择"退出"关闭程序
echo.

set /p open=是否现在打开文件夹? (Y/N): 
if /i "%open%"=="Y" (
    if "%choice%"=="2" (
        explorer /select,dist\PDFToolbox.exe
    ) else (
        explorer dist\PDFToolbox
    )
)

echo.
pause
