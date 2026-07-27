from typing import Any


def encodePkt(data: Any) -> bytes:
    if not data:
        return b"0000"
    length = len(data) + 4
    if length > 65520:
        print("[ERR] Git packed too big (>65520 bytes)")
        return b"0000"
    hex_len = f"{length:04x}".encode('ascii')
    return hex_len + data

def decodePkt(data: bytes) -> tuple[bytes, bytes]:
    if len(data) < 4:
        return b"", data
    
    hex_len = data[:4]
    if hex_len == b"0000":
        return b"", data[4:]
        
    length = int(hex_len.decode('ascii'), 16)
    if length == 0:
        return b"", data[4:]
        
    return data[4:length], data[length:]
