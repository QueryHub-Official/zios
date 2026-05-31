import socket
import struct


class SOCKS4:
    @staticmethod
    def connect(proxy_host: str, proxy_port: int, target_host: str, target_port: int) -> socket.socket:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(30)
        sock.connect((proxy_host, proxy_port))
        try:
            addr = socket.inet_aton(target_host)
            use_host = False
        except OSError:
            addr = bytes([0, 0, 0, 1])
            use_host = True
        req = struct.pack(">BBH", 4, 1, target_port) + addr + b"\x00"
        if use_host:
            req += target_host.encode() + b"\x00"
        sock.sendall(req)
        resp = sock.recv(8)
        if resp[1] != 0x5A:
            raise ConnectionError(f"SOCKS4 failed: {resp[1]}")
        return sock
