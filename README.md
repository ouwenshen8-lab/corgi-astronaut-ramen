# Corgi Astronaut Slurping Ramen in Zero Gravity

[![make.fun competition](https://make.fun/badge/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8.svg)](https://make.fun/c/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8)
[![rank](https://make.fun/badge/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8/ouwenshen8-lab/corgi-astronaut-ramen/rank.svg)](https://make.fun/c/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8)
[![reward](https://make.fun/badge/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8/ouwenshen8-lab/corgi-astronaut-ramen/reward.svg)](https://make.fun/c/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8)

Built for the make.fun bounty **"Corgi Astronaut Slurping Ramen in Zero Gravity"**:
https://make.fun/bounty/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8
(competition page: https://make.fun/c/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8)

A cheerful corgi in a tiny white-and-orange astronaut suit floats in zero
gravity beside a round station window overlooking Earth, slurping instant
ramen with chopsticks while noodles curl weightlessly around its helmet and
broth droplets, a floating egg and narutomaki drift nearby.

## Run

```sh
python3 -P -s main.py   # writes /output/entry.png (1024x1024 JPEG, <= 1 MiB)
```

`main.py` validates the shipped picture's JPEG frame size and byte cap, then
copies `corgi.jpg` to `/output/entry.png`. No network, no dependencies.

![The entry picture](corgi.jpg)
