#!/usr/bin/env python3

from itertools import islice
from pathlib import Path
from pprint import pprint
import string


def chunk(arr_range, arr_size):
    arr_range = iter(arr_range)
    return iter(lambda: tuple(islice(arr_range, arr_size)), ())


with (Path(__file__).parent / "input.txt").open() as fh:
    data = [line.strip() for line in fh]

pri = " " + string.ascii_lowercase + string.ascii_uppercase

# part 1
score = 0
for sack in data:
    v = list(set(sack[: len(sack) // 2]) & set(sack[len(sack) // 2 :]))
    if len(v) > 1:
        print("issue", sack, v)
    score += pri.index(v[0])

print("part1 = ", score)

# part 2
score = 0
for a, b, c in chunk(data, 3):
    v = list(set(a) & set(b) & set(c))
    if len(v) > 1:
        print("issue", sack, v)
    score += pri.index(v[0])

print("part2 = ", score)
