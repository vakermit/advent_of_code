#!/usr/bin/env python3

from  math import floor, log10
from pathlib import Path
from pprint import pprint
from collections import Counter
from functools import cache

@cache
def next_rock(rock):
    if rock==0:
       return (1,)

    digits = 1 + floor(log10(rock))

    if ((digits % 2) == 0):
       return divmod(rock, pow(10,digits // 2))

    return (rock * 2024,)

def gen(rocks):
    newrocks=Counter()
    for r in rocks:
        for nr in next_rock(r):
            newrocks[nr] += rocks[r]

    return newrocks

input_file = Path(__file__).parent / "input.txt"

rocks = Counter()
with input_file.open() as fh:
    data = [int(i) for i in fh.read().strip().split()]
for d in data:
   rocks[d] += 1
   
print(rocks)

for i in range(75):
    rocks = gen(rocks)
    if i == 24:
        ans1 = sum(rocks.values())
        print(f'part1 {ans1= }')

    # print(rocks)

ans2 = sum(rocks.values())


print(f'part2 {ans2= }')


