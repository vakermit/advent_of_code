#!/usr/bin/env python3


from pathlib import Path
from pprint import pprint


def vadd(a, b):
    return tuple(x1 + x2 for x1, x2 in zip(a, b))


def neigbors(point):
    for offset in [(-1, 0, 0), (1, 0, 0), (0, -1, 0), (0, 1, 0), (0, 0, -1), (0, 0, 1)]:
        yield vadd(point, offset)


def enclosed(point, data):
    for n in neigbors(point):
        if n not in data:
            return False
    return True


with (Path(__file__).parent / "input.txt").open() as fh:
    data = [tuple(map(int, (line.strip().split(",")))) for line in fh]

# pprint(data)

# print("\n\n\n", vadd((3, 3, 3), (-1, 0, 0)))

count = 0
for d in data:
    for n in neigbors(d):
        if n not in data:
            count += 1

ans = count
print(f"part1 = {ans}")  # 3586

count = 0
for d in data:
    for n in neigbors(d):
        if n not in data and not enclosed(n, data):
            count += 1

ans2 = count
print(f"part2 = {ans2}")
