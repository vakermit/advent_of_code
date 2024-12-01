#!/usr/bin/env python3

import re

from pathlib import Path

from pprint import pprint


re_digits = re.compile("([0-9]+)")
re_filter = re.compile("[0-9\.]")


def filter(x):
    return ''.join(list(set(re_filter.sub("", x))))


class Map:
    def __init__(self, grid, empty="."):
        self.grid = grid
        self.height = len(grid)
        self.width = max(len(row) for row in grid)
        self.empty = empty

    def get(self, x, y):
        if x < 0 or x >= self.width or y < 0 or y >= self.height:
            return self.empty
        try:
            return self.grid[y][x]
        except KeyError:
            return self.empty

    def adjacent(self, x, y):
        out = ""
        for k in (-1, 0, 1):
            for h in (-1, 0, 1):
                if h == 0 and k == 0:
                    continue
                out += self.get(x + h, y + k)
        return out

    def isgear(self, x, y):
        return self.get(x,y) == "*"


input_file = Path(__file__).parent / "test_input.txt"

with input_file.open() as fh:
    data = [line.strip() for line in fh]

map = Map([list(line) for line in data])


total = 0
for y, line in enumerate(data):
    for m in re_digits.finditer(line):
        x = m.start()
        end = m.end()
        num = int(m.group())
        special = ""
        for h in range(x, end):
            special += filter(map.adjacent(h, y))
        if special:
            total += num
        print(f"{y} {x} {end} {num} {special} ")

print(f"ans part1 {total=}")
