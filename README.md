<p align="center">
  <a href="README.md">简体中文</a> | 
  <a href="README_EN.md">English</a> | 
  <a href="README_TW.md">繁體中文</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/version-1.0.0-blue.svg" alt="Version">
  <img src="https://img.shields.io/badge/python-3.8+-green.svg" alt="Python">
  <img src="https://img.shields.io/badge/license-MIT-orange.svg" alt="License">
  <img src="https://img.shields.io/badge/platform-cross--platform-lightgrey.svg" alt="Platform">
</p>

<h1 align="center">🌐 NetDiag-CLI</h1>

<p align="center">
  <strong>一款强大的网络诊断命令行工具</strong>
</p>

<p align="center">
  集成 Ping、DNS查询、端口扫描、HTTP测试、网速测试于一体的全能网络诊断利器
</p>

---

## 🎉 项目介绍

**NetDiag-CLI** 是一款功能强大、界面美观的网络诊断命令行工具。它将多种网络诊断功能集成于一体，帮助开发者、运维人员和网络工程师快速定位和解决网络问题。

### 💡 核心价值

- **🎯 一站式诊断**：无需安装多个工具，一个命令搞定所有网络诊断
- **⚡ 零依赖核心**：核心功能仅依赖Python标准库，开箱即用
- **🌈 彩色输出**：美观的终端彩色输出，结果一目了然
- **📊 JSON支持**：支持JSON格式输出，方便集成到自动化流程
- **🔧 跨平台**：支持 Windows、macOS、Linux 全平台

### ✨ 自研差异化亮点

| 特性 | 说明 |
|------|------|
| 🚀 **零外部依赖** | 核心功能仅使用Python标准库，无需安装额外包 |
| 🎨 **彩色TUI界面** | 精心设计的终端彩色输出，支持颜色开关 |
| 📦 **模块化设计** | 各功能模块独立，可单独使用也可组合调用 |
| 🔌 **灵活输出** | 支持文本和JSON两种输出格式 |
| 🛠️ **完整CLI** | 丰富的命令行参数，满足各种使用场景 |

---

## ✨ 核心特性

### 🔷 Ping 网络连通性测试

```bash
netdiag ping google.com
```

- ✅ 支持 Windows/Linux/macOS 跨平台
- ✅ 自定义发包数量和超时时间
- ✅ 详细的延迟统计（最小/最大/平均）
- ✅ 丢包率检测

### 🔷 DNS 域名解析查询

```bash
netdiag dns google.com -t A
netdiag dns 8.8.8.8 --reverse    # 反向解析
netdiag dns google.com --compare  # DNS服务器对比
```

- ✅ 支持 A、AAAA、MX、NS、CNAME、TXT、PTR 等记录类型
- ✅ 反向DNS查询
- ✅ 多DNS服务器响应时间对比

### 🔷 Port 端口扫描

```bash
netdiag port example.com              # 扫描常用端口
netdiag port example.com -p 80-443    # 扫描端口范围
netdiag port example.com --banner     # 抓取服务Banner
```

- ✅ TCP/UDP 端口扫描
- ✅ 常用端口快速扫描
- ✅ 自定义端口范围
- ✅ 服务Banner抓取

### 🔷 HTTP 接口测试

```bash
netdiag http https://example.com
netdiag http https://api.example.com -m POST
netdiag http https://example.com --headers-check  # 安全头检测
netdiag http https://example.com --ssl-check      # SSL证书检测
netdiag http https://example.com --benchmark 10   # 性能测试
```

- ✅ GET/POST/PUT/DELETE 等多种请求方法
- ✅ HTTP安全头检测
- ✅ SSL证书信息查看
- ✅ 请求性能基准测试

### 🔷 Speed 网速测试

```bash
netdiag speed           # 完整网速测试
netdiag speed --latency-only  # 仅测试延迟
```

- ✅ 下载/上传速度测试
- ✅ 网络延迟测试
- ✅ 抖动(Jitter)检测

### 🔷 Diag 全能诊断

```bash
netdiag diag example.com
```

一键执行完整的网络诊断，包括：
- Ping连通性测试
- DNS解析测试
- 常用端口扫描
- 网速测试

---

## 🚀 快速开始

### 📋 环境要求

- **Python**: 3.8 或更高版本
- **操作系统**: Windows / macOS / Linux

### 📦 安装方式

#### 方式一：通过 pip 安装（推荐）

```bash
pip install netdiag-cli
```

#### 方式二：从源码安装

```bash
git clone https://github.com/username/netdiag-cli.git
cd netdiag-cli
pip install -e .
```

### 🎮 快速使用

```bash
# 查看帮助
netdiag --help

# Ping测试
netdiag ping google.com

# DNS查询
netdiag dns google.com

# 端口扫描
netdiag port example.com

# HTTP测试
netdiag http https://google.com

# 网速测试
netdiag speed

# 完整诊断
netdiag diag example.com
```

---

## 📖 详细使用指南

### Ping 命令详解

```bash
netdiag ping <host> [options]

参数:
  host              目标主机名或IP地址

选项:
  -c, --count       发送的数据包数量（默认: 4）
  -t, --timeout     超时时间，单位秒（默认: 5）
```

**示例输出：**

```
╔═══════════════════════════════════════════════════╗
║   NetDiag-CLI - Network Diagnostic Tool           ║
╚═══════════════════════════════════════════════════╝

Ping Results for google.com
Status: ✓ REACHABLE

Statistics:
  Packets: 4 sent, 4 received
  Packet Loss: 0.0%

Latency:
  Min: 12.34ms
  Avg: 15.67ms
  Max: 23.45ms
```

### DNS 命令详解

```bash
netdiag dns <domain> [options]

参数:
  domain            要查询的域名

选项:
  -t, --type        记录类型: A, AAAA, MX, NS, CNAME, TXT, PTR（默认: A）
  --reverse         执行反向DNS查询
  --compare         比较多个DNS服务器的响应时间
```

### Port 命令详解

```bash
netdiag port <host> [options]

参数:
  host              目标主机

选项:
  -p, --ports       端口范围: 'common', 'all', 或 '80-443'
  --tcp             TCP扫描（默认）
  --udp             UDP扫描
  --banner          抓取服务Banner
  -t, --timeout     超时时间（默认: 1.0秒）
```

### HTTP 命令详解

```bash
netdiag http <url> [options]

参数:
  url               目标URL

选项:
  -m, --method      HTTP方法: GET, POST, HEAD, PUT, DELETE（默认: GET）
  -H, --header      请求头，格式: 'Key: Value'
  --headers-check   分析响应头安全性
  --ssl-check       检查SSL证书
  --benchmark N     执行N次请求进行性能测试
```

### Speed 命令详解

```bash
netdiag speed [options]

选项:
  --duration        测试持续时间，单位秒（默认: 5）
  --latency-only    仅测试延迟
```

### JSON 输出

所有命令都支持 `-j` 或 `--json` 参数输出JSON格式：

```bash
netdiag ping google.com --json
```

---

## 💡 设计思路与迭代规划

### 🏗️ 技术架构

```
netdiag-cli/
├── netdiag/
│   ├── __init__.py          # 包初始化
│   ├── cli.py               # CLI入口
│   ├── core/                # 核心功能模块
│   │   ├── ping.py          # Ping模块
│   │   ├── dns.py           # DNS模块
│   │   ├── port.py          # 端口扫描模块
│   │   ├── http.py          # HTTP测试模块
│   │   └── speed.py         # 网速测试模块
│   └── utils/               # 工具模块
│       └── formatter.py     # 输出格式化
├── tests/                   # 单元测试
├── setup.py                 # 安装配置
├── pyproject.toml           # 项目配置
└── requirements.txt         # 依赖列表
```

### 🎯 技术选型

| 选择 | 原因 |
|------|------|
| Python | 跨平台、丰富的标准库、易于维护 |
| argparse | 标准库、功能强大、兼容性好 |
| socket | 底层网络操作、无需外部依赖 |
| threading | 并发端口扫描、提升性能 |

### 📅 迭代规划

- **v1.1.0** - 增加 traceroute 路由追踪功能
- **v1.2.0** - 增加 whois 域名信息查询
- **v1.3.0** - 增加配置文件支持
- **v2.0.0** - 提供 Web API 接口

---

## 📦 打包与部署指南

### 构建发布包

```bash
# 安装构建工具
pip install build

# 构建包
python -m build

# 生成的文件在 dist/ 目录
```

### 使用 PyInstaller 打包可执行文件

```bash
# 安装 PyInstaller
pip install pyinstaller

# 打包为单个可执行文件
pyinstaller --onefile --name netdiag netdiag/cli.py

# 可执行文件在 dist/ 目录
```

---

## 🤝 贡献指南

我们欢迎所有形式的贡献！

### 如何贡献

1. Fork 本仓库
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'feat: 添加某个功能'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 创建 Pull Request

### 提交规范

使用 Angular 提交规范：

- `feat:` 新功能
- `fix:` 修复问题
- `docs:` 文档更新
- `refactor:` 代码重构
- `test:` 测试相关
- `chore:` 构建/工具相关

---

## 📄 开源协议说明

本项目采用 **MIT License** 开源协议。

这意味着您可以：
- ✅ 商业使用
- ✅ 修改代码
- ✅ 分发代码
- ✅ 私人使用

唯一要求是保留版权声明和许可证副本。

---

<p align="center">
  Made with ❤️ by NetDiag Team
</p>
