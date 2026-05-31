"""
Unit tests for Ping module
"""

import pytest
from unittest.mock import patch, MagicMock
from netdiag.core.ping import PingTester, PingResult, quick_ping


class TestPingResult:
    """Tests for PingResult dataclass"""
    
    def test_ping_result_creation(self):
        """Test PingResult creation"""
        result = PingResult(
            host="example.com",
            packets_sent=4,
            packets_received=4,
            packet_loss=0.0,
            min_latency=10.0,
            max_latency=20.0,
            avg_latency=15.0,
            success=True
        )
        
        assert result.host == "example.com"
        assert result.packets_sent == 4
        assert result.packets_received == 4
        assert result.packet_loss == 0.0
        assert result.success is True
    
    def test_ping_result_failure(self):
        """Test PingResult for failed ping"""
        result = PingResult(
            host="invalid.host",
            packets_sent=4,
            packets_received=0,
            packet_loss=100.0,
            min_latency=None,
            max_latency=None,
            avg_latency=None,
            success=False,
            error_message="Host unreachable"
        )
        
        assert result.success is False
        assert result.packet_loss == 100.0
        assert result.error_message == "Host unreachable"


class TestPingTester:
    """Tests for PingTester class"""
    
    def test_init(self):
        """Test PingTester initialization"""
        tester = PingTester(timeout=10, count=5)
        assert tester.timeout == 10
        assert tester.count == 5
    
    def test_default_init(self):
        """Test PingTester default initialization"""
        tester = PingTester()
        assert tester.timeout == 5
        assert tester.count == 4
    
    @patch('netdiag.core.ping.subprocess.run')
    @patch('netdiag.core.ping.platform.system')
    def test_ping_unix_success(self, mock_system, mock_run):
        """Test successful ping on Unix"""
        mock_system.return_value = "Linux"
        mock_run.return_value = MagicMock(
            stdout="PING example.com (93.184.216.34): 56 data bytes\n"
                   "4 packets transmitted, 4 packets received, 0.0% packet loss\n"
                   "rtt min/avg/max/mdev = 10.0/15.0/20.0/5.0 ms",
            returncode=0
        )
        
        tester = PingTester()
        result = tester.ping("example.com")
        
        assert result.success is True
        assert result.packets_sent == 4
        assert result.packets_received == 4
    
    @patch('netdiag.core.ping.subprocess.run')
    @patch('netdiag.core.ping.platform.system')
    def test_ping_windows_success(self, mock_system, mock_run):
        """Test successful ping on Windows"""
        mock_system.return_value = "Windows"
        mock_run.return_value = MagicMock(
            stdout="Pinging example.com with 32 bytes of data:\n"
                   "Sent = 4, Received = 4, Lost = 0\n"
                   "Minimum = 10ms, Maximum = 20ms, Average = 15ms",
            returncode=0
        )
        
        tester = PingTester()
        result = tester.ping("example.com")
        
        assert result.success is True


class TestQuickPing:
    """Tests for quick_ping utility function"""
    
    @patch('netdiag.core.ping.PingTester.ping')
    def test_quick_ping(self, mock_ping):
        """Test quick_ping function"""
        mock_ping.return_value = PingResult(
            host="test.com",
            packets_sent=4,
            packets_received=4,
            packet_loss=0.0,
            min_latency=10.0,
            max_latency=20.0,
            avg_latency=15.0,
            success=True
        )
        
        result = quick_ping("test.com")
        assert result.success is True
