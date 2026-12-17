"""MurmurHash64A for decrypted WWE 2K16 save bodies."""
import struct

M = 0xC6A4A7935BD1E995
MASK = (1 << 64) - 1
SEED = 0x12345678

def murmur64a(data, seed=SEED):
    h = (seed ^ (len(data) * M)) & MASK
    end = len(data) & ~7
    for (k,) in struct.iter_unpack('<Q', memoryview(data)[:end]):
        k = (k * M) & MASK
        k ^= k >> 47
        k = (k * M) & MASK
        h = ((h ^ k) * M) & MASK
    if end < len(data):
        h = ((h ^ int.from_bytes(data[end:], 'little')) * M) & MASK
    h ^= h >> 47
    h = (h * M) & MASK
    return h ^ (h >> 47)

def digest(data):
    return struct.pack('<Q', murmur64a(data))
