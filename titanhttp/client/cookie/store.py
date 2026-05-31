import json
import time
from pathlib import Path
from typing import Dict, List


class CookieStore:
    def __init__(self, filepath: str):
        self.filepath = Path(filepath)
        self._data: Dict[str, List[Dict]] = {}

    def load(self):
        if self.filepath.exists():
            with open(self.filepath) as f:
                self._data = json.load(f)

    def save(self):
        self.filepath.parent.mkdir(parents=True, exist_ok=True)
        with open(self.filepath, "w") as f:
            json.dump(self._data, f)

    def all(self) -> Dict[str, List[Dict]]:
        return self._data

    def set(self, domain: str, cookies: List[Dict]):
        self._data[domain] = cookies
        self.save()
