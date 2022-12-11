#!/usr/bin/env python3

import math

from pathlib import Path
from pprint import pprint


def vadd(a, b):
    return tuple(i + j for i, j in zip(a, b))


def vminus(a, b):
    return tuple(i - j for i, j in zip(a, b))


def vmult(a, s):
    return tuple(i * s for i in a)


def vscale(a):
    return tuple(i // abs(i) if i != 0 else 0 for i in a)


def dist(a, b):
    return math.sqrt(sum(pow(i - j, 2) for i, j in zip(a, b)))


def polar2rect(theta, r=1):
    return (int(r * math.cos(theta)), int(r * math.sin(theta)))


class Rope:
    def __init__(self, x, y, length=2):
        self.length = length
        self.pos = [(x, y) for _ in range(length)]
        self.hist = [[(x, y)] for _ in range(length)]

        ## up and right are positive
        self.directions = {d: polar2rect(i * math.pi / 2) for i, d in enumerate("RULD")}

    def move(self, direction, count=1):
        if count > 1:
            for _ in range(count):
                self.move(direction)
        else:
            v = self.directions[direction[0].upper()]
            head = self.pos[0] = vadd(self.pos[0], v)
            self.hist[0].append(head)

            for i in range(1, self.length):
                if dist(self.pos[i - 1], self.pos[i]) > 1.5:
                    curr = self.pos[i]
                    offset = vscale(vminus(self.pos[i - 1], self.pos[i]))
                    new = self.pos[i] = vadd(curr, offset)
                    # new = self.pos[i] = vadd(self.pos[i - 1], vmult(v, -1))
                    self.hist[i].append(new)

    def draw(self, size=5):
        for y in range(size - 1, -1, -1):
            for x in range(size):
                for i, p in enumerate(self.pos):
                    if p == (x, y):
                        if i == 0:
                            c = "H"
                            break
                        elif i == (self.length - 1):
                            c = "T"
                            break
                        else:
                            c = str(i)
                            break
                else:
                    c = "."
                print(f"{c:3}", end="")
            print()


with (Path(__file__).parent / "input.txt").open() as fh:
    data = [line.strip().split() for line in fh]

r = Rope(0, 0)
r.draw

for d, c in data:
    print(f"\n\n\n{d=} {c=}")
    r.move(d, int(c))
    # r.draw()

ans = len(set(r.hist[-1]))
print(f"part1 = {ans}")

r2 = Rope(0, 0, 10)

for d, c in data:
    print(f"\n\n\n{d=} {c=}")
    r2.move(d, int(c))
    r2.draw()

ans2 = len(set(r2.hist[-1]))
print(f"part2 = {ans2}")
