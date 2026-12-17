# Unlockables research (work in progress)

Two PS4 samples differed at 430 uncompressed byte offsets. Selective copying reduced the candidate set to 54, then 16, then 8 bytes.

| Experiment | Modification | Hardware result (reported by tester) |
|---|---|---|
| 09B | Group B | Original unlocks absent |
| 09C | 54 bytes | Original unlocks restored |
| 10A | C1+C2 | Original unlocks restored |
| 10B | C1+D | Original unlocks absent |
| 10C | C1 only | Original unlocks absent |
| 11 | PC mask+C2 | No additional wrestlers |
| 12 | C2 only | Original unlocks and reward notifications |
| 13A | 50 consecutive bytes | Not tested; unrelated console instability occurred before test |

## Confirmed experimental set

Set the following offsets in the uncompressed PS4 body to `01` on the tested clean base:

```text
0x504665  0x504670  0x504684  0x50468B
0x504696  0x5046C3  0x5046E8  0x5046F5
```

Test12 restored Vader, Bret Hart, Steve Austin and two arenas, with in-game reward notifications. Its calculated checksum bytes are `39812D629800249F`.

The eight bytes are sufficient collectively on the tested base. Individual reward mapping, table boundaries, and the proposed reward queue interpretation remain unverified. Do not assume that adjacent bytes are valid flags. Full roster unlocking has not been achieved.
