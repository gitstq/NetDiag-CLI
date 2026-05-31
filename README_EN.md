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
  <strong>A Powerful Network Diagnostic Command-Line Tool</strong>
</p>

<p align="center">
  All-in-one network diagnostic toolkit with Ping, DNS lookup, Port scanning, HTTP testing, and Speed testing
</p>

---

## 🎉 Introduction

**NetDiag-CLI** is a powerful and beautifully designed network diagnostic command-line tool. It integrates multiple network diagnostic functions into one unified interface, helping developers, sysadmins, and network engineers quickly identify and resolve network issues.

### 💡 Core Value

- **🎯 All-in-One Solution**: No need to install multiple tools - one command handles all network diagnostics
- **⚡ Zero Dependencies**: Core functionality uses only Python standard library, works out of the box
- **🌈 Colorful Output**: Beautiful terminal color output for clear results at a glance
- **📊 JSON Support**: JSON format output for easy integration into automation workflows
- **🔧 Cross-Platform**: Supports Windows, macOS, and Linux

### ✨ Unique Features

| Feature | Description |
|---------|-------------|
| 🚀 **Zero External Dependencies** | Core functionality uses only Python standard library |
| 🎨 **Colorful TUI Interface** | Carefully designed terminal color output with toggle support |
| 📦 **Modular Design** | Independent modules that can be used separately or together |
| 🔌 **Flexible Output** | Supports both text and JSON output formats |
| 🛠️ **Complete CLI** | Rich command-line parameters for various use cases |

---

## ✨ Core Features

### 🔷 Ping - Network Connectivity Test

```bash
netdiag ping google.com
```

- ✅ Cross-platform support for Windows/Linux/macOS
- ✅ Customizable packet count and timeout
- ✅ Detailed latency statistics (min/max/avg)
- ✅ Packet loss detection

### 🔷 DNS - Domain Name Resolution

```bash
netdiag dns google.com -t A
netdiag dns 8.8.8.8 --reverse    # Reverse lookup
netdiag dns google.com --compare  # Compare DNS servers
```

- ✅ Supports A, AAAA, MX, NS, CNAME, TXT, PTR record types
- ✅ Reverse DNS lookup
- ✅ Multi-DNS server response time comparison

### 🔷 Port - Port Scanner

```bash
netdiag port example.com              # Scan common ports
netdiag port example.com -p 80-443    # Scan port range
netdiag port example.com --banner     # Grab service banners
```

- ✅ TCP/UDP port scanning
- ✅ Quick common port scan
- ✅ Custom port range
- ✅ Service banner grabbing

### 🔷 HTTP - API Testing

```bash
netdiag http https://example.com
netdiag http https://api.example.com -m POST
netdiag http https://example.com --headers-check  # Security headers
netdiag http https://example.com --ssl-check      # SSL certificate
netdiag http https://example.com --benchmark 10   # Performance test
```

- ✅ GET/POST/PUT/DELETE and more HTTP methods
- ✅ HTTP security headers detection
- ✅ SSL certificate information
- ✅ Request performance benchmarking

### 🔷 Speed - Network Speed Test

```bash
netdiag speed           # Full speed test
netdiag speed --latency-only  # Latency only
```

- ✅ Download/Upload speed test
- ✅ Network latency test
- ✅ Jitter detection

### 🔷 Diag - Full Diagnostic

```bash
netdiag diag example.com
```

One-click full network diagnostic including:
- Ping connectivity test
- DNS resolution test
- Common port scan
- Speed test

---

## 🚀 Quick Start

### 📋 Requirements

- **Python**: 3.8 or higher
- **OS**: Windows / macOS / Linux

### 📦 Installation

#### Option 1: Install via pip (Recommended)

```bash
pip install netdiag-cli
```

#### Option 2: Install from Source

```bash
git clone https://github.com/username/netdiag-cli.git
cd netdiag-cli
pip install -e .
```

### 🎮 Quick Usage

```bash
# Show help
netdiag --help

# Ping test
netdiag ping google.com

# DNS lookup
netdiag dns google.com

# Port scan
netdiag port example.com

# HTTP test
netdiag http https://google.com

# Speed test
netdiag speed

# Full diagnostic
netdiag diag example.com
```

---

## 📖 Detailed Usage Guide

### Ping Command

```bash
netdiag ping <host> [options]

Arguments:
  host              Target hostname or IP address

Options:
  -c, --count       Number of packets to send (default: 4)
  -t, --timeout     Timeout in seconds (default: 5)
```

**Sample Output:**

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

### DNS Command

```bash
netdiag dns <domain> [options]

Arguments:
  domain            Domain to query

Options:
  -t, --type        Record type: A, AAAA, MX, NS, CNAME, TXT, PTR (default: A)
  --reverse         Perform reverse DNS lookup
  --compare         Compare response times across DNS servers
```

### Port Command

```bash
netdiag port <host> [options]

Arguments:
  host              Target host

Options:
  -p, --ports       Port range: 'common', 'all', or '80-443'
  --tcp             TCP scan (default)
  --udp             UDP scan
  --banner          Grab service banners
  -t, --timeout     Timeout in seconds (default: 1.0)
```

### HTTP Command

```bash
netdiag http <url> [options]

Arguments:
  url               Target URL

Options:
  -m, --method      HTTP method: GET, POST, HEAD, PUT, DELETE (default: GET)
  -H, --header      Request header, format: 'Key: Value'
  --headers-check   Analyze response headers security
  --ssl-check       Check SSL certificate
  --benchmark N     Run N requests for performance testing
```

### Speed Command

```bash
netdiag speed [options]

Options:
  --duration        Test duration in seconds (default: 5)
  --latency-only    Test latency only
```

### JSON Output

All commands support `-j` or `--json` flag for JSON output:

```bash
netdiag ping google.com --json
```

---

## 💡 Design Philosophy & Roadmap

### 🏗️ Architecture

```
netdiag-cli/
├── netdiag/
│   ├── __init__.py          # Package init
│   ├── cli.py               # CLI entry point
│   ├── core/                # Core modules
│   │   ├── ping.py          # Ping module
│   │   ├── dns.py           # DNS module
│   │   ├── port.py          # Port scanner module
│   │   ├── http.py          # HTTP test module
│   │   └── speed.py         # Speed test module
│   └── utils/               # Utilities
│       └── formatter.py     # Output formatting
├── tests/                   # Unit tests
├── setup.py                 # Setup config
├── pyproject.toml           # Project config
└── requirements.txt         # Dependencies
```

### 🎯 Technology Choices

| Choice | Reason |
|--------|--------|
| Python | Cross-platform, rich standard library, easy to maintain |
| argparse | Standard library, powerful, good compatibility |
| socket | Low-level network operations, no external dependencies |
| threading | Concurrent port scanning, improved performance |

### 📅 Roadmap

- **v1.1.0** - Add traceroute functionality
- **v1.2.0** - Add whois domain information query
- **v1.3.0** - Add configuration file support
- **v2.0.0** - Provide Web API interface

---

## 📦 Build & Deployment

### Build Distribution Package

```bash
# Install build tools
pip install build

# Build package
python -m build

# Output files in dist/ directory
```

### Build Executable with PyInstaller

```bash
# Install PyInstaller
pip install pyinstaller

# Build single executable
pyinstaller --onefile --name netdiag netdiag/cli.py

# Executable in dist/ directory
```

---

## 🤝 Contributing

We welcome all forms of contributions!

### How to Contribute

1. Fork this repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'feat: add some feature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Create a Pull Request

### Commit Convention

Using Angular commit convention:

- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation update
- `refactor:` Code refactoring
- `test:` Test related
- `chore:` Build/tool related

---

## 📄 License

This project is licensed under the **MIT License**.

This means you can:
- ✅ Commercial use
- ✅ Modify the code
- ✅ Distribute the code
- ✅ Private use

The only requirement is to preserve the copyright notice and license copy.

---

<p align="center">
  Made with ❤️ by NetDiag Team
</p>
