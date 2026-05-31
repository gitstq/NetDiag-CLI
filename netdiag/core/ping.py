"""
Ping Module - Network latency testing with ICMP echo requests
"""

import subprocess
import platform
import re
import time
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass


@dataclass
class PingResult:
    """Data class for ping result"""
    host: str
    packets_sent: int
    packets_received: int
    packet_loss: float
    min_latency: Optional[float]
    max_latency: Optional[float]
    avg_latency: Optional[float]
    success: bool
    error_message: Optional[str] = None


class PingTester:
    """Network ping testing utility"""
    
    def __init__(self, timeout: int = 5, count: int = 4):
        """
        Initialize PingTester
        
        Args:
            timeout: Timeout in seconds for each ping
            count: Number of ping packets to send
        """
        self.timeout = timeout
        self.count = count
        self._system = platform.system().lower()
    
    def ping(self, host: str, count: Optional[int] = None) -> PingResult:
        """
        Execute ping test to specified host
        
        Args:
            host: Target hostname or IP address
            count: Override default packet count
            
        Returns:
            PingResult object with test results
        """
        packet_count = count or self.count
        
        try:
            if self._system == "windows":
                cmd = ["ping", "-n", str(packet_count), "-w", str(self.timeout * 1000), host]
            else:
                cmd = ["ping", "-c", str(packet_count), "-W", str(self.timeout), host]
            
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=self.timeout * packet_count + 10
            )
            
            return self._parse_ping_output(host, result.stdout, result.returncode)
            
        except subprocess.TimeoutExpired:
            return PingResult(
                host=host,
                packets_sent=packet_count,
                packets_received=0,
                packet_loss=100.0,
                min_latency=None,
                max_latency=None,
                avg_latency=None,
                success=False,
                error_message="Ping timeout expired"
            )
        except Exception as e:
            return PingResult(
                host=host,
                packets_sent=packet_count,
                packets_received=0,
                packet_loss=100.0,
                min_latency=None,
                max_latency=None,
                avg_latency=None,
                success=False,
                error_message=str(e)
            )
    
    def _parse_ping_output(self, host: str, output: str, return_code: int) -> PingResult:
        """Parse ping command output"""
        
        if self._system == "windows":
            return self._parse_windows_ping(host, output, return_code)
        else:
            return self._parse_unix_ping(host, output, return_code)
    
    def _parse_unix_ping(self, host: str, output: str, return_code: int) -> PingResult:
        """Parse Unix/Linux ping output"""
        
        # Extract packet statistics
        packets_sent = 0
        packets_received = 0
        packet_loss = 100.0
        
        # Pattern for packet statistics
        packet_pattern = r'(\d+) packets transmitted, (\d+) (?:packets )?received'
        match = re.search(packet_pattern, output)
        if match:
            packets_sent = int(match.group(1))
            packets_received = int(match.group(2))
            if packets_sent > 0:
                packet_loss = ((packets_sent - packets_received) / packets_sent) * 100
        
        # Extract latency statistics
        min_latency = None
        max_latency = None
        avg_latency = None
        
        # Pattern for latency (rtt min/avg/max/mdev)
        latency_pattern = r'rtt min/avg/max/mdev = ([\d.]+)/([\d.]+)/([\d.]+)'
        match = re.search(latency_pattern, output)
        if match:
            min_latency = float(match.group(1))
            avg_latency = float(match.group(2))
            max_latency = float(match.group(3))
        
        success = packets_received > 0
        
        return PingResult(
            host=host,
            packets_sent=packets_sent,
            packets_received=packets_received,
            packet_loss=packet_loss,
            min_latency=min_latency,
            max_latency=max_latency,
            avg_latency=avg_latency,
            success=success
        )
    
    def _parse_windows_ping(self, host: str, output: str, return_code: int) -> PingResult:
        """Parse Windows ping output"""
        
        packets_sent = 0
        packets_received = 0
        packet_loss = 100.0
        
        # Pattern for packet statistics
        packet_pattern = r'Sent = (\d+), Received = (\d+), Lost = (\d+)'
        match = re.search(packet_pattern, output)
        if match:
            packets_sent = int(match.group(1))
            packets_received = int(match.group(2))
            if packets_sent > 0:
                packet_loss = (int(match.group(3)) / packets_sent) * 100
        
        # Extract latency statistics
        min_latency = None
        max_latency = None
        avg_latency = None
        
        # Pattern for latency
        latency_pattern = r'Minimum = (\d+)ms, Maximum = (\d+)ms, Average = (\d+)ms'
        match = re.search(latency_pattern, output)
        if match:
            min_latency = float(match.group(1))
            max_latency = float(match.group(2))
            avg_latency = float(match.group(3))
        
        success = packets_received > 0
        
        return PingResult(
            host=host,
            packets_sent=packets_sent,
            packets_received=packets_received,
            packet_loss=packet_loss,
            min_latency=min_latency,
            max_latency=max_latency,
            avg_latency=avg_latency,
            success=success
        )
    
    def multi_ping(self, hosts: List[str], count: Optional[int] = None) -> Dict[str, PingResult]:
        """
        Execute ping test to multiple hosts
        
        Args:
            hosts: List of target hosts
            count: Override default packet count
            
        Returns:
            Dictionary mapping host to PingResult
        """
        results = {}
        for host in hosts:
            results[host] = self.ping(host, count)
        return results


def quick_ping(host: str, count: int = 4) -> PingResult:
    """
    Quick ping utility function
    
    Args:
        host: Target hostname or IP address
        count: Number of ping packets
        
    Returns:
        PingResult object
    """
    tester = PingTester(count=count)
    return tester.ping(host)
