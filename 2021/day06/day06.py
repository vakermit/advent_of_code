#!/usr/bin/env python3

from pathlib import Path
from pprint import pprint

def next_day(fish):
    count=0
    out=[]
    for f in fish:
        f -= 1
        if f < 0:
            f = 6
            count += 1
        out.append(f)
    return out + ( [8] * count )

with ( Path(__file__).parent / 'input.txt' ).open() as fh:
    fish = [int(i) for i in fh.readline().strip().split(',')]

for i in range(80):
    fish = next_day(fish)
    print(i,len(fish))