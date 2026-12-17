# Checksum mathematics

MurmurHash64A, seed `0x12345678`, multiplier `0xC6A4A7935BD1E995`, right shift 47. All multiplication wraps modulo $Q=2^{64}$. XOR is denoted by $\oplus$.

For uncompressed data $D$ of length $L$:

$$h_0=S\oplus((L M)\bmod Q)$$

Read each 8-byte block as little-endian:

$$k_i=\sum_{j=0}^{7}D_{8i+j}256^j$$

Mix each block:

$$a_i=(k_i M)\bmod Q$$
$$b_i=a_i\oplus(a_i\gg47)$$
$$c_i=(b_i M)\bmod Q$$
$$h_{i+1}=((h_i\oplus c_i)M)\bmod Q$$

If a partial block remains, interpret it as a little-endian integer $t$ and update $h=((h\oplus t)M)\bmod Q$. The PS4 samples contain exactly 771,544 full blocks and no tail.

Final avalanche:

$$a=h\oplus(h\gg47)$$
$$b=(a M)\bmod Q$$
$$H=b\oplus(b\gg47)$$

Serialize $H$ using `struct.pack("<Q", H)`. Write the result at offset `0x08` in both headers.

## Original sample validation

Values below are hexadecimal **bytes on disk**, not big-endian integer notation.

| Sample | Raw length | Compressed stream length | Stored and calculated checksum |
|---|---:|---:|---|
| PS4 A | 6172352 | 216468 | `5811B80D871F92EF` |
| PS4 B | 6172352 | 129520 | `B989B675030C545E` |
| PS4 C | 6172352 | 128836 | `035ED5B3E1C81E61` |
| PC unlocked | 6172400 | 145315 | `1830E6A164503811` |

All four values were independently recalculated from the available original archives and matched both headers. The original samples are not distributed. Synthetic test vectors are provided for reproducible algorithm checks.
