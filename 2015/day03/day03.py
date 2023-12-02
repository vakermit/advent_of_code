#!/usr/bin/env python3


from pathlib import Path
from pprint import pprint

input_file = Path(__file__).parent / "input.txt"

with input_file.open() as fh:
    data = fh.read().strip()

pos = (0, 0)
houses = {pos: 1}
print(houses)

for c in data:
    x, y = pos

    if c == "<":
        x -= 1
    elif c == ">":
        x += 1
    elif c == "^":
        y -= 1
    elif c == "v":
        y += 1

    newpos = (x, y)
    print(f"{pos} {c} {newpos}")
    if newpos in houses:
        houses[newpos] += 1
    else:
        houses[newpos] = 1

    pos = newpos


print(len(houses))
