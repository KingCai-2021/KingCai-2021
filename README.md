# 在线PDF工具箱 & 地址批量解析工具

一个功能齐全的工具集合，包含在线PDF处理工具和中国地址批量解析工具。

## 📍 中国地址批量解析工具 (NEW!)

基于 Streamlit 的高准确度、高效率的中国地址批量解析工具。

### 快速启动

**Windows:**
```bash
start_address_parser.bat
```

**Linux/Mac:**
```bash
./start_address_parser.sh
```

### 主要功能

- 📤 **多种输入方式** - 支持文件上传（CSV/Excel/TXT）或直接粘贴
- 🎯 **高精度解析** - 准确识别省、市、区/县、详细地址
- ⚡ **高性能批处理** - 多线程并发，支持数百条地址同时处理
- 📊 **多格式导出** - CSV、Excel、JSON格式导出
- 🔄 **失败重试** - 自动识别失败项并支持重新解析
- 💾 **智能缓存** - 避免重复解析，提升效率

详细文档: [ADDRESS_PARSER_README.md](ADDRESS_PARSER_README.md) | [地址解析使用指南.md](地址解析使用指南.md)

---

## 📑 在线PDF工具箱

一个功能齐全的在线PDF处理工具，类似于pdf24.org，可以在Windows Server上部署，无需Docker。

## ✨ 界面设计

采用**现代化苹果风格设计**，提供优雅流畅的用户体验：

- 🎨 **玻璃拟态效果** - 半透明毛玻璃背景，现代感十足
- 🌈 **渐变色彩** - 精美的渐变背景和按钮设计
- ✨ **流畅动画** - 页面元素滚动显示，交互动画丝滑流畅
- 📱 **响应式设计** - 完美适配桌面、平板和手机
- 🎯 **直观交互** - 拖拽上传、实时反馈、动效引导

## 功能特性

- 📑 **合并PDF** - 将多个PDF文件合并成一个
- ✂️ **拆分PDF** - 将PDF文件拆分成多个文件
- 🗜️ **压缩PDF** - 减小PDF文件大小
- 🔄 **旋转PDF** - 旋转PDF页面方向
- 📄 **提取页面** - 从PDF中提取指定页面
- 🖼️ **PDF转图片** - 将PDF页面转换为图片
- 📷 **图片转PDF** - 将多张图片合并为PDF
- 💧 **添加水印** - 为PDF添加文字水印
- 🔒 **保护PDF** - 为PDF添加密码保护
- 🔓 **解锁PDF** - 移除PDF密码保护

## 🚀 使用方式

### 方式一：独立可执行程序（推荐）

**无需Python环境，开箱即用！**

1. 下载已打包的可执行程序
2. 双击 `PDFToolbox.exe` 启动
3. 程序自动显示在系统托盘
4. 浏览器自动打开应用界面
5. 右键托盘图标可设置开机启动

**特点**：
- ✅ 无需安装Python
- ✅ 系统托盘运行
- ✅ 支持开机启动
- ✅ 双击即用

**打包说明**：参见 [打包指南.md](打包指南.md)

### 方式二：源码运行

**适合开发者和需要定制的用户**

## 系统要求

- Windows Server 2012 R2 或更高版本
- Python 3.8 或更高版本
- 至少 2GB RAM
- 至少 1GB 磁盘空间

## 快速开始（源码运行）

### 1. 安装Python

如果系统中还没有安装Python，请从官网下载并安装：
- 下载地址：https://www.python.org/downloads/
- 安装时请勾选"Add Python to PATH"选项

### 2. 下载代码

将项目代码下载到服务器，例如：
```
C:\pdf-toolbox\
```

### 3. 运行安装脚本

双击运行 `setup_windows.bat`，脚本会自动：
- 检查Python环境
- 创建虚拟环境
- 安装所有依赖包

### 4. 启动服务器

双击运行 `start_server.bat`，服务器将在端口5000上启动。

### 5. 访问应用

在浏览器中打开：
```
http://localhost:5000
```

## 📦 打包为可执行程序

### 一键打包（最简单）

双击运行：
```
一键打包.bat
```

根据提示选择：
- **选项1**：标准打包（生成文件夹）
- **选项2**：单文件打包（生成单个exe）

### 手动打包步骤

1. **安装依赖**
```cmd
setup_windows.bat
```

2. **创建图标（可选）**
```cmd
create_icon.bat
```

3. **选择打包方式**

标准打包：
```cmd
build.bat
```

单文件打包：
```cmd
build_onefile.bat
```

4. **测试程序**
```cmd
test_exe.bat
```

### 打包结果

**标准打包**：`dist\PDFToolbox\`
- 文件夹包含exe和所有依赖
- 启动速度快
- 体积相对较小

**单文件打包**：`dist\PDFToolbox.exe`
- 单个exe文件
- 方便分发
- 文件较大（100-200MB）

详细说明请参考：[打包指南.md](打包指南.md)

## 生产环境部署

### 方式一：使用Waitress（推荐）

1. 运行 `start_server_production.bat`
2. 服务器将在端口8080上启动
3. 建议配置防火墙规则限制访问

### 方式二：配置IIS反向代理

1. 安装IIS和URL Rewrite模块
2. 安装Application Request Routing (ARR)
3. 配置反向代理到本地Python服务

#### IIS配置步骤：

1. 打开IIS管理器
2. 选择站点，添加新的应用程序
3. 配置URL Rewrite规则：

```xml
<rule name="PDF Toolbox" stopProcessing="true">
    <match url="(.*)" />
    <action type="Rewrite" url="http://localhost:8080/{R:1}" />
</rule>
```

### 方式三：配置为Windows服务

使用NSSM（Non-Sucking Service Manager）将应用配置为Windows服务：

1. 下载NSSM：https://nssm.cc/download
2. 解压到任意目录，例如 `C:\nssm\`
3. 以管理员身份运行CMD，执行：

```cmd
cd C:\nssm\win64
nssm install PDFToolbox
```

4. 在弹出的窗口中配置：
   - Path: `C:\pdf-toolbox\venv\Scripts\python.exe`
   - Startup directory: `C:\pdf-toolbox`
   - Arguments: `-c "from waitress import serve; from app import app; serve(app, host='0.0.0.0', port=8080, threads=4)"`

5. 启动服务：
```cmd
nssm start PDFToolbox
```

## 环境变量配置

可以通过环境变量自定义配置：

- `SECRET_KEY` - Flask密钥，生产环境必须设置为随机字符串
- `FLASK_ENV` - 环境类型，生产环境设置为 `production`

在Windows中设置环境变量：
```cmd
setx SECRET_KEY "your-random-secret-key-here"
setx FLASK_ENV "production"
```

## 安全建议

1. **修改SECRET_KEY**：生产环境必须修改为随机字符串
2. **配置防火墙**：限制只允许必要的端口访问
3. **使用HTTPS**：建议配置SSL证书，通过IIS或Nginx提供HTTPS
4. **定期清理**：应用会自动清理1小时前的临时文件
5. **文件大小限制**：默认最大100MB，可在 `config.py` 中修改

## 目录结构

```
pdf-toolbox/
├── app.py                 # Flask主应用
├── config.py              # 配置文件
├── requirements.txt       # Python依赖
├── setup_windows.bat      # Windows安装脚本
├── start_server.bat       # 开发环境启动脚本
├── start_server_production.bat  # 生产环境启动脚本
├── static/               # 静态文件
│   ├── css/             # 样式文件
│   ├── js/              # JavaScript文件
│   ├── uploads/         # 上传文件临时目录
│   └── temp/            # 处理后文件临时目录
├── templates/           # HTML模板
└── utils/              # 工具模块
    └── pdf_operations.py  # PDF处理函数
```

## 常见问题

### 1. Python未找到

确保Python已正确安装并添加到PATH环境变量中。

### 2. 依赖安装失败

如果某些包安装失败，可以尝试：
```cmd
pip install --upgrade pip
pip install -r requirements.txt --no-cache-dir
```

### 3. 端口被占用

修改启动脚本中的端口号，或者停止占用该端口的其他程序。

### 4. 文件处理失败

检查：
- 文件格式是否正确
- 文件大小是否超过限制
- 磁盘空间是否充足
- 查看日志了解具体错误

### 5. 上传文件过大

修改 `config.py` 中的 `MAX_CONTENT_LENGTH` 设置：
```python
MAX_CONTENT_LENGTH = 200 * 1024 * 1024  # 200MB
```

## 性能优化

1. **增加Worker数量**：在生产环境脚本中增加 `threads` 参数
2. **配置缓存**：使用Redis或Memcached缓存
3. **负载均衡**：多台服务器部署，使用负载均衡器分发请求
4. **CDN加速**：静态资源使用CDN加速

## 更新日志

### v1.0.0 (2024-01-01)
- 初始版本发布
- 实现10个核心PDF处理功能
- 支持Windows Server部署
- 提供批处理脚本简化部署

## 许可证

MIT License

## 技术栈

- **后端**: Python 3.8+, Flask 3.0
- **PDF处理**: pypdf, pypdfium2, reportlab
- **图像处理**: Pillow, img2pdf
- **服务器**: Waitress (Windows生产环境)
- **前端**: HTML5, CSS3, JavaScript (原生)

## 贡献

欢迎提交Issue和Pull Request！

## 支持

如有问题或建议，请提交Issue。
