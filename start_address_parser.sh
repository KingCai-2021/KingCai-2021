#!/bin/bash

echo "========================================"
echo "中国地址批量解析工具"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "[错误] 未找到Python3，请先安装Python 3.8或更高版本"
    exit 1
fi

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "[提示] 虚拟环境不存在，正在创建..."
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "[错误] 创建虚拟环境失败"
        exit 1
    fi
    echo "[成功] 虚拟环境创建完成"
fi

# Activate virtual environment
echo "[提示] 激活虚拟环境..."
source venv/bin/activate
if [ $? -ne 0 ]; then
    echo "[错误] 激活虚拟环境失败"
    exit 1
fi

# Install dependencies
echo "[提示] 检查并安装依赖包..."
pip install streamlit pandas openpyxl cpca -q
if [ $? -ne 0 ]; then
    echo "[警告] 部分依赖安装可能失败，尝试继续..."
fi

echo ""
echo "========================================"
echo "正在启动地址解析工具..."
echo "========================================"
echo ""
echo "提示: "
echo "- 浏览器将自动打开应用界面"
echo "- 如未自动打开，请访问: http://localhost:8501"
echo "- 按 Ctrl+C 可停止服务"
echo ""

# Start Streamlit app
streamlit run address_parser_app.py
