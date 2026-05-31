"""
Output Formatter Module - Format diagnostic results for display
"""

import json
from typing import Dict, Any, List, Optional
from datetime import datetime


class Colors:
    """ANSI color codes for terminal output"""
    
    # Basic colors
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    
    # Styles
    BOLD = '\033[1m'
    DIM = '\033[2m'
    UNDERLINE = '\033[4m'
    
    # Reset
    RESET = '\033[0m'
    
    @classmethod
    def disable(cls):
        """Disable colors (for non-TTY output)"""
        cls.RED = ''
        cls.GREEN = ''
        cls.YELLOW = ''
        cls.BLUE = ''
        cls.MAGENTA = ''
        cls.CYAN = ''
        cls.WHITE = ''
        cls.BOLD = ''
        cls.DIM = ''
        cls.UNDERLINE = ''
        cls.RESET = ''


class OutputFormatter:
    """Format and display diagnostic results"""
    
    def __init__(self, use_colors: bool = True, output_format: str = "text"):
        """
        Initialize OutputFormatter
        
        Args:
            use_colors: Whether to use ANSI colors
            output_format: Output format (text, json)
        """
        self.use_colors = use_colors
        self.output_format = output_format
        
        if not use_colors:
            Colors.disable()
    
    def format_header(self, title: str) -> str:
        """Format section header"""
        if self.output_format == "json":
            return ""
        
        line = "═" * 50
        return f"\n{Colors.CYAN}{Colors.BOLD}{line}{Colors.RESET}\n" \
               f"{Colors.CYAN}{Colors.BOLD}  {title}{Colors.RESET}\n" \
               f"{Colors.CYAN}{Colors.BOLD}{line}{Colors.RESET}\n"
    
    def format_ping_result(self, result, show_details: bool = True) -> str:
        """
        Format ping test result
        
        Args:
            result: PingResult object
            show_details: Whether to show detailed statistics
            
        Returns:
            Formatted string
        """
        if self.output_format == "json":
            return self._to_json(result)
        
        lines = []
        
        # Host and status
        status_color = Colors.GREEN if result.success else Colors.RED
        status_text = "✓ REACHABLE" if result.success else "✗ UNREACHABLE"
        
        lines.append(f"\n{Colors.BOLD}Ping Results for {result.host}{Colors.RESET}")
        lines.append(f"Status: {status_color}{status_text}{Colors.RESET}")
        
        if show_details and result.success:
            lines.append(f"\n{Colors.DIM}Statistics:{Colors.RESET}")
            lines.append(f"  Packets: {result.packets_sent} sent, {result.packets_received} received")
            lines.append(f"  Packet Loss: {result.packet_loss:.1f}%")
            
            if result.avg_latency is not None:
                lines.append(f"\n{Colors.DIM}Latency:{Colors.RESET}")
                lines.append(f"  Min: {Colors.GREEN}{result.min_latency:.2f}ms{Colors.RESET}")
                lines.append(f"  Avg: {Colors.YELLOW}{result.avg_latency:.2f}ms{Colors.RESET}")
                lines.append(f"  Max: {Colors.RED}{result.max_latency:.2f}ms{Colors.RESET}")
        
        if result.error_message:
            lines.append(f"\n{Colors.RED}Error: {result.error_message}{Colors.RESET}")
        
        return "\n".join(lines)
    
    def format_dns_result(self, result) -> str:
        """
        Format DNS lookup result
        
        Args:
            result: DNSResult object
            
        Returns:
            Formatted string
        """
        if self.output_format == "json":
            return self._to_json(result)
        
        lines = []
        
        status_color = Colors.GREEN if result.success else Colors.RED
        
        lines.append(f"\n{Colors.BOLD}DNS Lookup: {result.domain}{Colors.RESET}")
        lines.append(f"Record Type: {Colors.CYAN}{result.record_type}{Colors.RESET}")
        lines.append(f"Query Time: {result.query_time_ms}ms")
        
        if result.success and result.records:
            lines.append(f"\n{Colors.DIM}Records:{Colors.RESET}")
            for record in result.records:
                lines.append(f"  {Colors.GREEN}→{Colors.RESET} {record}")
        elif not result.success:
            lines.append(f"\n{Colors.RED}Error: {result.error_message}{Colors.RESET}")
        
        return "\n".join(lines)
    
    def format_port_result(self, result) -> str:
        """
        Format port scan result
        
        Args:
            result: ScanResult object
            
        Returns:
            Formatted string
        """
        if self.output_format == "json":
            return self._to_json(result)
        
        lines = []
        
        lines.append(f"\n{Colors.BOLD}Port Scan: {result.host}{Colors.RESET}")
        lines.append(f"Ports Scanned: {result.ports_scanned}")
        lines.append(f"Scan Time: {result.scan_time_ms}ms")
        
        # Summary
        lines.append(f"\n{Colors.DIM}Summary:{Colors.RESET}")
        lines.append(f"  {Colors.GREEN}Open: {len(result.open_ports)}{Colors.RESET}")
        lines.append(f"  {Colors.RED}Closed: {len(result.closed_ports)}{Colors.RESET}")
        lines.append(f"  {Colors.YELLOW}Filtered: {len(result.filtered_ports)}{Colors.RESET}")
        
        # Open ports details
        if result.open_ports:
            lines.append(f"\n{Colors.DIM}Open Ports:{Colors.RESET}")
            for port_result in result.results:
                if port_result.state == "open":
                    service = port_result.service or "unknown"
                    lines.append(f"  {Colors.GREEN}●{Colors.RESET} {port_result.port}/tcp - {service}")
        
        return "\n".join(lines)
    
    def format_http_result(self, result) -> str:
        """
        Format HTTP test result
        
        Args:
            result: HTTPResult object
            
        Returns:
            Formatted string
        """
        if self.output_format == "json":
            return self._to_json(result)
        
        lines = []
        
        # Status color based on status code
        if result.status_code < 300:
            status_color = Colors.GREEN
        elif result.status_code < 400:
            status_color = Colors.YELLOW
        else:
            status_color = Colors.RED
        
        lines.append(f"\n{Colors.BOLD}HTTP Request: {result.url}{Colors.RESET}")
        lines.append(f"Method: {result.method}")
        lines.append(f"Status: {status_color}{result.status_code} {result.status_message}{Colors.RESET}")
        lines.append(f"Response Time: {result.response_time_ms}ms")
        lines.append(f"Response Size: {self._format_bytes(result.response_size_bytes)}")
        
        if result.headers:
            lines.append(f"\n{Colors.DIM}Headers:{Colors.RESET}")
            for key, value in list(result.headers.items())[:5]:
                lines.append(f"  {key}: {value}")
        
        if result.error_message:
            lines.append(f"\n{Colors.RED}Error: {result.error_message}{Colors.RESET}")
        
        return "\n".join(lines)
    
    def format_speed_result(self, result) -> str:
        """
        Format speed test result
        
        Args:
            result: SpeedResult object
            
        Returns:
            Formatted string
        """
        if self.output_format == "json":
            return self._to_json(result)
        
        lines = []
        
        lines.append(f"\n{Colors.BOLD}Speed Test Results{Colors.RESET}")
        lines.append(f"Test Server: {result.test_server}")
        lines.append(f"Test Duration: {result.test_time_seconds}s")
        
        # Download speed
        dl_color = self._get_speed_color(result.download_speed_mbps)
        lines.append(f"\n{Colors.DIM}Download:{Colors.RESET} {dl_color}{result.download_speed_mbps} Mbps{Colors.RESET}")
        
        # Upload speed
        ul_color = self._get_speed_color(result.upload_speed_mbps)
        lines.append(f"{Colors.DIM}Upload:{Colors.RESET}   {ul_color}{result.upload_speed_mbps} Mbps{Colors.RESET}")
        
        # Latency
        lat_color = self._get_latency_color(result.latency_ms)
        lines.append(f"{Colors.DIM}Latency:{Colors.RESET}  {lat_color}{result.latency_ms} ms{Colors.RESET}")
        
        # Jitter
        lines.append(f"{Colors.DIM}Jitter:{Colors.RESET}   {result.jitter_ms} ms")
        
        return "\n".join(lines)
    
    def format_full_report(self, results: Dict[str, Any]) -> str:
        """
        Format full diagnostic report
        
        Args:
            results: Dictionary of all test results
            
        Returns:
            Formatted report string
        """
        if self.output_format == "json":
            return self._to_json(results)
        
        lines = []
        
        lines.append(self.format_header("Network Diagnostic Report"))
        lines.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        if "ping" in results:
            lines.append(self.format_ping_result(results["ping"]))
        
        if "dns" in results:
            lines.append(self.format_dns_result(results["dns"]))
        
        if "ports" in results:
            lines.append(self.format_port_result(results["ports"]))
        
        if "http" in results:
            lines.append(self.format_http_result(results["http"]))
        
        if "speed" in results:
            lines.append(self.format_speed_result(results["speed"]))
        
        return "\n".join(lines)
    
    def _to_json(self, obj) -> str:
        """Convert object to JSON string"""
        if hasattr(obj, '__dict__'):
            data = obj.__dict__
        elif isinstance(obj, dict):
            data = obj
        else:
            data = str(obj)
        
        return json.dumps(data, indent=2, default=str)
    
    def _format_bytes(self, size: int) -> str:
        """Format bytes to human readable"""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size < 1024:
                return f"{size:.2f} {unit}"
            size /= 1024
        return f"{size:.2f} TB"
    
    def _get_speed_color(self, speed_mbps: float) -> str:
        """Get color based on speed"""
        if speed_mbps >= 50:
            return Colors.GREEN
        elif speed_mbps >= 20:
            return Colors.YELLOW
        else:
            return Colors.RED
    
    def _get_latency_color(self, latency_ms: float) -> str:
        """Get color based on latency"""
        if latency_ms < 50:
            return Colors.GREEN
        elif latency_ms < 100:
            return Colors.YELLOW
        else:
            return Colors.RED


def print_banner():
    """Print NetDiag-CLI banner"""
    banner = f"""
{Colors.CYAN}{Colors.BOLD}╔═══════════════════════════════════════════════════╗
║                                                   ║
║   {Colors.GREEN}NetDiag-CLI{Colors.CYAN} - Network Diagnostic Tool         ║
║                                                   ║
║   Version: 1.0.0                                  ║
║   A powerful network diagnostic CLI tool          ║
║                                                   ║
╚═══════════════════════════════════════════════════╝{Colors.RESET}
"""
    print(banner)
