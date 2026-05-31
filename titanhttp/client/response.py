import json
import re
from typing import Dict, Any, Optional, Iterator
from dataclasses import dataclass
from ..utils.headers import HeaderMap


@dataclass
class Response:
    status: int
    headers: HeaderMap
    content: bytes
    url: str
    elapsed: float
    encoding: Optional[str] = None

    def json(self) -> Any:
        return json.loads(self.content)

    def text(self) -> str:
        if self.encoding is None:
            ct = self.headers.get("content-type", "")
            m = re.search(r"charset=([^\s;]+)", ct)
            self.encoding = m.group(1).strip('"\'') if m else "utf-8"
        return self.content.decode(self.encoding, errors="replace")

    def iter_content(self, chunk_size: int = 1024) -> Iterator[bytes]:
        for i in range(0, len(self.content), chunk_size):
            yield self.content[i : i + chunk_size]

    @property
    def is_redirect(self) -> bool:
        return self.status in (301, 302, 303, 307, 308)

    @property
    def is_success(self) -> bool:
        return 200 <= self.status < 300

    @property
    def is_error(self) -> bool:
        return self.status >= 400
