#!/usr/bin/env python3


from pathlib import Path
from pprint import pprint

from functools import reduce
import operator


def product(a):
    return reduce(operator.mul, a, 1)


def trunclist(l, v):
    new = []
    for i in l:
        new.append(i)
        if i >= v:
            break
    return new


class Grid:
    def __init__(self, grid):
        self.grid = grid
        self.height = len(grid)
        self.width = max(len(i) for i in grid)

    def row(self, y):
        return self.grid[y]

    def column(self, x):
        return [r[x] for r in self.grid]

    def is_edge(self, x, y):
        return x == 0 or x == (self.width - 1) or y == 0 or y == (self.height - 1)

    def directions(self, x, y):
        row = self.row(y)
        col = self.column(x)
        top = col[:y][::-1]
        right = row[x + 1 :]
        bottom = col[y + 1 :]
        left = row[:x][::-1]
        return (top, right, bottom, left)

    def is_visible(self, x, y):
        if self.is_edge(x, y):
            return True

        val = self.grid[y][x]
        return any(max(d) < val for d in self.directions(x, y))

    def visible(self):
        results = []
        for y in range(self.height):
            for x in range(self.width):
                if self.is_visible(x, y):
                    results.append((x, y))
        return results

    def view_dist_at(self, x, y):
        if self.is_edge(x, y):
            return 0

        val = self.grid[y][x]
        return product([len(trunclist(d, val)) for d in self.directions(x, y)])

    def view_distances(self):
        results = []
        for y in range(self.height):
            for x in range(self.width):
                dist = self.view_dist_at(x, y)
                if dist > 0:
                    results.append((dist, x, y))

        return results


data = []
with (Path(__file__).parent / "input.txt").open() as fh:
    for line in fh:
        data.append([int(i) for i in line.strip()])

grid = Grid(data)

visible = grid.visible()


ans = len(visible)
print(f"part1 = {ans}")

views = grid.view_distances()
views.sort()

ans2 = views[-1][0]
print(f"part2 = {ans2}")
