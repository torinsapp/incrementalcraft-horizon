"""A small NBT reader: compounds become dicts, lists become lists."""
import gzip, struct, io, sys, json, collections

def read_nbt(source):
    """Read one NBT file, gzipped or not, from a path or from bytes."""
    raw = source if isinstance(source, (bytes, bytearray)) else open(source, 'rb').read()
    if raw[:2] == b'\x1f\x8b':
        raw = gzip.decompress(raw)
    b = io.BytesIO(raw)
    t = b.read(1)[0]
    name = _str(b)
    return _payload(b, t)

def _str(b):
    n = struct.unpack('>H', b.read(2))[0]
    return b.read(n).decode('utf-8', 'replace')

def _payload(b, t):
    if t == 1: return struct.unpack('>b', b.read(1))[0]
    if t == 2: return struct.unpack('>h', b.read(2))[0]
    if t == 3: return struct.unpack('>i', b.read(4))[0]
    if t == 4: return struct.unpack('>q', b.read(8))[0]
    if t == 5: return struct.unpack('>f', b.read(4))[0]
    if t == 6: return struct.unpack('>d', b.read(8))[0]
    if t == 7:
        n = struct.unpack('>i', b.read(4))[0]; return list(b.read(n))
    if t == 8: return _str(b)
    if t == 9:
        et = b.read(1)[0]; n = struct.unpack('>i', b.read(4))[0]
        return [_payload(b, et) for _ in range(n)]
    if t == 10:
        d = {}
        while True:
            tt = b.read(1)[0]
            if tt == 0: return d
            k = _str(b); d[k] = _payload(b, tt)
    if t == 11:
        n = struct.unpack('>i', b.read(4))[0]; return list(struct.unpack('>%di' % n, b.read(4*n)))
    if t == 12:
        n = struct.unpack('>i', b.read(4))[0]; return list(struct.unpack('>%dq' % n, b.read(8*n)))
    raise ValueError('tag %d' % t)
