@echo off
chcp 65001 >nul
echo ========================================
echo PDF工具箱 - 测试打包程序
echo ========================================
echo.

if exist "dist\PDFToolbox\PDFToolbox.exe" (
    echo ✅ 发现标准打包程序
    echo 路径: dist\PDFToolbox\PDFToolbox.exe
    echo.
    set /p test1=是否运行测试? (Y/N): 
    if /i "%test1%"=="Y" (
        echo.
        echo 正在启动程序...
        echo 请检查:
        echo 1. 程序是否正常启动
        echo 2. 浏览器是否自动打开
        echo 3. 系统托盘是否显示图标
        echo 4. 右键托盘图标菜单是否正常
        echo.
        start "" "dist\PDFToolbox\PDFToolbox.exe"
        echo.
        echo 程序已启动，请在系统托盘查看
        echo 测试完成后，右键托盘图标选择"退出"
        echo.
    )
)

if exist "dist\PDFToolbox.exe" (
    echo ✅ 发现单文件打包程序
    echo 路径: dist\PDFToolbox.exe
    echo.
    set /p test2=是否运行测试? (Y/N): 
    if /i "%test2%"=="Y" (
        echo.
        echo 正在启动程序...
        echo 注意: 单文件首次启动较慢，请耐心等待
        echo.
        echo 请检查:
        echo 1. 程序是否正常启动
        echo 2. 浏览器是否自动打开
        echo 3. 系统托盘是否显示图标
        echo 4. 右键托盘图标菜单是否正常
        echo.
        start "" "dist\PDFToolbox.exe"
        echo.
        echo 程序已启动，请在系统托盘查看
        echo 测试完成后，右键托盘图标选择"退出"
        echo.
    )
)

if not exist "dist\PDFToolbox\PDFToolbox.exe" (
    if not exist "dist\PDFToolbox.exe" (
        echo ❌ 未找到打包程序
        echo.
        echo 请先运行以下命令之一:
        echo - 一键打包.bat
        echo - build.bat
        echo - build_onefile.bat
        echo.
    )
)

pause
