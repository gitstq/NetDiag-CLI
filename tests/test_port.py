"""
Unit tests for Port Scanner module
"""

import pytest
from unittest.mock import patch, MagicMock
from netdiag.core.port import PortScanner, PortResult, ScanResult, quick_scan


class TestPortResult:
    """Tests for PortResult dataclass"""
    
    def test_port_result_creation(self):
        """Test PortResult creation"""
        result = PortResult(
            host="example.com",
            port=80,
            protocol="tcp",
            state="open",
            service="HTTP"
        )
        
        assert result.host == "example.com"
        assert result.port == 80
        assert result.state == "open"
        assert result.service == "HTTP"


class TestScanResult:
    """Tests for ScanResult dataclass"""
    
    def test_scan_result_creation(self):
        """Test ScanResult creation"""
        result = ScanResult(
            host="example.com",
            ports_scanned=10,
            open_ports=[80, 443],
            closed_ports=[22, 23],
            filtered_ports=[8080],
            scan_time_ms=500.0,
            results=[]
        )
        
        assert result.host == "example.com"
        assert result.ports_scanned == 10
        assert len(result.open_ports) == 2


class TestPortScanner:
    """Tests for PortScanner class"""
    
    def test_init(self):
        """Test PortScanner initialization"""
        scanner = PortScanner(timeout=2.0, max_threads=50)
        assert scanner.timeout == 2.0
        assert scanner.max_threads == 50
    
    def test_default_init(self):
        """Test PortScanner default initialization"""
        scanner = PortScanner()
        assert scanner.timeout == 1.0
        assert scanner.max_threads == 100
    
    @patch('netdiag.core.port.socket.socket')
    def test_scan_port_open(self, mock_socket_class):
        """Test scanning an open port"""
        mock_sock = MagicMock()
        mock_sock.connect_ex.return_value = 0
        mock_socket_class.return_value = mock_sock
        
        scanner = PortScanner()
        result = scanner.scan_port("example.com", 80)
        
        assert result.state == "open"
    
    @patch('netdiag.core.port.socket.socket')
    def test_scan_port_closed(self, mock_socket_class):
        """Test scanning a closed port"""
        mock_sock = MagicMock()
        mock_sock.connect_ex.return_value = 1
        mock_socket_class.return_value = mock_sock
        
        scanner = PortScanner()
        result = scanner.scan_port("example.com", 9999)
        
        assert result.state == "closed"


class TestQuickScan:
    """Tests for quick_scan utility function"""
    
    @patch('netdiag.core.port.PortScanner.scan_common_ports')
    def test_quick_scan(self, mock_scan):
        """Test quick_scan function"""
        mock_scan.return_value = ScanResult(
            host="test.com",
            ports_scanned=20,
            open_ports=[80],
            closed_ports=[],
            filtered_ports=[],
            scan_time_ms=100.0,
            results=[]
        )
        
        result = quick_scan("test.com")
        assert result.ports_scanned == 20
