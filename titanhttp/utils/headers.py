from typing import Dict, List, Iterator, Optional


class HeaderMap:
    def __init__(self, data=None):
        self._data: Dict[str, str] = {}
        self._all: Dict[str, List[str]] = {}
        if data:
            for k, v in data.items():
                self[k] = v

    def __getitem__(self, key: str) -> str:
        return self._data[key.lower()]

    def __setitem__(self, key: str, value: str):
        lk = key.lower()
        self._data[lk] = value
        if lk not in self._all:
            self._all[lk] = []
        self._all[lk].append(value)

    def __contains__(self, key: str) -> bool:
        return key.lower() in self._data

    def get(self, key: str, default=None) -> Optional[str]:
        return self._data.get(key.lower(), default)

    def getall(self, key: str) -> List[str]:
        return self._all.get(key.lower(), [])

    def __iter__(self) -> Iterator[str]:
        return iter(self._data.keys())

    def items(self):
        return self._data.items()

    def pop(self, key: str, default=None):
        lk = key.lower()
        self._all.pop(lk, None)
        return self._data.pop(lk, default)

    def __repr__(self):
        return repr(dict(self._data))
