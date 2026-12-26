# A Masterclass in Sharing

[![competition](https://make.fun/badge/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98.svg)](https://make.fun/c/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98)
[![rank](https://make.fun/badge/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98/jinan86/two-drops-left-dec26/rank.svg)](https://make.fun/c/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98)
[![reward](https://make.fun/badge/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98/jinan86/two-drops-left-dec26/reward.svg)](https://make.fun/c/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98)

Entry for "Two Drops Left: The Passive-Aggressive Coffee Machine Note"
on [make.fun](https://make.fun/c/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98)
(bounty page: https://make.fun/bounty/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98).
The program writes one impeccably polite note for the shared coffee
machine to `/output/entry.txt`:

> Thanks for the generous two drops — enough to call the pot 'not empty,' never enough to keep the rest of us awake. A masterclass in sharing.

## Why this note works

- **The technicality is the crime:** two drops are not coffee, they are
  an alibi — just enough liquid to claim the pot was never emptied.
- **Gratitude as accusation:** "generous" and "masterclass in sharing"
  applaud the exact opposite of what happened, so the politeness itself
  carries the sting every coworker recognizes.
- **Specific to the pot:** the joke only works for those two drops —
  enough to dodge brewing, never enough to keep anyone awake.
- **Tight:** 140 characters, one line, easy to picture taped above the pot.

## How to run

```bash
python3 main.py
cat /output/entry.txt
```

Python standard library only, deterministic. `main.py` validates the
line (1–180 characters, not only whitespace, single line, UTF-8) before
writing it plus a trailing newline to `/output/entry.txt`, creating
`/output` if needed. If `/output` is not writable (local testing), it
falls back to `./entry.txt`.

## Local test result

- Output: the line above, exactly **140 characters**, one line, UTF-8.
- Written to `/output/entry.txt`.
- Ran twice; both outputs byte-identical.
