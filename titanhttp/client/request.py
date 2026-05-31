from typing import Dict, Optional, Any, Union
from dataclasses import dataclass, field
from ..types import HTTPMethod, URLComponents
from ..utils.headers import HeaderMap


@dataclass
class Request:
    method: HTTPMethod
    url: URLComponents
    headers: HeaderMap = field(default_factory=HeaderMap)
    body: Optional[bytes] = None
    json: Optional[Any] = None
    files: Optional[Dict] = None
    auth: Optional[tuple] = None
    timeout: Optional[float] = None
    allow_redirects: bool = True
    stream: bool = False

    @property
    def is_idempotent(self) -> bool:
        return self.method in (HTTPMethod.GET, HTTPMethod.HEAD, HTTPMethod.PUT, HTTPMethod.DELETE, HTTPMethod.OPTIONS)

    def prepare_body(self):
        if self.json is not None:
            import json
            self.body = json.dumps(self.json, ensure_ascii=False).encode()
            self.headers["Content-Type"] = "application/json"
        elif self.files:
            from ..utils.body import BodyBuilder
            self.body, ct = BodyBuilder.multipart(self.files, {})
            self.headers["Content-Type"] = ct
        elif isinstance(self.body, dict):
            from ..utils.body import BodyBuilder
            self.body = BodyBuilder.form(self.body).encode()
            self.headers["Content-Type"] = "application/x-www-form-urlencoded"
        elif isinstance(self.body, str):
            self.body = self.body.encode()
