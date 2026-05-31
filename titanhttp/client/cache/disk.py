import json
import hashlib
import time
from pathlib import Path
from typing import Optional, Dict


class DiskCache:
    def __init__(self, path: str = ".titanhttp_cache", max_size_mb: float = 100.0):
        self.path = Path(path)
        self.path.mkdir(parents=True, exist_ok=True)
        self.max_size = max_size_mb * 1024 * 1024

    def _file(self, key: str) -> Path:
        return self.path / f"{key}.json"

    def get(self, key: str) -> Optional[dict]:
        f = self._file(key)
        if not f.exists():
            return None
        try:
            with open(f) as fp:
                data = json.load(fp)
            if data["expiry"] > time.time():
                return data["entry"]
            f.unlink()
        except Exception:
            pass
        return None

    def set(self, key: str, entry: dict, ttl: float):
        f = self._file(key)
        data = {"expiry": time.time() + ttl, "entry": entry}
        with open(f, "w") as fp:
            json.dump(data, fp)

    def invalidate(self, key: str):
        f = self._file(key)
        if f.exists():
            f.unlink()

    def clear(self):
        for f in self.path.glob("*.json"):
            f.unlink()
