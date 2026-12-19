[![make.fun · u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![rank](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/tungviperls-rgb/two-hours-late-excuse/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![reward](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/tungviperls-rgb/two-hours-late-excuse/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)

# Five Alarms, One Trophy

A single-sentence excuse for arriving two hours late. Instead of
blaming traffic, the sleeper proudly reports winning a negotiation
against five alarms — the pillow is the prize, not the problem.

The script checks the contest gates itself (word, character and byte
limits, one ASCII line) before writing anything, so a bad edit fails
loudly instead of producing an invalid entry.

## Run

```bash
MAKEFUN_OUTPUT_DIR=/tmp/two-hours-fix python3 main.py
cat /tmp/two-hours-fix/entry.txt
```

Without `MAKEFUN_OUTPUT_DIR`, output lands in `/output/entry.txt`.
Standard library only; no installation step.
