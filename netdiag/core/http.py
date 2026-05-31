"""
HTTP Module - HTTP request testing and diagnostics
"""

import time
import json
import socket
from typing import Dict, List, Optional, Tuple, Union
from dataclasses import dataclass
from urllib.parse import urlparse

try:
    import urllib.request
    import urllib.error
    from http.client import HTTPResponse
    HAS_URLLIB = True
except ImportError:
    HAS_URLLIB = False


@dataclass
class HTTPResult:
    """Data class for HTTP request result"""
    url: str
    method: str
    status_code: int
    status_message: str
    response_time_ms: float
    response_size_bytes: int
    headers: Dict[str, str]
    success: bool
    redirect_url: Optional[str] = None
    error_message: Optional[str] = None


@dataclass
class SSLInfo:
    """SSL/TLS certificate information"""
    subject: str
    issuer: str
    version: str
    serial_number: str
    valid_from: str
    valid_to: str
    days_remaining: int
    is_valid: bool


@dataclass
class HTTPHeaders:
    """HTTP headers analysis result"""
    server: Optional[str]
    content_type: Optional[str]
    content_length: Optional[int]
    cache_control: Optional[str]
    security_headers: Dict[str, bool]
    custom_headers: Dict[str, str]


class HTTPTester:
    """HTTP request testing utility"""
    
    # Common security headers to check
    SECURITY_HEADERS = [
        "X-Frame-Options",
        "X-Content-Type-Options",
        "X-XSS-Protection",
        "Strict-Transport-Security",
        "Content-Security-Policy",
        "X-Permitted-Cross-Domain-Policies",
        "Referrer-Policy",
        "Permissions-Policy"
    ]
    
    def __init__(self, timeout: int = 10, follow_redirects: bool = True,
                 max_redirects: int = 5):
        """
        Initialize HTTPTester
        
        Args:
            timeout: Request timeout in seconds
            follow_redirects: Whether to follow HTTP redirects
            max_redirects: Maximum number of redirects to follow
        """
        self.timeout = timeout
        self.follow_redirects = follow_redirects
        self.max_redirects = max_redirects
    
    def request(self, url: str, method: str = "GET",
                headers: Optional[Dict[str, str]] = None,
                data: Optional[bytes] = None) -> HTTPResult:
        """
        Perform HTTP request
        
        Args:
            url: Target URL
            method: HTTP method (GET, POST, PUT, DELETE, HEAD)
            headers: Optional request headers
            data: Optional request body
            
        Returns:
            HTTPResult object
        """
        start_time = time.time()
        redirect_url = None
        
        try:
            # Prepare request
            req = urllib.request.Request(url, data=data, method=method.upper())
            
            # Add headers
            if headers:
                for key, value in headers.items():
                    req.add_header(key, value)
            
            # Add default User-Agent
            if not headers or "User-Agent" not in headers:
                req.add_header("User-Agent", "NetDiag-CLI/1.0")
            
            # Execute request
            response = urllib.request.urlopen(req, timeout=self.timeout)
            
            # Get response info
            status_code = response.status
            status_message = response.reason
            
            # Get headers
            response_headers = dict(response.headers)
            
            # Get response size
            content_length = response_headers.get("Content-Length")
            if content_length:
                response_size = int(content_length)
            else:
                content = response.read()
                response_size = len(content)
            
            response_time = (time.time() - start_time) * 1000
            
            return HTTPResult(
                url=url,
                method=method.upper(),
                status_code=status_code,
                status_message=status_message,
                response_time_ms=round(response_time, 2),
                response_size_bytes=response_size,
                headers=response_headers,
                success=True,
                redirect_url=redirect_url
            )
            
        except urllib.error.HTTPError as e:
            response_time = (time.time() - start_time) * 1000
            
            return HTTPResult(
                url=url,
                method=method.upper(),
                status_code=e.code,
                status_message=e.reason,
                response_time_ms=round(response_time, 2),
                response_size_bytes=0,
                headers=dict(e.headers) if e.headers else {},
                success=False,
                error_message=f"HTTP Error: {e.code} {e.reason}"
            )
            
        except urllib.error.URLError as e:
            response_time = (time.time() - start_time) * 1000
            
            return HTTPResult(
                url=url,
                method=method.upper(),
                status_code=0,
                status_message="",
                response_time_ms=round(response_time, 2),
                response_size_bytes=0,
                headers={},
                success=False,
                error_message=f"URL Error: {str(e.reason)}"
            )
            
        except Exception as e:
            response_time = (time.time() - start_time) * 1000
            
            return HTTPResult(
                url=url,
                method=method.upper(),
                status_code=0,
                status_message="",
                response_time_ms=round(response_time, 2),
                response_size_bytes=0,
                headers={},
                success=False,
                error_message=str(e)
            )
    
    def get(self, url: str, headers: Optional[Dict[str, str]] = None) -> HTTPResult:
        """Perform GET request"""
        return self.request(url, "GET", headers)
    
    def post(self, url: str, data: Optional[bytes] = None,
             headers: Optional[Dict[str, str]] = None) -> HTTPResult:
        """Perform POST request"""
        return self.request(url, "POST", headers, data)
    
    def head(self, url: str, headers: Optional[Dict[str, str]] = None) -> HTTPResult:
        """Perform HEAD request"""
        return self.request(url, "HEAD", headers)
    
    def check_headers(self, url: str) -> HTTPHeaders:
        """
        Analyze HTTP headers for a URL
        
        Args:
            url: Target URL
            
        Returns:
            HTTPHeaders object with analysis
        """
        result = self.head(url)
        
        if not result.success:
            return HTTPHeaders(
                server=None,
                content_type=None,
                content_length=None,
                cache_control=None,
                security_headers={},
                custom_headers={}
            )
        
        headers = result.headers
        
        # Check security headers
        security_headers = {}
        for header in self.SECURITY_HEADERS:
            security_headers[header] = header in headers
        
        # Extract common headers
        server = headers.get("Server")
        content_type = headers.get("Content-Type")
        content_length = headers.get("Content-Length")
        cache_control = headers.get("Cache-Control")
        
        # Get custom headers (non-standard)
        standard_headers = {
            "Server", "Content-Type", "Content-Length", "Cache-Control",
            "Date", "Connection", "Set-Cookie", "Location", "ETag",
            "Last-Modified", "Accept-Ranges", "Vary"
        } | set(self.SECURITY_HEADERS)
        
        custom_headers = {
            k: v for k, v in headers.items()
            if k not in standard_headers
        }
        
        return HTTPHeaders(
            server=server,
            content_type=content_type,
            content_length=int(content_length) if content_length else None,
            cache_control=cache_control,
            security_headers=security_headers,
            custom_headers=custom_headers
        )
    
    def check_ssl(self, url: str) -> Optional[SSLInfo]:
        """
        Check SSL/TLS certificate information
        
        Args:
            url: Target URL (must be HTTPS)
            
        Returns:
            SSLInfo object or None if not HTTPS
        """
        parsed = urlparse(url)
        
        if parsed.scheme != "https":
            return None
        
        hostname = parsed.hostname
        port = parsed.port or 443
        
        try:
            import ssl
            from datetime import datetime
            
            # Create SSL context
            context = ssl.create_default_context()
            
            # Connect and get certificate
            with socket.create_connection((hostname, port), timeout=self.timeout) as sock:
                with context.wrap_socket(sock, server_hostname=hostname) as ssock:
                    cert = ssock.getpeercert()
            
            # Parse certificate info
            subject = dict(x[0] for x in cert.get("subject", []))
            issuer = dict(x[0] for x in cert.get("issuer", []))
            
            # Get validity dates
            not_before = cert.get("notBefore")
            not_after = cert.get("notAfter")
            
            # Calculate days remaining
            days_remaining = 0
            is_valid = True
            
            if not_after:
                # Parse date string
                expiry_date = datetime.strptime(not_after, "%b %d %H:%M:%S %Y %Z")
                now = datetime.utcnow()
                days_remaining = (expiry_date - now).days
                is_valid = days_remaining > 0
            
            return SSLInfo(
                subject=str(subject.get("commonName", "")),
                issuer=str(issuer.get("commonName", "")),
                version=str(cert.get("version", "")),
                serial_number=str(cert.get("serialNumber", "")),
                valid_from=not_before or "",
                valid_to=not_after or "",
                days_remaining=days_remaining,
                is_valid=is_valid
            )
            
        except Exception:
            return None
    
    def benchmark(self, url: str, requests: int = 10) -> Dict[str, float]:
        """
        Benchmark HTTP response times
        
        Args:
            url: Target URL
            requests: Number of requests to make
            
        Returns:
            Dictionary with benchmark statistics
        """
        times = []
        
        for _ in range(requests):
            result = self.get(url)
            if result.success:
                times.append(result.response_time_ms)
        
        if not times:
            return {
                "min_ms": 0,
                "max_ms": 0,
                "avg_ms": 0,
                "success_rate": 0
            }
        
        return {
            "min_ms": round(min(times), 2),
            "max_ms": round(max(times), 2),
            "avg_ms": round(sum(times) / len(times), 2),
            "success_rate": round(len(times) / requests * 100, 2)
        }


def quick_get(url: str) -> HTTPResult:
    """
    Quick GET request utility function
    
    Args:
        url: Target URL
        
    Returns:
        HTTPResult object
    """
    tester = HTTPTester()
    return tester.get(url)
