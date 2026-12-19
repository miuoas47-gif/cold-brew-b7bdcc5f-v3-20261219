# The 3-Minute Barista Cold Brew Concentrate Formula

[![make.fun competition](https://img.shields.io/badge/make.fun-u--bryanphan--the--3--minute--barista--cold--brew--b7bdcc5f-blue)](https://make.fun/competitions/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![GitHub repo](https://img.shields.io/badge/GitHub-miuoas47--gif%2Fcold--brew--b7bdcc5f--v3--20261219-black)](https://github.com/miuoas47-gif/cold-brew-b7bdcc5f-v3-20261219)

A tiny program that writes one precise home cold brew concentrate recipe:
100g coarse coffee to 500g cold filtered water (1:5), an 18-hour fridge
steep, double filtering without squeezing the grounds, and a 1:2 dilution
over ice.

## Run it

```sh
python3 main.py
```

This writes the recipe to `/output/entry.txt`. Set `OUTPUT_DIR` (or
`MAKEFUN_OUTPUT_DIR`) to write `entry.txt` to a different directory:

```sh
OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

No dependencies beyond the Python 3 standard library, and no network access.

---

Built for [make.fun](https://make.fun/?ref=6gvkzysc)
