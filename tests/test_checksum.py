import json
import sys
import unittest
import struct
import zlib
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from checksum import digest
from verify_save import verify
from rebuild_save import rebuild

class ChecksumTests(unittest.TestCase):
    def test_vectors(self):
        vectors = json.loads(Path(__file__).with_name('test_vectors.json').read_text())
        for v in vectors:
            self.assertEqual(digest(bytes.fromhex(v['input_hex'])).hex(), v['digest_le_hex'])

    def test_rebuild(self):
        data = bytes(range(32))
        compressed = zlib.compress(data)
        body = b'ZLIB' + bytes(4) + struct.pack('<II', len(compressed), len(data)) + compressed
        header = bytes(8) + digest(data) + bytes(80)
        edited = data[::-1]
        result = rebuild(body, header, header, edited)
        self.assertEqual(verify(*result)[0], edited)
