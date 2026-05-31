import re
from typing import Tuple, Dict, Optional
from .buffer import SocketBuffer


class HTTPParser:
    """Parse HTTP/1.x status line and headers."""

    STATUS_RE = re.compile(rb"HTTP/(\d\.\d)\s+(\d{3})\s+(.*)\r\n")
    HEADER_RE = re.compile(rb"([^:\s]+):\s*(.*)\r\n")

    @classmethod
    def parse_status_line(cls, buf: SocketBuffer) -> Tuple[str, int, str]:
        line = buf.readline()
        m = cls.STATUS_RE.match(line)
        if not m:
            raise ProtocolError(f"Invalid status line: {line[:100]}")
        version = m.group(1).decode()
        status = int(m.group(2))
        reason = m.group(3).decode().strip()
        return version, status, reason

    @classmethod
    def parse_headers(cls, buf: SocketBuffer) -> Dict[str, str]:
        headers: Dict[str, str] = {}
        while True:
            line = buf.readline()
            if line == b"\r\n" or line == b"\n" or line == b"":
                break
            m = cls.HEADER_RE.match(line)
            if m:
                key = m.group(1).decode()
                val = m.group(2).decode().strip()
                # Handle folded headers (obsolete but exists)
                if key in headers:
                    headers[key] += ", " + val
                else:
                    headers[key] = val
        return headers
