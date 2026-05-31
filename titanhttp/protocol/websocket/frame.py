import struct
import os
from typing import Tuple, Optional
from enum import IntEnum


class OpCode(IntEnum):
    CONTINUATION = 0x0
    TEXT = 0x1
    BINARY = 0x2
    CLOSE = 0x8
    PING = 0x9
    PONG = 0xA


class WSFrame:
    @classmethod
    def parse(cls, data: bytes) -> Tuple[bool, int, bool, int, bytes, int]:
        """Parse frame, return (fin, opcode, masked, length, payload, consumed)."""
        if len(data) < 2:
            return None
        b1, b2 = data[0], data[1]
        fin = bool(b1 >> 7)
        rsv = (b1 >> 4) & 0x7
        opcode = b1 & 0xF
        masked = bool(b2 >> 7)
        length = b2 & 0x7F
        offset = 2
        if length == 126:
            length = struct.unpack(">H", data[2:4])[0]
            offset = 4
        elif length == 127:
            length = struct.unpack(">Q", data[2:10])[0]
            offset = 10
        if masked:
            mask = data[offset : offset + 4]
            offset += 4
            payload = data[offset : offset + length]
            payload = bytes(b ^ mask[i % 4] for i, b in enumerate(payload))
        else:
            payload = data[offset : offset + length]
        return fin, opcode, masked, length, payload, offset + length

    @classmethod
    def build(cls, opcode: int, payload: bytes, mask: bool = True, fin: bool = True) -> bytes:
        frame = bytearray()
        b1 = (0x80 if fin else 0x00) | (opcode & 0x0F)
        frame.append(b1)
        length = len(payload)
        if mask:
            if length < 126:
                frame.append(length | 0x80)
            elif length < 65536:
                frame.append(126 | 0x80)
                frame.extend(struct.pack(">H", length))
            else:
                frame.append(127 | 0x80)
                frame.extend(struct.pack(">Q", length))
            mask_key = os.urandom(4)
            frame.extend(mask_key)
            frame.extend(bytes(b ^ mask_key[i % 4] for i, b in enumerate(payload)))
        else:
            if length < 126:
                frame.append(length)
            elif length < 65536:
                frame.append(126)
                frame.extend(struct.pack(">H", length))
            else:
                frame.append(127)
                frame.extend(struct.pack(">Q", length))
            frame.extend(payload)
        return bytes(frame)
