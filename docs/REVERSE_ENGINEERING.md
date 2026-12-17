# Research methodology

The research compared decrypted PS4 saves, investigated earlier WWE save editors and examined the game executable. Earlier-generation checksum approaches were explored but were not sufficient evidence for the PS4 format. The decisive result was reproducing both stored 64-bit header values from complete uncompressed bodies using MurmurHash64A and seed `0x12345678`.

The algorithm was then used to rebuild modified saves, with hardware testing performed by Alessandro Rodi. A checksum match proves internal integrity calculation for the samples, not the meaning of arbitrary modified fields.

The exact executable call chain and the semantics of remaining header fields are not claimed as fully documented. The project does not claim that every WWE 2K version uses this format.
