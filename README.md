# 3:41 a.m. by Her Pillow — She Heard Me First, Played Dead

[![make.fun · u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46](https://make.fun/badge/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46.svg)](https://make.fun/bounty/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46)
[![rank](https://make.fun/badge/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46/ponorogo/mosquito-3am-line/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46)
[![reward](https://make.fun/badge/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46/ponorogo/mosquito-3am-line/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46)

A one-line entry for the make.fun bounty: a single funny line of at most
100 characters, spoken by the mosquito that found its target at 3 a.m.,
naming the time, the place in the room, and where on the body it bit.
The angle is marital self-preservation: the wife hears the mosquito
first — and plays dead instead of warning her husband.
The program validates the line (one line, 1–100 characters, at most 140
bytes, all three required details present) and writes it to `entry.txt`
in the output directory.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

This writes `out/entry.txt`. Without `MAKEFUN_OUTPUT_DIR`, the program
writes to `/output/entry.txt`.

## Requirements

Python 3 (standard library only, no dependencies).

## License

MIT
