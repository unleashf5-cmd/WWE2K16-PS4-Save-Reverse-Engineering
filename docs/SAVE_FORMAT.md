# Save format

The decrypted PS4 directory `Main/MAIN/0000/` contains `MAINBODY0000.bin`, `MAINHEAD0000.bin` and `MAINBIGH0000.bin`. Both headers are 96 bytes in the verified samples.

| MAINBODY offset | Size | Meaning |
|---|---:|---|
| `0x00` | 4 | ASCII `ZLIB` |
| `0x04` | 4 | Preserve original bytes |
| `0x08` | 4 | Compressed stream length, little-endian uint32 |
| `0x0C` | 4 | Uncompressed length, little-endian uint32 |
| `0x10` | variable | ZLIB stream |

The canonical compressed size excludes the 16-byte wrapper. Some experimental files used total file length and were accepted on hardware; the supplied tools deliberately require the canonical original format.

PS4 uncompressed length: 6,172,352 (`0x5E2EC0`). PC sample: 6,172,400 (`0x5E2EF0`). The 48-byte difference does not establish a uniform offset mapping.

Both headers store the checksum at `0x08..0x0F`. Preserve all other bytes; their full semantics remain unknown.
