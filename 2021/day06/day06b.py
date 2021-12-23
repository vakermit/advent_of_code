#!/usr/bin/env python3

from pathlib import Path
from pprint import pprint
from collections import Counter

def next_day(fish):
    new = fish[0]
    out = fish[1:] + [new]
    out[6] += new
    return out

with ( Path(__file__).parent / 'input.txt' ).open() as fh:
    raw_fish = [int(i) for i in fh.readline().strip().split(',')]

count_fish = Counter(raw_fish)

# construct a 0-8 array / list with each position representing count of fish of that age
fish = [ count_fish[i] for i in range(9) ]

for i in range(256):
    fish = next_day(fish)
    print(i,sum(fish))