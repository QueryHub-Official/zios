import hashlib
import random


class DigestAuth:
    @staticmethod
    def header(
        username: str,
        password: str,
        realm: str,
        nonce: str,
        uri: str,
        method: str,
        qop: str = "auth",
        algorithm: str = "MD5",
    ) -> str:
        ha1 = hashlib.md5(f"{username}:{realm}:{password}".encode()).hexdigest()
        ha2 = hashlib.md5(f"{method}:{uri}".encode()).hexdigest()
        cnonce = f"{random.getrandbits(64):016x}"
        nc = "00000001"
        response = hashlib.md5(f"{ha1}:{nonce}:{nc}:{cnonce}:{qop}:{ha2}".encode()).hexdigest()
        return (
            f'Digest username="{username}", realm="{realm}", nonce="{nonce}", '
            f'uri="{uri}", response="{response}", qop={qop}, nc={nc}, cnonce="{cnonce}", '
            f'algorithm={algorithm}'
        )
