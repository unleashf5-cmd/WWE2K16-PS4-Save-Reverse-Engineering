# WWE 2K16 PS4 Save Reverse Engineering

[![Checksum Validation](https://github.com/unleashf5-cmd/WWE2K16-PS4-Save-Reverse-Engineering/actions/workflows/tests.yml/badge.svg)](https://github.com/unleashf5-cmd/WWE2K16-PS4-Save-Reverse-Engineering/actions/workflows/tests.yml)![Platform](https://img.shields.io/badge/platform-PS4-blue) ![Checksum](https://img.shields.io/badge/checksum-verified-green) ![Roster](https://img.shields.io/badge/full_roster-research_in_progress-orange)

Independent research into the decrypted save format of WWE 2K16, PS4 title **CUSA02693**, patch **1.05**.

## Key discovery

The internal save checksum is **MurmurHash64A**, with seed `0x12345678`, calculated over the complete uncompressed MAINBODY and stored as eight little-endian bytes at offset `0x08` in both MAINHEAD and MAINBIGH.

Three original PS4 samples and one PC sample match this algorithm exactly. Modified PS4 saves have also been successfully loaded on real hardware. Full roster unlocking remains unsolved.

## Documentation

- [Checksum mathematics and validation](docs/CHECKSUM.md)
- [Binary save format](docs/SAVE_FORMAT.md)
- [Research methodology](docs/REVERSE_ENGINEERING.md)
- [Unlockables experiments](docs/UNLOCKABLES.md)

## Usage

Requires Python 3. No third-party dependencies. Work only with decrypted save files and keep backups.

```bash
python tools/verify_save.py path/to/decrypted/MAIN/0000
python tools/rebuild_save.py path/to/decrypted/MAIN/0000 edited_body.bin output
python -m unittest discover -s tests
```

The edited body must be uncompressed and retain its original size. The output directory must not already exist. These tools do not decrypt or resign PS4 containers; use an appropriate save manager such as [Apollo Save Tool](https://github.com/bucanero/apollo-ps4) separately.

## Credits

- **Alessandro Rodi** — research, source samples, PS4 hardware testing and validation.
- **ChatGPT (OpenAI)** — assisted binary analysis, checksum mathematics, code and documentation.
- MurmurHash — original algorithm by Austin Appleby.

## Scope and limitations

No game binaries, proprietary save files or console identifiers are distributed. The tools reproduce an internal non-cryptographic checksum, not a PS4 signature. A matching checksum does not guarantee valid game data. This is an independent, unofficial project.

MIT license for original project code; third-party game assets are not included.
