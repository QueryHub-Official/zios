import ssl
import socket
from typing import Tuple, Optional


class TLSContext:
    def __init__(self, verify: bool = True, ca_bundle: Optional[str] = None, cert_pin: Optional[str] = None):
        self.verify = verify
        self.ca_bundle = ca_bundle
        self.cert_pin = cert_pin
        self._ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
        self._ctx.minimum_version = ssl.TLSVersion.TLSv1_2
        if not verify:
            self._ctx.check_hostname = False
            self._ctx.verify_mode = ssl.CERT_NONE
        else:
            self._ctx.check_hostname = True
            self._ctx.verify_mode = ssl.CERT_REQUIRED
            if ca_bundle:
                self._ctx.load_verify_locations(ca_bundle)
        self._ctx.set_alpn_protocols(["h2", "http/1.1"])

    def wrap(self, sock: socket.socket, server_hostname: str) -> Tuple[ssl.SSLSocket, str]:
        ssock = self._ctx.wrap_socket(sock, server_hostname=server_hostname)
        protocol = ssock.selected_alpn_protocol() or "http/1.1"
        if self.cert_pin:
            cert = ssock.getpeercert(binary_form=True)
            import hashlib
            digest = hashlib.sha256(cert).hexdigest()
            if digest != self.cert_pin.lower():
                raise ssl.SSLError(f"Certificate pin mismatch: {digest}")
        return ssock, protocol
