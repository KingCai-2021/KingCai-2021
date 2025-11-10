# 地址批量解析工具 - 安装部署指南

## 📋 系统要求

### 最低要求
- **操作系统**: Windows 7+, Linux (Ubuntu 18.04+), macOS 10.14+
- **Python**: 3.8 或更高版本
- **内存**: 2GB RAM
- **磁盘空间**: 500MB

### 推荐配置
- **操作系统**: Windows 10/11, Ubuntu 20.04+, macOS 11+
- **Python**: 3.9 或 3.10
- **内存**: 4GB+ RAM
- **磁盘空间**: 1GB
- **CPU**: 4核心以上（用于多线程处理）

## 🚀 安装步骤

### Windows 系统

#### 方法一：一键启动（推荐）

1. **确保已安装 Python**
   - 打开命令提示符，输入 `python --version`
   - 如未安装，从 [python.org](https://www.python.org/downloads/) 下载安装
   - 安装时勾选 "Add Python to PATH"

2. **双击启动脚本**
   ```
   start_address_parser.bat
   ```

3. **首次启动会自动**:
   - 创建虚拟环境
   - 安装所需依赖
   - 启动应用

4. **浏览器自动打开应用界面**
   - 地址: http://localhost:8501

#### 方法二：手动安装

```cmd
# 1. 创建虚拟环境
python -m venv venv

# 2. 激活虚拟环境
venv\Scripts\activate

# 3. 安装依赖
pip install streamlit pandas openpyxl cpca

# 4. 启动应用
streamlit run address_parser_app.py
```

### Linux/Mac 系统

#### 方法一：一键启动（推荐）

1. **确保已安装 Python 3**
   ```bash
   python3 --version
   ```

2. **赋予执行权限并启动**
   ```bash
   chmod +x start_address_parser.sh
   ./start_address_parser.sh
   ```

3. **浏览器自动打开应用界面**
   - 地址: http://localhost:8501

#### 方法二：手动安装

```bash
# 1. 创建虚拟环境
python3 -m venv venv

# 2. 激活虚拟环境
source venv/bin/activate

# 3. 安装依赖
pip install streamlit pandas openpyxl cpca

# 4. 启动应用
streamlit run address_parser_app.py
```

## 📦 依赖包说明

### 核心依赖

| 包名 | 版本要求 | 用途 |
|-----|---------|------|
| streamlit | ≥1.28.0 | Web界面框架 |
| pandas | ≥2.0.0 | 数据处理和分析 |
| openpyxl | ≥3.1.0 | Excel文件读写 |
| cpca | ≥0.5.0 | 中国地址解析 |

### 自动安装

启动脚本会自动安装所有依赖，无需手动操作。

如需手动安装完整依赖：
```bash
pip install -r requirements.txt
```

## 🔧 配置说明

### 默认配置

应用使用以下默认配置：

- **端口**: 8501
- **主机**: localhost (127.0.0.1)
- **并发线程数**: 4
- **缓存容量**: 10000条

### 自定义端口

如果8501端口被占用，可以指定其他端口：

```bash
streamlit run address_parser_app.py --server.port 8502
```

### 允许外部访问

如需从其他机器访问（如局域网）：

```bash
streamlit run address_parser_app.py --server.address 0.0.0.0
```

**安全提示**: 生产环境建议配置防火墙规则。

## 🧪 验证安装

### 1. 运行测试脚本

```bash
# 激活虚拟环境后
python test_address_parser.py
```

**预期输出**:
```
==================================================
地址解析器测试
==================================================

测试地址数量: 12
--------------------------------------------------

[1/12] 测试地址: 北京市朝阳区建国路88号SOHO现代城
  ✓ 解析成功 (0.XXX秒)
    省: 北京市
    市: 北京市
    区/县: 朝阳区
    详细地址: 建国路88号SOHO现代城
    ...
```

### 2. 测试Web界面

1. 访问 http://localhost:8501
2. 点击 "📤 上传文件" 标签
3. 上传 `test_addresses.csv`
4. 点击 "🚀 开始解析"
5. 验证结果正确

### 3. 检查依赖版本

```bash
pip list | grep -E "(streamlit|pandas|openpyxl|cpca)"
```

## 🐛 故障排除

### 问题1: Python未找到

**症状**: `python: command not found`

**解决方案**:
- Windows: 重新安装Python并勾选 "Add to PATH"
- Linux/Mac: `sudo apt install python3` 或 `brew install python3`

### 问题2: pip安装失败

**症状**: `pip install` 报错

**解决方案**:
```bash
# 升级pip
python -m pip install --upgrade pip

# 清除缓存重试
pip install --no-cache-dir streamlit pandas openpyxl cpca
```

### 问题3: 端口被占用

**症状**: `Address already in use`

**解决方案**:
```bash
# 方法1: 更换端口
streamlit run address_parser_app.py --server.port 8502

# 方法2: 找出并终止占用进程
# Windows
netstat -ano | findstr :8501
taskkill /PID <进程ID> /F

# Linux/Mac
lsof -i :8501
kill <进程ID>
```

### 问题4: CPCA安装失败

**症状**: `Failed building wheel for cpca`

**解决方案**:
```bash
# 安装编译工具
# Windows: 安装 Visual C++ Build Tools
# Linux
sudo apt install python3-dev build-essential

# Mac
xcode-select --install

# 重试安装
pip install cpca
```

### 问题5: 虚拟环境激活失败

**症状**: 虚拟环境无法激活

**解决方案**:

Windows (PowerShell权限问题):
```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

Linux/Mac (权限问题):
```bash
chmod +x venv/bin/activate
source venv/bin/activate
```

### 问题6: 中文显示乱码

**症状**: 界面或导出文件中文乱码

**解决方案**:
- CSV文件: 使用 UTF-8 with BOM 编码（已自动处理）
- 终端: 设置终端编码为UTF-8
  ```bash
  # Windows CMD
  chcp 65001
  ```

## 🔒 安全建议

### 生产环境部署

1. **使用HTTPS**
   ```bash
   # 配置SSL证书
   streamlit run address_parser_app.py \
     --server.sslCertFile=cert.pem \
     --server.sslKeyFile=key.pem
   ```

2. **限制访问**
   ```bash
   # 使用反向代理（Nginx/Apache）
   # 配置身份认证
   # 设置访问白名单
   ```

3. **防火墙规则**
   ```bash
   # 仅允许特定IP访问
   # Linux (iptables)
   iptables -A INPUT -p tcp --dport 8501 -s 192.168.1.0/24 -j ACCEPT
   iptables -A INPUT -p tcp --dport 8501 -j DROP
   ```

## 📊 性能优化

### 1. 调整线程数

根据CPU核心数调整并发线程数：
- 4核CPU: 4-6线程
- 8核CPU: 6-10线程
- 16核CPU: 10-16线程

### 2. 增加内存

处理大量数据时，建议：
- 1000条以下: 2GB RAM
- 1000-5000条: 4GB RAM
- 5000条以上: 8GB+ RAM

### 3. SSD存储

使用SSD可以提升：
- 文件读取速度
- 缓存写入速度
- 整体响应速度

## 🔄 更新升级

### 更新应用

```bash
# 1. 激活虚拟环境
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# 2. 更新依赖
pip install --upgrade streamlit pandas openpyxl cpca

# 3. 重启应用
```

### 更新CPCA数据

```bash
pip install --upgrade cpca
```

## 🌐 网络环境

### 离线安装

如果无法访问外网：

1. **在有网环境下载依赖包**
   ```bash
   pip download streamlit pandas openpyxl cpca -d packages/
   ```

2. **在离线环境安装**
   ```bash
   pip install --no-index --find-links=packages/ streamlit pandas openpyxl cpca
   ```

### 使用国内镜像

加速依赖安装：

```bash
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple streamlit pandas openpyxl cpca
```

## 📱 移动设备访问

### 局域网访问

1. **获取服务器IP**
   ```bash
   # Linux/Mac
   ifconfig
   
   # Windows
   ipconfig
   ```

2. **启动服务并允许外部访问**
   ```bash
   streamlit run address_parser_app.py --server.address 0.0.0.0
   ```

3. **从手机/平板访问**
   ```
   http://[服务器IP]:8501
   ```

## 🎓 学习资源

### 官方文档
- [Streamlit文档](https://docs.streamlit.io/)
- [Pandas文档](https://pandas.pydata.org/docs/)
- [CPCA项目](https://github.com/DQinYuan/chinese_province_city_area_mapper)

### 本项目文档
- [快速上手](ADDRESS_PARSER_QUICKSTART.md)
- [完整功能](ADDRESS_PARSER_README.md)
- [详细指南](地址解析使用指南.md)

## 💬 技术支持

### 常见问题
查看 [地址解析使用指南.md](地址解析使用指南.md) 的"常见问题"章节

### 报告问题
提交Issue时请包含：
1. 操作系统和版本
2. Python版本
3. 错误信息完整输出
4. 复现步骤

## ✅ 安装检查清单

- [ ] Python 3.8+ 已安装
- [ ] 虚拟环境已创建
- [ ] 依赖包已安装
- [ ] 测试脚本运行成功
- [ ] Web界面可以访问
- [ ] 测试数据解析正常
- [ ] 导出功能工作正常

---

**安装完成！开始使用地址解析工具吧！** 🎉
