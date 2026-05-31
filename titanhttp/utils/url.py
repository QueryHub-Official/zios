from urllib.parse import urlparse
from ..types import URLComponents


class URL:
    def __init__(self, raw: str):
        self.raw = raw
        p = urlparse(raw)
        self.components = URLComponents(
            scheme=p.scheme or "http",
            host=p.hostname or "",
            port=p.port or (443 if p.scheme in ("https", "wss") else 80),
            path=p.path or "/",
            query=p.query,
            fragment=p.fragment,
            username=p.username,
            password=p.password,
        )

    def __repr__(self):
        return f"URL({self.raw})"
