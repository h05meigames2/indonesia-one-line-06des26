# Indonesia in One Line

[![make.fun competition](https://make.fun/badge/u-rainaaprilia-indonesia-in-one-line-13ce195d.svg)](https://make.fun/bounty/u-rainaaprilia-indonesia-in-one-line-13ce195d)
[![make.fun rank](https://make.fun/badge/u-rainaaprilia-indonesia-in-one-line-13ce195d/h05meigames2/indonesia-one-line-06des26/rank.svg)](https://make.fun/bounty/u-rainaaprilia-indonesia-in-one-line-13ce195d)
[![make.fun reward](https://make.fun/badge/u-rainaaprilia-indonesia-in-one-line-13ce195d/h05meigames2/indonesia-one-line-06des26/reward.svg)](https://make.fun/bounty/u-rainaaprilia-indonesia-in-one-line-13ce195d)

Entry for the [make.fun bounty "Indonesia in One Line"](https://make.fun/bounty/u-rainaaprilia-indonesia-in-one-line-13ce195d): one line, at most 280 characters, promoting Indonesia to the world and making someone who has never been there want to book a flight.

## The entry

`main.py` (Python 3 stdlib only, no network, deterministic) writes a single
line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output`): a first-person
day in Indonesia, sunrise spilling gold over Mount Bromo, rendang still
steaming from a roadside warung, and waves on a beach no postcard ever
captured. One concrete day, one country.

## How it works

1. The line is validated before writing: one line, 1 to 280 characters,
   not only whitespace, no tabs or control characters, no leading or
   trailing whitespace.
2. It is written to `entry.txt` with a trailing newline.
3. The file is re-read and verified byte-for-byte against the validated
   line, so what the judge reads is exactly what was checked.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
