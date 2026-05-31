"""
Port Scanner Module - TCP/UDP port scanning utilities
"""

import socket
import threading
import time
from typing import Dict, List, Optional, Set, Tuple
from dataclasses import dataclass
from concurrent.futures import ThreadPoolExecutor, as_completed


@dataclass
class PortResult:
    """Data class for port scan result"""
    host: str
    port: int
    protocol: str
    state: str  # 'open', 'closed', 'filtered'
    service: Optional[str] = None
    banner: Optional[str] = None


@dataclass
class ScanResult:
    """Data class for complete scan result"""
    host: str
    ports_scanned: int
    open_ports: List[int]
    closed_ports: List[int]
    filtered_ports: List[int]
    scan_time_ms: float
    results: List[PortResult]


# Common ports and their services
COMMON_PORTS = {
    20: "FTP Data",
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    445: "SMB",
    993: "IMAPS",
    995: "POP3S",
    1433: "MSSQL",
    1521: "Oracle",
    3306: "MySQL",
    3389: "RDP",
    5432: "PostgreSQL",
    5900: "VNC",
    6379: "Redis",
    8080: "HTTP-Proxy",
    8443: "HTTPS-Alt",
    27017: "MongoDB"
}


class PortScanner:
    """TCP/UDP port scanning utility"""
    
    def __init__(self, timeout: float = 1.0, max_threads: int = 100):
        """
        Initialize PortScanner
        
        Args:
            timeout: Socket timeout in seconds
            max_threads: Maximum concurrent threads for scanning
        """
        self.timeout = timeout
        self.max_threads = max_threads
    
    def scan_port(self, host: str, port: int, protocol: str = "tcp",
                  grab_banner: bool = False) -> PortResult:
        """
        Scan a single port
        
        Args:
            host: Target host
            port: Port number to scan
            protocol: Protocol (tcp/udp)
            grab_banner: Whether to grab service banner
            
        Returns:
            PortResult object
        """
        service = COMMON_PORTS.get(port, "unknown")
        banner = None
        
        if protocol.lower() == "tcp":
            result = self._scan_tcp_port(host, port, grab_banner)
            state, banner = result
        else:
            result = self._scan_udp_port(host, port)
            state = result
        
        return PortResult(
            host=host,
            port=port,
            protocol=protocol,
            state=state,
            service=service,
            banner=banner
        )
    
    def _scan_tcp_port(self, host: str, port: int, 
                       grab_banner: bool = False) -> Tuple[str, Optional[str]]:
        """Scan TCP port"""
        banner = None
        
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(self.timeout)
            
            result = sock.connect_ex((host, port))
            
            if result == 0:
                state = "open"
                
                if grab_banner:
                    try:
                        sock.sendall(b"HEAD / HTTP/1.0\r\n\r\n")
                        banner = sock.recv(1024).decode('utf-8', errors='ignore').strip()
                    except:
                        pass
            else:
                state = "closed"
            
            sock.close()
            return state, banner
            
        except socket.timeout:
            return "filtered", None
        except Exception:
            return "filtered", None
    
    def _scan_udp_port(self, host: str, port: int) -> str:
        """Scan UDP port"""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            sock.settimeout(self.timeout)
            
            sock.sendto(b"", (host, port))
            sock.recvfrom(1024)
            sock.close()
            return "open"
            
        except socket.timeout:
            return "filtered"
        except ConnectionRefusedError:
            return "closed"
        except Exception:
            return "filtered"
    
    def scan_ports(self, host: str, ports: List[int], 
                   protocol: str = "tcp",
                   grab_banner: bool = False) -> ScanResult:
        """
        Scan multiple ports
        
        Args:
            host: Target host
            ports: List of port numbers to scan
            protocol: Protocol (tcp/udp)
            grab_banner: Whether to grab service banners
            
        Returns:
            ScanResult object
        """
        start_time = time.time()
        results = []
        open_ports = []
        closed_ports = []
        filtered_ports = []
        
        with ThreadPoolExecutor(max_workers=self.max_threads) as executor:
            futures = {
                executor.submit(self.scan_port, host, port, protocol, grab_banner): port
                for port in ports
            }
            
            for future in as_completed(futures):
                result = future.result()
                results.append(result)
                
                if result.state == "open":
                    open_ports.append(result.port)
                elif result.state == "closed":
                    closed_ports.append(result.port)
                else:
                    filtered_ports.append(result.port)
        
        # Sort results by port number
        results.sort(key=lambda x: x.port)
        open_ports.sort()
        closed_ports.sort()
        filtered_ports.sort()
        
        scan_time = (time.time() - start_time) * 1000
        
        return ScanResult(
            host=host,
            ports_scanned=len(ports),
            open_ports=open_ports,
            closed_ports=closed_ports,
            filtered_ports=filtered_ports,
            scan_time_ms=round(scan_time, 2),
            results=results
        )
    
    def scan_common_ports(self, host: str, 
                          protocol: str = "tcp") -> ScanResult:
        """
        Scan common ports
        
        Args:
            host: Target host
            protocol: Protocol (tcp/udp)
            
        Returns:
            ScanResult object
        """
        return self.scan_ports(host, list(COMMON_PORTS.keys()), protocol)
    
    def scan_port_range(self, host: str, start_port: int, 
                        end_port: int, protocol: str = "tcp") -> ScanResult:
        """
        Scan a range of ports
        
        Args:
            host: Target host
            start_port: Starting port number
            end_port: Ending port number
            protocol: Protocol (tcp/udp)
            
        Returns:
            ScanResult object
        """
        ports = list(range(start_port, end_port + 1))
        return self.scan_ports(host, ports, protocol)


def quick_scan(host: str, ports: Optional[List[int]] = None) -> ScanResult:
    """
    Quick port scan utility function
    
    Args:
        host: Target host
        ports: List of ports to scan (defaults to common ports)
        
    Returns:
        ScanResult object
    """
    scanner = PortScanner()
    if ports is None:
        return scanner.scan_common_ports(host)
    return scanner.scan_ports(host, ports)
