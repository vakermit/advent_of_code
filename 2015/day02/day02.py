#!/usr/bin/env python3


from pathlib import Path
from pprint import pprint

input_file = Path(__file__).parent / "input.txt"

with input_file.open() as fh:
    data = [[int(i) for i in line.strip().split("x")] for line in fh]

# pprint(data)

total = 0
for dim in data:
    l, w, h = dim
    sides = [l * w, w * h, h * l]
    sides.sort()
    area = sum(a * b for a, b in zip(sides, [3, 2, 2]))
    print(f"{dim} {sides} {area}")
    total += area

print(f"part 1 ans={total}")


ribbon = 0
for dim in data:
    l, w, h = dim
    dim.sort()
    rib_len = sum(a * b for a, b in zip(dim[0:2], [2, 2]))
    vol = l * w * h
    ribbon += rib_len + vol
    print(f"{dim} {rib_len} {vol}")

print(f"part 2 ans={ribbon}")
