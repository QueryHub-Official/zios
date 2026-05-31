import hashlib
import base64
import os


class WSHandshake:
    GUID = "258EAFA5-E914-47DA-95CA-C5AB0DC85B11"

    @classmethod
    def generate_key(cls) -> str:
        return base64.b64encode(os.urandom(16)).decode()

    @classmethod
    def build_request(cls, host: str, path: str, key: str) -> str:
        return (
            f"GET {path} HTTP/1.1\r\n"
            f"Host: {host}\r\n"
            f"Upgrade: websocket\r\n"
            f"Connection: Upgrade\r\n"
            f"Sec-WebSocket-Key: {key}\r\n"
            f"Sec-WebSocket-Version: 13\r\n"
            f"\r\n"
        )

    @classmethod
    def validate_response(cls, response_bytes: bytes, key: str) -> bool:
        accept = key + cls.GUID
        expected = base64.b64encode(hashlib.sha1(accept.encode()).digest()).decode()
        return expected.encode() in response_bytes
