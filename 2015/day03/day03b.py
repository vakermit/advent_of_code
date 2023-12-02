#!/usr/bin/env python3


from pathlib import Path
from pprint import pprint

input_file = Path(__file__).parent / "input.txt"

with input_file.open() as fh:
    data = fh.read().strip()


class Santa:
    def __init__(self, houses, x=0, y=0):
        self.pos = (x, y)
        self.houses = houses
        self.deliver()

    def deliver(self):
        pos = self.pos
        if pos in houses:
            self.houses[pos] += 1
        else:
            self.houses[pos] = 1

    def move(self, c):
        x, y = self.pos
        if c == "<":
            x -= 1
        elif c == ">":
            x += 1
        elif c == "^":
            y -= 1
        elif c == "v":
            y += 1

        newpos = (x, y)
        # print(f"{self.pos} {c} {newpos}")
        self.pos = newpos

        self.deliver()


houses = {}
santa = Santa(houses)
robo_santa = Santa(houses)

print(houses)

for i, c in enumerate(data):
    if i % 2 == 0:
        santa.move(c)
    else:
        robo_santa.move(c)


print(f" ans = {len(houses)}")
