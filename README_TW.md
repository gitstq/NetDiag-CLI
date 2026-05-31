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
  <strong>一款強大的網路診斷命令列工具</strong>
</p>

<p align="center">
  整合 Ping、DNS查詢、埠號掃描、HTTP測試、網速測試於一身的全能網路診斷利器
</p>

---

## 🎉 專案介紹

**NetDiag-CLI** 是一款功能強大、介面美觀的網路診斷命令列工具。它將多種網路診斷功能整合於一體，幫助開發者、維運人員和網路工程師快速定位和解決網路問題。

### 💡 核心價值

- **🎯 一站式診斷**：無需安裝多個工具，一個命令搞定所有網路診斷
- **⚡ 零依賴核心**：核心功能僅依賴Python標準庫，開箱即用
- **🌈 彩色輸出**：美觀的終端彩色輸出，結果一目瞭然
- **📊 JSON支援**：支援JSON格式輸出，方便整合到自動化流程
- **🔧 跨平台**：支援 Windows、macOS、Linux 全平台

### ✨ 自研差異化亮點

| 特性 | 說明 |
|------|------|
| 🚀 **零外部依賴** | 核心功能僅使用Python標準庫，無需安裝額外套件 |
| 🎨 **彩色TUI介面** | 精心設計的終端彩色輸出，支援顏色開關 |
| 📦 **模組化設計** | 各功能模組獨立，可單獨使用也可組合呼叫 |
| 🔌 **靈活輸出** | 支援文字和JSON兩種輸出格式 |
| 🛠️ **完整CLI** | 豐富的命令列參數，滿足各種使用場景 |

---

## ✨ 核心特性

### 🔷 Ping 網路連通性測試

```bash
netdiag ping google.com
```

- ✅ 支援 Windows/Linux/macOS 跨平台
- ✅ 自訂發封包數量和逾時時間
- ✅ 詳細的延遲統計（最小/最大/平均）
- ✅ 封包遺失率檢測

### 🔷 DNS 網域名稱解析查詢

```bash
netdiag dns google.com -t A
netdiag dns 8.8.8.8 --reverse    # 反向解析
netdiag dns google.com --compare  # DNS伺服器對比
```

- ✅ 支援 A、AAAA、MX、NS、CNAME、TXT、PTR 等記錄類型
- ✅ 反向DNS查詢
- ✅ 多DNS伺服器響應時間對比

### 🔷 Port 埠號掃描

```bash
netdiag port example.com              # 掃描常用埠號
netdiag port example.com -p 80-443    # 掃描埠號範圍
netdiag port example.com --banner     # 抓取服務Banner
```

- ✅ TCP/UDP 埠號掃描
- ✅ 常用埠號快速掃描
- ✅ 自訂埠號範圍
- ✅ 服務Banner抓取

### 🔷 HTTP 介面測試

```bash
netdiag http https://example.com
netdiag http https://api.example.com -m POST
netdiag http https://example.com --headers-check  # 安全頭檢測
netdiag http https://example.com --ssl-check      # SSL憑證檢測
netdiag http https://example.com --benchmark 10   # 效能測試
```

- ✅ GET/POST/PUT/DELETE 等多種請求方法
- ✅ HTTP安全頭檢測
- ✅ SSL憑證資訊查看
- ✅ 請求效能基準測試

### 🔷 Speed 網速測試

```bash
netdiag speed           # 完整網速測試
netdiag speed --latency-only  # 僅測試延遲
```

- ✅ 下載/上傳速度測試
- ✅ 網路延遲測試
- ✅ 抖動(Jitter)檢測

### 🔷 Diag 全能診斷

```bash
netdiag diag example.com
```

一鍵執行完整的網路診斷，包括：
- Ping連通性測試
- DNS解析測試
- 常用埠號掃描
- 網速測試

---

## 🚀 快速開始

### 📋 環境要求

- **Python**: 3.8 或更高版本
- **作業系統**: Windows / macOS / Linux

### 📦 安裝方式

#### 方式一：透過 pip 安裝（推薦）

```bash
pip install netdiag-cli
```

#### 方式二：從原始碼安裝

```bash
git clone https://github.com/username/netdiag-cli.git
cd netdiag-cli
pip install -e .
```

### 🎮 快速使用

```bash
# 查看幫助
netdiag --help

# Ping測試
netdiag ping google.com

# DNS查詢
netdiag dns google.com

# 埠號掃描
netdiag port example.com

# HTTP測試
netdiag http https://google.com

# 網速測試
netdiag speed

# 完整診斷
netdiag diag example.com
```

---

## 📖 詳細使用指南

### Ping 命令詳解

```bash
netdiag ping <host> [options]

參數:
  host              目標主機名稱或IP位址

選項:
  -c, --count       發送的封包數量（預設: 4）
  -t, --timeout     逾時時間，單位秒（預設: 5）
```

**範例輸出：**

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

### DNS 命令詳解

```bash
netdiag dns <domain> [options]

參數:
  domain            要查詢的網域名稱

選項:
  -t, --type        記錄類型: A, AAAA, MX, NS, CNAME, TXT, PTR（預設: A）
  --reverse         執行反向DNS查詢
  --compare         比較多個DNS伺服器的響應時間
```

### Port 命令詳解

```bash
netdiag port <host> [options]

參數:
  host              目標主機

選項:
  -p, --ports       埠號範圍: 'common', 'all', 或 '80-443'
  --tcp             TCP掃描（預設）
  --udp             UDP掃描
  --banner          抓取服務Banner
  -t, --timeout     逾時時間（預設: 1.0秒）
```

### HTTP 命令詳解

```bash
netdiag http <url> [options]

參數:
  url               目標URL

選項:
  -m, --method      HTTP方法: GET, POST, HEAD, PUT, DELETE（預設: GET）
  -H, --header      請求標頭，格式: 'Key: Value'
  --headers-check   分析響應標頭安全性
  --ssl-check       檢查SSL憑證
  --benchmark N     執行N次請求進行效能測試
```

### Speed 命令詳解

```bash
netdiag speed [options]

選項:
  --duration        測試持續時間，單位秒（預設: 5）
  --latency-only    僅測試延遲
```

### JSON 輸出

所有命令都支援 `-j` 或 `--json` 參數輸出JSON格式：

```bash
netdiag ping google.com --json
```

---

## 💡 設計思路與迭代規劃

### 🏗️ 技術架構

```
netdiag-cli/
├── netdiag/
│   ├── __init__.py          # 套件初始化
│   ├── cli.py               # CLI入口
│   ├── core/                # 核心功能模組
│   │   ├── ping.py          # Ping模組
│   │   ├── dns.py           # DNS模組
│   │   ├── port.py          # 埠號掃描模組
│   │   ├── http.py          # HTTP測試模組
│   │   └── speed.py         # 網速測試模組
│   └── utils/               # 工具模組
│       └── formatter.py     # 輸出格式化
├── tests/                   # 單元測試
├── setup.py                 # 安裝配置
├── pyproject.toml           # 專案配置
└── requirements.txt         # 依賴列表
```

### 🎯 技術選型

| 選擇 | 原因 |
|------|------|
| Python | 跨平台、豐富的標準庫、易於維護 |
| argparse | 標準庫、功能強大、相容性好 |
| socket | 底層網路操作、無需外部依賴 |
| threading | 並發埠號掃描、提升效能 |

### 📅 迭代規劃

- **v1.1.0** - 增加 traceroute 路由追蹤功能
- **v1.2.0** - 增加 whois 網域名稱資訊查詢
- **v1.3.0** - 增加設定檔支援
- **v2.0.0** - 提供 Web API 介面

---

## 📦 打包與部署指南

### 建構發布套件

```bash
# 安裝建構工具
pip install build

# 建構套件
python -m build

# 生成的檔案在 dist/ 目錄
```

### 使用 PyInstaller 打包可執行檔

```bash
# 安裝 PyInstaller
pip install pyinstaller

# 打包為單一可執行檔
pyinstaller --onefile --name netdiag netdiag/cli.py

# 可執行檔在 dist/ 目錄
```

---

## 🤝 貢獻指南

我們歡迎所有形式的貢獻！

### 如何貢獻

1. Fork 本儲存庫
2. 建立功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交變更 (`git commit -m 'feat: 添加某個功能'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 建立 Pull Request

### 提交規範

使用 Angular 提交規範：

- `feat:` 新功能
- `fix:` 修復問題
- `docs:` 文檔更新
- `refactor:` 程式碼重構
- `test:` 測試相關
- `chore:` 建構/工具相關

---

## 📄 開源協議說明

本專案採用 **MIT License** 開源協議。

這意味著您可以：
- ✅ 商業使用
- ✅ 修改程式碼
- ✅ 分發程式碼
- ✅ 私人使用

唯一要求是保留版權聲明和許可證副本。

---

<p align="center">
  Made with ❤️ by NetDiag Team
</p>
