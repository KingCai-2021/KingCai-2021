# Windows Server部署指南

## 一、准备工作

### 1.1 系统要求
- Windows Server 2012 R2 或更高版本
- 管理员权限
- 互联网连接（用于下载依赖）

### 1.2 安装Python

1. 访问Python官网：https://www.python.org/downloads/windows/
2. 下载Python 3.8或更高版本的Windows安装包
3. 运行安装程序，**重要**：勾选"Add Python to PATH"
4. 验证安装：
```cmd
python --version
```

## 二、快速部署（开发/测试环境）

### 2.1 下载项目

将项目文件复制到服务器，例如：
```
C:\pdf-toolbox\
```

### 2.2 运行安装脚本

1. 进入项目目录
2. 右键点击 `setup_windows.bat`，选择"以管理员身份运行"
3. 等待依赖安装完成

### 2.3 启动服务

1. 双击 `start_server.bat`
2. 浏览器访问：http://localhost:5000

## 三、生产环境部署

### 方案一：使用Waitress服务器（推荐）

#### 优点：
- 专为Windows优化
- 性能稳定可靠
- 配置简单

#### 步骤：

1. 完成快速部署的1-2步

2. 修改 `start_server_production.bat` 设置密钥：
```batch
set SECRET_KEY=请修改为一个随机的长字符串
```

3. 运行生产服务器：
```cmd
start_server_production.bat
```

4. 服务将在8080端口启动

### 方案二：配置为Windows服务（推荐生产环境）

使用NSSM将应用配置为Windows服务，实现开机自启和自动恢复。

#### 3.1 下载NSSM

1. 访问：https://nssm.cc/download
2. 下载最新版本
3. 解压到 `C:\nssm\`

#### 3.2 创建服务

1. 以管理员身份打开CMD

2. 执行以下命令：
```cmd
cd C:\nssm\win64
nssm install PDFToolbox
```

3. 在弹出窗口配置：

**Application标签：**
- Path: `C:\pdf-toolbox\venv\Scripts\python.exe`
- Startup directory: `C:\pdf-toolbox`
- Arguments: `-c "from waitress import serve; from app import app; serve(app, host='0.0.0.0', port=8080, threads=4)"`

**Details标签：**
- Display name: PDF工具箱
- Description: 在线PDF处理工具
- Startup type: Automatic

**I/O标签：**
- Output: `C:\pdf-toolbox\logs\output.log`
- Error: `C:\pdf-toolbox\logs\error.log`

4. 创建日志目录：
```cmd
mkdir C:\pdf-toolbox\logs
```

5. 启动服务：
```cmd
nssm start PDFToolbox
```

#### 3.3 管理服务

```cmd
# 查看服务状态
nssm status PDFToolbox

# 停止服务
nssm stop PDFToolbox

# 重启服务
nssm restart PDFToolbox

# 删除服务
nssm remove PDFToolbox confirm
```

### 方案三：配置IIS反向代理

如果需要使用80/443端口或需要SSL证书，可以配置IIS反向代理。

#### 3.1 安装IIS组件

1. 打开"服务器管理器"
2. 添加角色和功能
3. 选择"Web服务器(IIS)"
4. 确保选中以下功能：
   - HTTP重定向
   - WebSocket协议

#### 3.2 安装URL Rewrite和ARR

1. 下载并安装URL Rewrite模块：
   https://www.iis.net/downloads/microsoft/url-rewrite

2. 下载并安装Application Request Routing (ARR)：
   https://www.iis.net/downloads/microsoft/application-request-routing

#### 3.3 配置ARR

1. 打开IIS管理器
2. 点击服务器名称
3. 双击"Application Request Routing Cache"
4. 右侧点击"Server Proxy Settings"
5. 勾选"Enable proxy"
6. 点击"应用"

#### 3.4 创建反向代理规则

1. 在IIS中创建新网站或选择默认网站
2. 双击"URL Rewrite"
3. 点击右侧"添加规则"
4. 选择"反向代理"

配置如下：
```
Inbound Rules:
  - 模式: (.*)
  - 重写URL: http://localhost:8080/{R:1}
```

或者手动编辑 web.config：
```xml
<?xml version="1.0" encoding="UTF-8"?>
<configuration>
    <system.webServer>
        <rewrite>
            <rules>
                <rule name="PDFToolbox" stopProcessing="true">
                    <match url="(.*)" />
                    <action type="Rewrite" url="http://localhost:8080/{R:1}" />
                </rule>
            </rules>
        </rewrite>
    </system.webServer>
</configuration>
```

#### 3.5 配置SSL证书（可选）

1. 获取SSL证书
2. 在IIS中导入证书
3. 为网站绑定HTTPS（443端口）
4. 添加HTTP到HTTPS的重定向规则

## 四、防火墙配置

### 4.1 添加防火墙规则

```cmd
# 允许8080端口（如果直接访问Python服务）
netsh advfirewall firewall add rule name="PDF Toolbox" dir=in action=allow protocol=TCP localport=8080

# 允许80端口（如果使用IIS）
netsh advfirewall firewall add rule name="HTTP" dir=in action=allow protocol=TCP localport=80

# 允许443端口（如果使用HTTPS）
netsh advfirewall firewall add rule name="HTTPS" dir=in action=allow protocol=TCP localport=443
```

### 4.2 限制访问IP（可选）

```cmd
# 只允许内网访问
netsh advfirewall firewall add rule name="PDF Toolbox Internal" dir=in action=allow protocol=TCP localport=8080 remoteip=192.168.0.0/16
```

## 五、性能优化

### 5.1 增加并发数

修改 `start_server_production.bat` 中的 threads 参数：
```python
serve(app, host='0.0.0.0', port=8080, threads=8)
```

### 5.2 调整文件大小限制

编辑 `config.py`：
```python
MAX_CONTENT_LENGTH = 200 * 1024 * 1024  # 200MB
```

### 5.3 配置自动清理

应用默认每1小时清理一次临时文件。如需修改，编辑 `app.py` 中的清理逻辑。

## 六、监控和日志

### 6.1 查看应用日志

如果配置为Windows服务，日志位置：
```
C:\pdf-toolbox\logs\output.log
C:\pdf-toolbox\logs\error.log
```

### 6.2 Windows事件查看器

1. 打开"事件查看器"
2. 查看"Windows日志" -> "应用程序"
3. 筛选来源：PDFToolbox

### 6.3 性能监控

使用Windows性能监视器监控：
- CPU使用率
- 内存使用率
- 磁盘I/O
- 网络流量

## 七、备份和恢复

### 7.1 备份项目

定期备份以下目录：
```
C:\pdf-toolbox\
```

但可以排除：
```
venv\              # 虚拟环境可重新创建
static\uploads\    # 临时文件
static\temp\       # 临时文件
__pycache__\       # Python缓存
```

### 7.2 恢复步骤

1. 恢复项目文件
2. 重新运行 `setup_windows.bat`
3. 重新配置Windows服务或IIS

## 八、安全加固

### 8.1 修改SECRET_KEY

**重要**：生产环境必须修改SECRET_KEY

编辑 `config.py` 或设置环境变量：
```cmd
setx SECRET_KEY "your-very-long-random-secret-key-here"
```

### 8.2 禁用调试模式

确保 `start_server_production.bat` 中设置：
```batch
set FLASK_ENV=production
```

### 8.3 限制文件类型

应用已限制文件类型，如需修改，编辑 `config.py`：
```python
ALLOWED_EXTENSIONS = {'pdf', 'png', 'jpg', 'jpeg'}
```

### 8.4 配置HTTPS

生产环境强烈建议使用HTTPS，通过IIS配置SSL证书。

### 8.5 定期更新

定期更新Python依赖包：
```cmd
cd C:\pdf-toolbox
venv\Scripts\activate
pip install --upgrade -r requirements.txt
```

## 九、故障排除

### 9.1 服务无法启动

1. 检查Python是否正确安装
2. 检查端口是否被占用
3. 查看错误日志
4. 验证虚拟环境是否完整

### 9.2 文件上传失败

1. 检查磁盘空间
2. 验证文件大小是否超限
3. 检查目录权限

### 9.3 处理速度慢

1. 增加worker/threads数量
2. 检查CPU和内存使用情况
3. 优化PDF文件大小

### 9.4 访问被拒绝

1. 检查防火墙规则
2. 验证端口是否正确
3. 确认服务是否运行

## 十、常用命令

```cmd
# 查看Python版本
python --version

# 查看已安装的包
pip list

# 更新pip
python -m pip install --upgrade pip

# 查看端口占用
netstat -ano | findstr :8080

# 结束进程
taskkill /PID <进程ID> /F

# 查看服务状态
sc query PDFToolbox

# 启动/停止服务
net start PDFToolbox
net stop PDFToolbox
```

## 十一、联系支持

如遇到问题，请：
1. 查看本文档的故障排除部分
2. 检查GitHub Issues
3. 提交新的Issue并附上错误日志
