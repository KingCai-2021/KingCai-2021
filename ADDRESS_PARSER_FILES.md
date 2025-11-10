# 地址解析工具 - 文件清单

## 📁 核心文件

### 应用程序
- **`address_parser_app.py`** - Streamlit主应用程序
  - Web界面
  - 文件上传处理
  - 批量解析协调
  - 结果展示和导出

- **`address_parser.py`** - 地址解析核心模块
  - AddressParser 类
  - AddressParseResult 数据类
  - 地址解析逻辑
  - 缓存管理

## 🚀 启动脚本

- **`start_address_parser.bat`** - Windows启动脚本
  - 自动检查Python环境
  - 创建/激活虚拟环境
  - 安装依赖
  - 启动Streamlit应用

- **`start_address_parser.sh`** - Linux/Mac启动脚本
  - 与Windows脚本功能相同
  - Unix兼容

## 🧪 测试文件

- **`test_address_parser.py`** - 单元测试脚本
  - 测试各种地址格式
  - 性能测试
  - 准确度验证

- **`test_addresses.csv`** - CSV格式测试数据
  - 40+条测试地址
  - 覆盖各种格式

- **`test_addresses.txt`** - TXT格式测试数据
  - 与CSV相同内容
  - 纯文本格式

- **`test_addresses.xlsx`** - Excel格式测试数据
  - 与CSV相同内容
  - Excel工作簿格式

## 📚 文档

- **`ADDRESS_PARSER_README.md`** - 完整功能文档
  - 功能特性详解
  - 技术架构说明
  - 性能指标
  - API文档

- **`ADDRESS_PARSER_QUICKSTART.md`** - 快速上手指南
  - 5分钟快速开始
  - 基本操作指南
  - 常见问题

- **`地址解析使用指南.md`** - 详细使用指南
  - 完整功能说明
  - 最佳实践
  - 故障排除
  - 高级配置

- **`ADDRESS_PARSER_FILES.md`** - 本文档
  - 文件清单
  - 结构说明

## 🔧 配置文件

- **`requirements.txt`** - Python依赖包清单（已更新）
  - 新增 streamlit>=1.28.0
  - 新增 pandas>=2.0.0
  - 新增 openpyxl>=3.1.0
  - 新增 cpca>=0.5.0

- **`.gitignore`** - Git忽略规则（已更新）
  - 新增 .streamlit/
  - 新增 venv_test/

## 📝 其他更新

- **`README.md`** - 主README（已更新）
  - 新增地址解析工具介绍
  - 新增快速启动说明

## 📊 文件结构

```
/home/engine/project/
├── address_parser_app.py          # Streamlit应用主程序
├── address_parser.py              # 地址解析核心模块
├── start_address_parser.bat       # Windows启动脚本
├── start_address_parser.sh        # Linux/Mac启动脚本
├── test_address_parser.py         # 测试脚本
├── test_addresses.csv             # CSV测试数据
├── test_addresses.txt             # TXT测试数据
├── test_addresses.xlsx            # Excel测试数据
├── ADDRESS_PARSER_README.md       # 完整文档
├── ADDRESS_PARSER_QUICKSTART.md   # 快速开始
├── 地址解析使用指南.md            # 详细指南
├── ADDRESS_PARSER_FILES.md        # 文件清单（本文档）
├── README.md                      # 主README（已更新）
├── requirements.txt               # 依赖包清单（已更新）
└── .gitignore                     # Git忽略规则（已更新）
```

## 🔢 统计

| 类型 | 数量 |
|-----|------|
| 核心代码文件 | 2 |
| 启动脚本 | 2 |
| 测试文件 | 4 |
| 文档文件 | 4 |
| 配置文件更新 | 2 |
| **总计** | **14** |

## 💻 代码统计

| 文件 | 行数 | 说明 |
|-----|------|------|
| address_parser_app.py | ~300 | Streamlit UI和业务逻辑 |
| address_parser.py | ~200 | 地址解析核心算法 |
| test_address_parser.py | ~100 | 单元测试 |
| **代码总计** | **~600** | 不含注释和空行 |

## 🌟 主要依赖

| 包名 | 版本 | 用途 |
|-----|------|------|
| streamlit | ≥1.28.0 | Web界面框架 |
| pandas | ≥2.0.0 | 数据处理 |
| openpyxl | ≥3.1.0 | Excel文件支持 |
| cpca | ≥0.5.0 | 中国地址解析 |

## 📋 功能模块

### 1. UI模块 (address_parser_app.py)
- 文件上传处理
- 文本输入处理
- 进度显示
- 结果展示
- 文件导出
- 配置管理

### 2. 解析模块 (address_parser.py)
- 地址清洗
- 地址解析
- 结果标准化
- 缓存管理
- 错误处理

### 3. 测试模块 (test_address_parser.py)
- 单元测试
- 性能测试
- 准确度验证

## 🎯 技术特点

1. **模块化设计** - 核心逻辑与UI分离
2. **高性能** - 多线程并发处理
3. **智能缓存** - LRU缓存 + 内存缓存
4. **用户友好** - 现代化UI设计
5. **文档完善** - 多层次文档支持

## 🔄 版本信息

- **版本**: 1.0.0
- **创建日期**: 2024
- **Python要求**: ≥3.8
- **平台支持**: Windows, Linux, Mac

---

**项目完整性**: ✅ 所有核心功能已实现  
**文档完整性**: ✅ 文档齐全  
**测试覆盖**: ✅ 包含测试数据和测试脚本
