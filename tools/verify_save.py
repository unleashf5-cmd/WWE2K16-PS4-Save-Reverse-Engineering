"""Verify three decrypted save files in a directory."""
import argparse
import struct
import zlib
from pathlib import Path
from checksum import digest

def read_body(raw):
    if len(raw) < 16 or raw[:4] != b'ZLIB':
        raise ValueError('Invalid ZLIB wrapper')
    size, plain_size = struct.unpack_from('<II', raw, 8)
    if size != len(raw) - 16:
        raise ValueError('Noncanonical compressed size')
    stream = zlib.decompressobj()
    data = stream.decompress(raw[16:]) + stream.flush()
    if not stream.eof or stream.unused_data or len(data) != plain_size:
        raise ValueError('Invalid stream or uncompressed size')
    return data

def load(folder):
    return tuple((folder / (name + '.bin')).read_bytes()
                 for name in ('MAINBODY0000', 'MAINHEAD0000', 'MAINBIGH0000'))

def verify(body, head, bigh):
    data = read_body(body)
    h = digest(data)
    if len(head) != 96 or len(bigh) != 96 or head[8:16] != h or bigh[8:16] != h:
        raise ValueError('Header size or checksum mismatch')
    return data, h

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    args = parser.parse_args()
    data, h = verify(*load(args.folder))
    print(f'OK: {len(data)} bytes; disk checksum {h.hex().upper()}')
