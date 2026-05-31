"""
Unit tests for DNS module
"""

import pytest
from unittest.mock import patch, MagicMock
from netdiag.core.dns import DNSLookup, DNSResult, quick_lookup


class TestDNSResult:
    """Tests for DNSResult dataclass"""
    
    def test_dns_result_creation(self):
        """Test DNSResult creation"""
        result = DNSResult(
            domain="example.com",
            record_type="A",
            records=["93.184.216.34"],
            query_time_ms=50.0,
            success=True
        )
        
        assert result.domain == "example.com"
        assert result.record_type == "A"
        assert result.records == ["93.184.216.34"]
        assert result.success is True


class TestDNSLookup:
    """Tests for DNSLookup class"""
    
    def test_init(self):
        """Test DNSLookup initialization"""
        lookup = DNSLookup(timeout=10)
        assert lookup.timeout == 10
    
    def test_default_init(self):
        """Test DNSLookup default initialization"""
        lookup = DNSLookup()
        assert lookup.timeout == 5
    
    @patch('netdiag.core.dns.socket.getaddrinfo')
    def test_lookup_a_record(self, mock_getaddrinfo):
        """Test A record lookup"""
        mock_getaddrinfo.return_value = [
            (None, None, None, None, ('93.184.216.34', None))
        ]
        
        lookup = DNSLookup()
        result = lookup.lookup("example.com", "A")
        
        assert result.success is True
        assert "93.184.216.34" in result.records
    
    @patch('netdiag.core.dns.socket.gethostbyaddr')
    def test_reverse_lookup(self, mock_gethostbyaddr):
        """Test reverse DNS lookup"""
        mock_gethostbyaddr.return_value = ("example.com", None, None)
        
        lookup = DNSLookup()
        result = lookup.reverse_lookup("93.184.216.34")
        
        assert result.success is True
        assert "example.com" in result.records


class TestQuickLookup:
    """Tests for quick_lookup utility function"""
    
    @patch('netdiag.core.dns.DNSLookup.lookup')
    def test_quick_lookup(self, mock_lookup):
        """Test quick_lookup function"""
        mock_lookup.return_value = DNSResult(
            domain="test.com",
            record_type="A",
            records=["1.2.3.4"],
            query_time_ms=25.0,
            success=True
        )
        
        result = quick_lookup("test.com")
        assert result.success is True
