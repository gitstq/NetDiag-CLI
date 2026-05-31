"""
Network Speed Module - Network speed testing utilities
"""

import time
import socket
import threading
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
from concurrent.futures import ThreadPoolExecutor


@dataclass
class SpeedResult:
    """Data class for speed test result"""
    download_speed_mbps: float
    upload_speed_mbps: float
    latency_ms: float
    jitter_ms: float
    packet_loss_percent: float
    test_server: str
    test_time_seconds: float


@dataclass
class LatencyResult:
    """Data class for latency test result"""
    target: str
    min_ms: float
    max_ms: float
    avg_ms: float
    jitter_ms: float
    samples: int
    success: bool


class SpeedTester:
    """Network speed testing utility"""
    
    # Default test servers (simple HTTP endpoints for speed testing)
    DEFAULT_SERVERS = [
        ("speed.cloudflare.com", 443),
        ("speedtest.net", 80),
    ]
    
    def __init__(self, timeout: int = 10):
        """
        Initialize SpeedTester
        
        Args:
            timeout: Connection timeout in seconds
        """
        self.timeout = timeout
    
    def test_latency(self, host: str, port: int = 80,
                     samples: int = 10) -> LatencyResult:
        """
        Test network latency to a host
        
        Args:
            host: Target host
            port: Target port
            samples: Number of latency samples to collect
            
        Returns:
            LatencyResult object
        """
        latencies = []
        
        for _ in range(samples):
            try:
                start_time = time.time()
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(self.timeout)
                sock.connect((host, port))
                sock.close()
                latency = (time.time() - start_time) * 1000
                latencies.append(latency)
            except Exception:
                pass
        
        if not latencies:
            return LatencyResult(
                target=f"{host}:{port}",
                min_ms=0,
                max_ms=0,
                avg_ms=0,
                jitter_ms=0,
                samples=samples,
                success=False
            )
        
        # Calculate statistics
        min_latency = min(latencies)
        max_latency = max(latencies)
        avg_latency = sum(latencies) / len(latencies)
        
        # Calculate jitter (variation in latency)
        if len(latencies) > 1:
            diffs = [abs(latencies[i] - latencies[i-1]) 
                    for i in range(1, len(latencies))]
            jitter = sum(diffs) / len(diffs)
        else:
            jitter = 0
        
        return LatencyResult(
            target=f"{host}:{port}",
            min_ms=round(min_latency, 2),
            max_ms=round(max_latency, 2),
            avg_ms=round(avg_latency, 2),
            jitter_ms=round(jitter, 2),
            samples=len(latencies),
            success=True
        )
    
    def test_download_speed(self, url: str = None,
                            duration_seconds: int = 5) -> float:
        """
        Test download speed
        
        Args:
            url: Test URL (uses default if not provided)
            duration_seconds: Test duration in seconds
            
        Returns:
            Download speed in Mbps
        """
        if url is None:
            url = "https://speed.cloudflare.com/__down?bytes=10000000"
        
        total_bytes = 0
        start_time = time.time()
        
        try:
            import urllib.request
            
            while time.time() - start_time < duration_seconds:
                try:
                    response = urllib.request.urlopen(url, timeout=self.timeout)
                    chunk = response.read(8192)
                    while chunk and time.time() - start_time < duration_seconds:
                        total_bytes += len(chunk)
                        chunk = response.read(8192)
                except Exception:
                    break
        
        except Exception:
            pass
        
        elapsed_time = time.time() - start_time
        if elapsed_time == 0:
            return 0
        
        # Calculate speed in Mbps
        speed_mbps = (total_bytes * 8) / (elapsed_time * 1000000)
        return round(speed_mbps, 2)
    
    def test_upload_speed(self, url: str = None,
                         duration_seconds: int = 5) -> float:
        """
        Test upload speed
        
        Args:
            url: Test URL (uses default if not provided)
            duration_seconds: Test duration in seconds
            
        Returns:
            Upload speed in Mbps
        """
        if url is None:
            url = "https://speed.cloudflare.com/__up"
        
        total_bytes = 0
        start_time = time.time()
        
        # Generate random data for upload
        data = b'X' * 100000  # 100KB chunks
        
        try:
            import urllib.request
            
            while time.time() - start_time < duration_seconds:
                try:
                    req = urllib.request.Request(
                        url,
                        data=data,
                        method='POST'
                    )
                    response = urllib.request.urlopen(req, timeout=self.timeout)
                    total_bytes += len(data)
                except Exception:
                    break
        
        except Exception:
            pass
        
        elapsed_time = time.time() - start_time
        if elapsed_time == 0:
            return 0
        
        # Calculate speed in Mbps
        speed_mbps = (total_bytes * 8) / (elapsed_time * 1000000)
        return round(speed_mbps, 2)
    
    def full_test(self, host: str = "speed.cloudflare.com",
                  port: int = 443, duration: int = 5) -> SpeedResult:
        """
        Perform full speed test
        
        Args:
            host: Test server host
            port: Test server port
            duration: Duration for speed tests in seconds
            
        Returns:
            SpeedResult object with all metrics
        """
        start_time = time.time()
        
        # Test latency
        latency_result = self.test_latency(host, port)
        
        # Test download speed
        download_speed = self.test_download_speed(duration_seconds=duration)
        
        # Test upload speed
        upload_speed = self.test_upload_speed(duration_seconds=duration)
        
        total_time = time.time() - start_time
        
        return SpeedResult(
            download_speed_mbps=download_speed,
            upload_speed_mbps=upload_speed,
            latency_ms=latency_result.avg_ms,
            jitter_ms=latency_result.jitter_ms,
            packet_loss_percent=0 if latency_result.success else 100,
            test_server=f"{host}:{port}",
            test_time_seconds=round(total_time, 2)
        )


class BandwidthMonitor:
    """Real-time bandwidth monitoring"""
    
    def __init__(self, interval: float = 1.0):
        """
        Initialize BandwidthMonitor
        
        Args:
            interval: Monitoring interval in seconds
        """
        self.interval = interval
        self._running = False
        self._stats = {
            "bytes_sent": 0,
            "bytes_received": 0,
            "start_time": None
        }
    
    def start(self):
        """Start monitoring"""
        self._running = True
        self._stats["start_time"] = time.time()
    
    def stop(self):
        """Stop monitoring"""
        self._running = False
    
    def update_sent(self, bytes_count: int):
        """Update bytes sent counter"""
        self._stats["bytes_sent"] += bytes_count
    
    def update_received(self, bytes_count: int):
        """Update bytes received counter"""
        self._stats["bytes_received"] += bytes_count
    
    def get_stats(self) -> Dict:
        """Get current statistics"""
        elapsed = time.time() - self._stats["start_time"] if self._stats["start_time"] else 0
        
        if elapsed == 0:
            return {
                "upload_mbps": 0,
                "download_mbps": 0,
                "total_sent_mb": 0,
                "total_received_mb": 0,
                "elapsed_seconds": 0
            }
        
        return {
            "upload_mbps": round((self._stats["bytes_sent"] * 8) / (elapsed * 1000000), 2),
            "download_mbps": round((self._stats["bytes_received"] * 8) / (elapsed * 1000000), 2),
            "total_sent_mb": round(self._stats["bytes_sent"] / 1000000, 2),
            "total_received_mb": round(self._stats["bytes_received"] / 1000000, 2),
            "elapsed_seconds": round(elapsed, 2)
        }


def quick_speed_test() -> SpeedResult:
    """
    Quick speed test utility function
    
    Returns:
        SpeedResult object
    """
    tester = SpeedTester()
    return tester.full_test()
