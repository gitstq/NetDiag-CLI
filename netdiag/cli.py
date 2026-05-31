#!/usr/bin/env python3
"""
NetDiag-CLI - Main CLI Entry Point
A powerful network diagnostic command-line tool
"""

import argparse
import sys
import json
from typing import Optional, List

from netdiag import __version__
from netdiag.core.ping import PingTester, quick_ping
from netdiag.core.dns import DNSLookup, quick_lookup
from netdiag.core.port import PortScanner, quick_scan
from netdiag.core.http import HTTPTester, quick_get
from netdiag.core.speed import SpeedTester, quick_speed_test
from netdiag.utils.formatter import OutputFormatter, print_banner, Colors


def create_parser() -> argparse.ArgumentParser:
    """Create argument parser"""
    parser = argparse.ArgumentParser(
        prog="netdiag",
        description="NetDiag-CLI - A powerful network diagnostic tool",
        epilog="Example: netdiag ping google.com"
    )
    
    parser.add_argument(
        "-v", "--version",
        action="version",
        version=f"%(prog)s {__version__}"
    )
    
    parser.add_argument(
        "-j", "--json",
        action="store_true",
        help="Output results in JSON format"
    )
    
    parser.add_argument(
        "--no-color",
        action="store_true",
        help="Disable colored output"
    )
    
    # Subcommands
    subparsers = parser.add_subparsers(
        dest="command",
        title="Commands",
        description="Available diagnostic commands"
    )
    
    # Ping command
    ping_parser = subparsers.add_parser(
        "ping",
        help="Test network connectivity with ICMP echo"
    )
    ping_parser.add_argument("host", help="Target hostname or IP address")
    ping_parser.add_argument("-c", "--count", type=int, default=4,
                            help="Number of ping packets (default: 4)")
    ping_parser.add_argument("-t", "--timeout", type=int, default=5,
                            help="Timeout in seconds (default: 5)")
    
    # DNS command
    dns_parser = subparsers.add_parser(
        "dns",
        help="Perform DNS lookup"
    )
    dns_parser.add_argument("domain", help="Domain name to lookup")
    dns_parser.add_argument("-t", "--type", default="A",
                           choices=["A", "AAAA", "MX", "NS", "CNAME", "TXT", "PTR"],
                           help="DNS record type (default: A)")
    dns_parser.add_argument("--reverse", action="store_true",
                           help="Perform reverse DNS lookup")
    dns_parser.add_argument("--compare", action="store_true",
                           help="Compare DNS servers response times")
    
    # Port scan command
    port_parser = subparsers.add_parser(
        "port",
        help="Scan ports on a host"
    )
    port_parser.add_argument("host", help="Target hostname or IP address")
    port_parser.add_argument("-p", "--ports", type=str, default="common",
                            help="Ports to scan: 'common', 'all', or range (e.g., 80-443)")
    port_parser.add_argument("--tcp", action="store_true", default=True,
                            help="TCP scan (default)")
    port_parser.add_argument("--udp", action="store_true",
                            help="UDP scan")
    port_parser.add_argument("--banner", action="store_true",
                            help="Grab service banners")
    port_parser.add_argument("-t", "--timeout", type=float, default=1.0,
                            help="Socket timeout in seconds (default: 1.0)")
    
    # HTTP command
    http_parser = subparsers.add_parser(
        "http",
        help="Test HTTP/HTTPS endpoints"
    )
    http_parser.add_argument("url", help="Target URL")
    http_parser.add_argument("-m", "--method", default="GET",
                            choices=["GET", "POST", "HEAD", "PUT", "DELETE"],
                            help="HTTP method (default: GET)")
    http_parser.add_argument("-H", "--header", action="append",
                            help="Request headers (format: 'Key: Value')")
    http_parser.add_argument("--headers-check", action="store_true",
                            help="Analyze response headers")
    http_parser.add_argument("--ssl-check", action="store_true",
                            help="Check SSL certificate")
    http_parser.add_argument("--benchmark", type=int,
                            help="Benchmark with N requests")
    
    # Speed test command
    speed_parser = subparsers.add_parser(
        "speed",
        help="Test network speed"
    )
    speed_parser.add_argument("--duration", type=int, default=5,
                             help="Test duration in seconds (default: 5)")
    speed_parser.add_argument("--latency-only", action="store_true",
                             help="Only test latency")
    
    # Full diagnostic command
    diag_parser = subparsers.add_parser(
        "diag",
        help="Run full network diagnostic"
    )
    diag_parser.add_argument("host", help="Target hostname or IP address")
    diag_parser.add_argument("--skip-speed", action="store_true",
                            help="Skip speed test")
    
    return parser


def cmd_ping(args, formatter: OutputFormatter) -> int:
    """Execute ping command"""
    tester = PingTester(timeout=args.timeout, count=args.count)
    result = tester.ping(args.host)
    print(formatter.format_ping_result(result))
    return 0 if result.success else 1


def cmd_dns(args, formatter: OutputFormatter) -> int:
    """Execute DNS command"""
    lookup = DNSLookup()
    
    if args.reverse:
        result = lookup.reverse_lookup(args.domain)
    elif args.compare:
        results = lookup.compare_dns_servers(args.domain)
        print(formatter.format_header("DNS Server Comparison"))
        for server, info in results.items():
            status = "✓" if info.success else "✗"
            print(f"  {status} {server}: {info.response_time_ms}ms")
        return 0
    else:
        result = lookup.lookup(args.domain, args.type)
    
    print(formatter.format_dns_result(result))
    return 0 if result.success else 1


def cmd_port(args, formatter: OutputFormatter) -> int:
    """Execute port scan command"""
    scanner = PortScanner(timeout=args.timeout)
    
    # Determine ports to scan
    if args.ports == "common":
        result = scanner.scan_common_ports(args.host)
    elif args.ports == "all":
        result = scanner.scan_port_range(args.host, 1, 65535)
    elif "-" in args.ports:
        start, end = map(int, args.ports.split("-"))
        result = scanner.scan_port_range(args.host, start, end)
    else:
        ports = [int(p) for p in args.ports.split(",")]
        result = scanner.scan_ports(args.host, ports)
    
    print(formatter.format_port_result(result))
    return 0 if result.open_ports else 1


def cmd_http(args, formatter: OutputFormatter) -> int:
    """Execute HTTP command"""
    tester = HTTPTester()
    
    # Parse headers
    headers = {}
    if args.header:
        for h in args.header:
            key, value = h.split(":", 1)
            headers[key.strip()] = value.strip()
    
    if args.benchmark:
        print(formatter.format_header("HTTP Benchmark"))
        stats = tester.benchmark(args.url, args.benchmark)
        print(f"  Min: {stats['min_ms']}ms")
        print(f"  Max: {stats['max_ms']}ms")
        print(f"  Avg: {stats['avg_ms']}ms")
        print(f"  Success Rate: {stats['success_rate']}%")
        return 0
    
    if args.headers_check:
        print(formatter.format_header("HTTP Headers Analysis"))
        headers_info = tester.check_headers(args.url)
        print(f"  Server: {headers_info.server or 'Unknown'}")
        print(f"  Content-Type: {headers_info.content_type or 'Unknown'}")
        print(f"\n  Security Headers:")
        for header, present in headers_info.security_headers.items():
            status = f"{Colors.GREEN}✓{Colors.RESET}" if present else f"{Colors.RED}✗{Colors.RESET}"
            print(f"    {status} {header}")
        return 0
    
    if args.ssl_check:
        print(formatter.format_header("SSL Certificate"))
        ssl_info = tester.check_ssl(args.url)
        if ssl_info:
            print(f"  Subject: {ssl_info.subject}")
            print(f"  Issuer: {ssl_info.issuer}")
            print(f"  Valid From: {ssl_info.valid_from}")
            print(f"  Valid To: {ssl_info.valid_to}")
            print(f"  Days Remaining: {ssl_info.days_remaining}")
            print(f"  Valid: {Colors.GREEN}Yes{Colors.RESET}" if ssl_info.is_valid else f"  Valid: {Colors.RED}No{Colors.RESET}")
        else:
            print("  SSL check not available or not HTTPS")
        return 0
    
    result = tester.request(args.url, args.method, headers)
    print(formatter.format_http_result(result))
    return 0 if result.success else 1


def cmd_speed(args, formatter: OutputFormatter) -> int:
    """Execute speed test command"""
    tester = SpeedTester()
    
    if args.latency_only:
        print(formatter.format_header("Latency Test"))
        result = tester.test_latency("speed.cloudflare.com", 443)
        print(f"  Target: {result.target}")
        print(f"  Min: {result.min_ms}ms")
        print(f"  Max: {result.max_ms}ms")
        print(f"  Avg: {result.avg_ms}ms")
        print(f"  Jitter: {result.jitter_ms}ms")
        return 0 if result.success else 1
    
    print(formatter.format_header("Speed Test"))
    print(f"{Colors.YELLOW}Running speed test (this may take a moment)...{Colors.RESET}\n")
    
    result = tester.full_test(duration=args.duration)
    print(formatter.format_speed_result(result))
    return 0


def cmd_diag(args, formatter: OutputFormatter) -> int:
    """Execute full diagnostic"""
    results = {}
    
    print(formatter.format_header(f"Full Network Diagnostic: {args.host}"))
    
    # Ping test
    print(f"\n{Colors.CYAN}[1/4] Running ping test...{Colors.RESET}")
    ping_tester = PingTester()
    results["ping"] = ping_tester.ping(args.host)
    print(formatter.format_ping_result(results["ping"], show_details=False))
    
    # DNS lookup
    print(f"\n{Colors.CYAN}[2/4] Running DNS lookup...{Colors.RESET}")
    dns_lookup = DNSLookup()
    results["dns"] = dns_lookup.lookup(args.host)
    print(formatter.format_dns_result(results["dns"]))
    
    # Port scan (common ports only)
    print(f"\n{Colors.CYAN}[3/4] Scanning common ports...{Colors.RESET}")
    port_scanner = PortScanner()
    results["ports"] = port_scanner.scan_common_ports(args.host)
    print(f"  Open ports: {len(results['ports'].open_ports)}")
    if results["ports"].open_ports:
        for port in results["ports"].open_ports[:10]:
            print(f"    - {port}")
    
    # Speed test (optional)
    if not args.skip_speed:
        print(f"\n{Colors.CYAN}[4/4] Running speed test...{Colors.RESET}")
        speed_tester = SpeedTester()
        results["speed"] = speed_tester.full_test(duration=3)
        print(formatter.format_speed_result(results["speed"]))
    
    # Summary
    print(formatter.format_header("Summary"))
    ping_status = f"{Colors.GREEN}✓{Colors.RESET}" if results["ping"].success else f"{Colors.RED}✗{Colors.RESET}"
    dns_status = f"{Colors.GREEN}✓{Colors.RESET}" if results["dns"].success else f"{Colors.RED}✗{Colors.RESET}"
    ports_status = f"{Colors.GREEN}{len(results['ports'].open_ports)} open{Colors.RESET}" if results["ports"].open_ports else f"{Colors.YELLOW}No open ports{Colors.RESET}"
    
    print(f"  Ping: {ping_status}")
    print(f"  DNS:  {dns_status}")
    print(f"  Ports: {ports_status}")
    
    if "speed" in results:
        print(f"  Speed: {results['speed'].download_speed_mbps} Mbps ↓ / {results['speed'].upload_speed_mbps} Mbps ↑")
    
    return 0


def main() -> int:
    """Main entry point"""
    parser = create_parser()
    args = parser.parse_args()
    
    # Determine output format
    output_format = "json" if args.json else "text"
    use_colors = not args.no_color
    
    formatter = OutputFormatter(use_colors=use_colors, output_format=output_format)
    
    # Show banner for interactive commands
    if args.command and not args.json:
        print_banner()
    
    # Route to appropriate command handler
    if args.command == "ping":
        return cmd_ping(args, formatter)
    elif args.command == "dns":
        return cmd_dns(args, formatter)
    elif args.command == "port":
        return cmd_port(args, formatter)
    elif args.command == "http":
        return cmd_http(args, formatter)
    elif args.command == "speed":
        return cmd_speed(args, formatter)
    elif args.command == "diag":
        return cmd_diag(args, formatter)
    else:
        parser.print_help()
        return 0


if __name__ == "__main__":
    sys.exit(main())
