import re
from typing import Dict, List, Optional


class SSEEvent:
    def __init__(self):
        self.id: Optional[str] = None
        self.event: str = "message"
        self.data: str = ""
        self.retry: Optional[int] = None


class SSEParser:
    def __init__(self):
        self._buffer = ""

    def feed(self, chunk: str) -> List[SSEEvent]:
        self._buffer += chunk
        events = []
        while "\n\n" in self._buffer or "\r\n\r\n" in self._buffer:
            if "\n\n" in self._buffer:
                raw, self._buffer = self._buffer.split("\n\n", 1)
            else:
                raw, self._buffer = self._buffer.split("\r\n\r\n", 1)
            ev = self._parse(raw)
            if ev:
                events.append(ev)
        return events

    def _parse(self, raw: str) -> Optional[SSEEvent]:
        ev = SSEEvent()
        has_data = False
        for line in raw.splitlines():
            if not line.strip() or line.startswith(":"):
                continue
            m = re.match(r"(\w+):\s?(.*)", line)
            if not m:
                continue
            field, value = m.group(1), m.group(2)
            if field == "id":
                ev.id = value
            elif field == "event":
                ev.event = value
            elif field == "data":
                ev.data = (ev.data + "\n" if ev.data else "") + value
                has_data = True
            elif field == "retry":
                try:
                    ev.retry = int(value)
                except ValueError:
                    pass
        return ev if has_data else None
