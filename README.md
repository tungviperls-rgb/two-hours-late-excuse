# two-hours-late-excuse
[![make.fun · u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![rank](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/tungviperls-rgb/two-hours-late-excuse/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![reward](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/tungviperls-rgb/two-hours-late-excuse/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)

Entry for the make.fun bounty "Two Hours Late, One Perfect Excuse":
https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3

## Brief

Write a program that outputs one short message: an apology to your boss
after oversleeping by two hours. The message must be under 25 words and is
judged on being the funniest, most relatable, and most original excuse.

## Approach

Fourteen distinct excuse concepts were drafted and compared internally
(toddler hiding keys, delivery driver's note, grandma's phone call, a son's
"time machine" clocks, a rehomed rooster, a sleep app, and more), avoiding
the crowded broken-alarm / traffic / cat motifs. The winner leans on a
universally relatable scene — dreaming you already attended the morning
standup — with the boss as the second person, an exact 8-to-10 two-hour
gap, and a short reversing closer. It runs 21 words, safely under the gate.

## How to run

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

`main.py` (Python 3, standard library only) writes the message to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output`), sets mode
0644, prints it to stdout, and asserts the under-25-words, one-line gate
before writing.
