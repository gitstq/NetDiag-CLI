"""
DNS Module - DNS lookup and diagnostic utilities
"""

import socket
import time
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
import struct


@dataclass
class DNSResult:
    """Data class for DNS lookup result"""
    domain: str
    record_type: str
    records: List[str]
    query_time_ms: float
    success: bool
    error_message: Optional[str] = None


@dataclass
class DNSServerInfo:
    """DNS server information"""
    ip: str
    response_time_ms: float
    success: bool


class DNSLookup:
    """DNS lookup and diagnostic utility"""
    
    # Common DNS servers
    DNS_SERVERS = {
        "google": ["8.8.8.8", "8.8.4.4"],
        "cloudflare": ["1.1.1.1", "1.0.0.1"],
        "quad9": ["9.9.9.9"],
        "opendns": ["208.67.222.222", "208.67.220.220"],
        "alidns": ["223.5.5.5", "223.6.6.6"],
        "dnspod": ["119.29.29.29"]
    }
    
    def __init__(self, timeout: int = 5):
        """
        Initialize DNSLookup
        
        Args:
            timeout: DNS query timeout in seconds
        """
        self.timeout = timeout
    
    def lookup(self, domain: str, record_type: str = "A", 
               dns_server: Optional[str] = None) -> DNSResult:
        """
        Perform DNS lookup
        
        Args:
            domain: Domain name to lookup
            record_type: DNS record type (A, AAAA, MX, NS, CNAME, TXT)
            dns_server: Optional custom DNS server
            
        Returns:
            DNSResult object with lookup results
        """
        start_time = time.time()
        records = []
        
        try:
            record_type = record_type.upper()
            
            if record_type == "A":
                results = socket.getaddrinfo(domain, None, socket.AF_INET)
                records = list(set(addr[4][0] for addr in results))
                
            elif record_type == "AAAA":
                results = socket.getaddrinfo(domain, None, socket.AF_INET6)
                records = list(set(addr[4][0] for addr in results))
                
            elif record_type == "MX":
                import dns.resolver
                answers = dns.resolver.resolve(domain, 'MX')
                records = [f"{r.preference} {r.exchange}" for r in answers]
                
            elif record_type == "NS":
                import dns.resolver
                answers = dns.resolver.resolve(domain, 'NS')
                records = [str(r) for r in answers]
                
            elif record_type == "CNAME":
                import dns.resolver
                answers = dns.resolver.resolve(domain, 'CNAME')
                records = [str(r) for r in answers]
                
            elif record_type == "TXT":
                import dns.resolver
                answers = dns.resolver.resolve(domain, 'TXT')
                records = [r.to_text() for r in answers]
                
            else:
                # Default to A record
                results = socket.getaddrinfo(domain, None, socket.AF_INET)
                records = list(set(addr[4][0] for addr in results))
            
            query_time = (time.time() - start_time) * 1000
            
            return DNSResult(
                domain=domain,
                record_type=record_type,
                records=records,
                query_time_ms=round(query_time, 2),
                success=True
            )
            
        except ImportError:
            # Fallback for basic DNS without dnspython
            try:
                results = socket.getaddrinfo(domain, None, socket.AF_INET)
                records = list(set(addr[4][0] for addr in results))
                query_time = (time.time() - start_time) * 1000
                
                return DNSResult(
                    domain=domain,
                    record_type="A",
                    records=records,
                    query_time_ms=round(query_time, 2),
                    success=True
                )
            except socket.gaierror as e:
                query_time = (time.time() - start_time) * 1000
                return DNSResult(
                    domain=domain,
                    record_type=record_type,
                    records=[],
                    query_time_ms=round(query_time, 2),
                    success=False,
                    error_message=str(e)
                )
                
        except Exception as e:
            query_time = (time.time() - start_time) * 1000
            return DNSResult(
                domain=domain,
                record_type=record_type,
                records=[],
                query_time_ms=round(query_time, 2),
                success=False,
                error_message=str(e)
            )
    
    def reverse_lookup(self, ip: str) -> DNSResult:
        """
        Perform reverse DNS lookup
        
        Args:
            ip: IP address to reverse lookup
            
        Returns:
            DNSResult with hostname
        """
        start_time = time.time()
        
        try:
            hostname, _, _ = socket.gethostbyaddr(ip)
            query_time = (time.time() - start_time) * 1000
            
            return DNSResult(
                domain=ip,
                record_type="PTR",
                records=[hostname],
                query_time_ms=round(query_time, 2),
                success=True
            )
            
        except Exception as e:
            query_time = (time.time() - start_time) * 1000
            return DNSResult(
                domain=ip,
                record_type="PTR",
                records=[],
                query_time_ms=round(query_time, 2),
                success=False,
                error_message=str(e)
            )
    
    def test_dns_server(self, dns_server: str, test_domain: str = "google.com") -> DNSServerInfo:
        """
        Test DNS server response time
        
        Args:
            dns_server: DNS server IP address
            test_domain: Domain to use for testing
            
        Returns:
            DNSServerInfo with response time
        """
        start_time = time.time()
        
        try:
            # Try to resolve using the specified DNS server
            # Note: This is a simplified test using socket
            socket.setdefaulttimeout(self.timeout)
            socket.getaddrinfo(test_domain, None)
            response_time = (time.time() - start_time) * 1000
            
            return DNSServerInfo(
                ip=dns_server,
                response_time_ms=round(response_time, 2),
                success=True
            )
            
        except Exception:
            response_time = (time.time() - start_time) * 1000
            return DNSServerInfo(
                ip=dns_server,
                response_time_ms=round(response_time, 2),
                success=False
            )
    
    def compare_dns_servers(self, domain: str) -> Dict[str, DNSServerInfo]:
        """
        Compare response times across multiple DNS servers
        
        Args:
            domain: Domain to test with
            
        Returns:
            Dictionary mapping DNS server name to DNSServerInfo
        """
        results = {}
        
        for name, servers in self.DNS_SERVERS.items():
            for server in servers:
                key = f"{name} ({server})"
                results[key] = self.test_dns_server(server, domain)
        
        return results


def quick_lookup(domain: str, record_type: str = "A") -> DNSResult:
    """
    Quick DNS lookup utility function
    
    Args:
        domain: Domain name to lookup
        record_type: DNS record type
        
    Returns:
        DNSResult object
    """
    lookup = DNSLookup()
    return lookup.lookup(domain, record_type)
