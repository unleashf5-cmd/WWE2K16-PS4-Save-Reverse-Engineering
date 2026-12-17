"""Rebuild a decrypted PS4 save using an edited, uncompressed body."""
import argparse
import struct
import zlib
from pathlib import Path
from checksum import digest
from verify_save import load, verify

def rebuild(body, head, bigh, data):
    original, _ = verify(body, head, bigh)
    if len(data) != len(original):
        raise ValueError('Edited body must preserve original length')
    compressed = zlib.compress(data, 9)
    raw = body[:8] + struct.pack('<II', len(compressed), len(data)) + compressed
    h = digest(data)
    result = (raw, head[:8] + h + head[16:], bigh[:8] + h + bigh[16:])
    assert verify(*result)[0] == data
    return result

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('edited_body', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    result = rebuild(*load(args.source), args.edited_body.read_bytes())
    args.output.mkdir(parents=True, exist_ok=False)
    for name, content in zip(('MAINBODY0000', 'MAINHEAD0000', 'MAINBIGH0000'), result):
        (args.output / (name + '.bin')).write_bytes(content)
    print('Rebuilt and verified. Original files unchanged.')
