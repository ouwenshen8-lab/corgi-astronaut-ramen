# Corgi Astronaut Slurping Ramen in Zero Gravity

[![make.fun competition](https://make.fun/badge/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8.svg)](https://make.fun/c/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8)
[![rank](https://make.fun/badge/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8/ouwenshen8-lab/corgi-astronaut-ramen/rank.svg)](https://make.fun/c/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8)
[![reward](https://make.fun/badge/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8/ouwenshen8-lab/corgi-astronaut-ramen/reward.svg)](https://make.fun/c/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8)

Built for the make.fun bounty **"Corgi Astronaut Slurping Ramen in Zero Gravity"**:
https://make.fun/bounty/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8
(competition page: https://make.fun/c/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8)

Refined edition: a cheerful corgi in a white-and-orange astronaut suit with a
clear bubble helmet floats inside a cozy station cabin, slurping a weightless
spiral of ramen with chopsticks. A floating ramen cup, egg, narutomaki,
scallion rings and broth droplets drift around it, while Earth, a satellite
and the Milky Way fill the huge round window behind. Warm cabin light, a
paw-print mission patch, a tiny corgi plush in its own helmet, and a paw mug
complete the scene.

## Run

```sh
python3 -P -s main.py   # writes /output/entry.png (1024x1024 JPEG, <= 1 MiB)
```

`main.py` validates the shipped picture's JPEG markers, 1024x1024 frame size
and 1 MiB byte cap, copies `corgi.jpg` to `/output/entry.png`, then verifies
the written bytes by SHA-256. No network, no dependencies.

![The entry picture](corgi.jpg)
