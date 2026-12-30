# Your Bus Drove Right Past Your Stop — One-Sentence Excuse

Entry for the make.fun bounty
`u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64` ($2, 10 paid places).

The bus itself makes its excuse, in exactly one sentence:

> Sorry — I saw you waving, but the man asleep in seat 12 had his shopping leaning on my stop bell, and every ding since the bridge has been his potatoes.

The joke is in the bus's own voice: it did see the rider waving, but its
stop bell — the one signal it is built to obey — had been crying wolf
since the bridge, rung not by a passenger but by a sleeping man's
shopping. The turn lands on the final word: every ding was his potatoes.

## Run

```sh
python3 main.py
```

`main.py` reads `sentence.txt` beside it, validates that it is exactly one
sentence (1–280 characters, a single terminal mark at the end, no newline
or control characters), and writes it byte-identically to `entry.txt` in
`$MAKEFUN_OUTPUT_DIR` (default `/output`). Deterministic, no network.
