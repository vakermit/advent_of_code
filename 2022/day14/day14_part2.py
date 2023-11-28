#!/usr/bin/env python3


from pathlib import Path
from pprint import pprint

from collections import defaultdict


class Grid:
    def __init__(self, width, height, floor=None, source=None, chars=None, margin=5):
        self.floor = height + 2
        width = self.width = width + margin
        height = self.height = height + margin
        if not chars:
            chars = {"air": ".", "stone": "#", "source": "+", "sand": "o"}
        self.chars = chars
        air = chars["air"]
        self.grid = defaultdict(dict)

        if not source:
            source = (500, 0)

        self.source = source
        self.put(source, chars["source"])

    def get(self, p):
        x, y = p
        try:
            return self.grid[y][x]
        except KeyError:
            if y == self.floor:
                return self.chars["stone"]
            return self.chars["air"]

    def put(self, p, v):
        x, y = p
        self.grid[y][x] = v

    def draw_line(self, p1, p2):
        x1, y1 = p1
        x2, y2 = p2

        stone = self.chars["stone"]
        if x1 == x2:
            y1, y2 = min(y1, y2), max(y1, y2)
            for y in range(y1, y2 + 1):
                self.grid[y][x1] = stone
        elif y1 == y2:
            x1, x2 = min(x1, x2), max(x1, x2)
            for x in range(x1, x2 + 1):
                self.grid[y1][x] = stone
        else:
            # its a line folks :)
            sx1, sx2 = min(x1, x2), max(x1, x2)
            m = (y2 - y1) / (x2 - x1)
            b = y1 - (m * x1)
            for x in range(sx1, sx2):
                y = int(m * x + b)  # better aliasing if used for real
                self.grid[y][x] = stone

    def draw_path(self, path):
        for a, b in zip(path[:-1], path[1:]):
            self.draw_line(a, b)

    def draw_paths(self, paths):
        for path in paths:
            self.draw_path(path)

    def view(self, p1=None, p2=None):
        if not p1:
            p1 = (0, 0)
        if not p2:
            p2 = (self.width - 2, self.height - 2)

        x1, y1 = p1
        x2, y2 = p2
        x1, x2 = min(x1, x2), max(x1, x2)
        y1, y2 = min(y1, y2), max(y1, y2)

        for y in range(y1, y2 + 1):
            for x in range(x1, x2 + 1):
                print(self.get((x, y)), end="")
            print()

    def drop_sand(self, source=None):
        if not source:
            source = self.source

        if self.get(source) == self.chars["sand"]:
            return None

        air = self.chars["air"]
        x, y = source
        while True:
            if y >= (self.height - 3):
                return None
            for p in [(x, y + 1), (x - 1, y + 1), (x + 1, y + 1)]:
                if self.get(p) == air:
                    x, y = p
                    break
            else:
                np = (x, y)
                self.put(np, self.chars["sand"])
                return np


paths = []
with (Path(__file__).parent / "input.txt").open() as fh:
    for line in fh:
        path = []
        for item in line.strip().split(" -> "):
            path.append(tuple(map(int, item.split(","))))
        paths.append(path)

# pprint(paths)
maxx = max(point[0] for path in paths for point in path)
maxy = max(point[1] for path in paths for point in path)

# print(maxx, maxy)

g = Grid(maxx, maxy)
g.draw_paths(paths)

count = 1
while True:
    coords = g.drop_sand()
    if not coords:
        break
    count += 1
    # print(coords)

g.view((492, 0), (505, 12))

ans = count - 1

print(f"part2 = {ans}")
