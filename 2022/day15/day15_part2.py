#!/usr/bin/env python3

import re

from pathlib import Path
from pprint import pprint

regex_input = re.compile(r"Sensor at x=([-\d]+), y=([-\d]+): closest beacon is at x=([-\d]+), y=([-\d]+)")


class Beacon:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def coords(self):
        return (self.x, self.y)


class Sensor:
    def __init__(self, x, y, beacon):
        self.x = x
        self.y = y
        self.beacon = beacon
        self.radius = self.distance(*beacon.coords())

    def coords(self):
        return (self.x, self.y)

    def distance(self, x, y):  # manhattan style
        return abs(y - self.y) + abs(x - self.x)

    def covered(self, x, y):
        return self.distance(x, y) <= self.radius

    def r_at_y(self, y):
        return max(0, self.radius - abs(y - self.y))


def has_beacon(x, y, beacons):
    for b in beacons:
        if b.x == x and b.y == y:
            return True
    return False


def find_missing_beacon(border, beacons, sensors):
    for y in range(0, border + 1):
        for x in range(0, border + 1):
            if has_beacon(x, y, beacons):
                continue

            count = 0
            for s in sensors:
                if s.covered(x, y):
                    count += 1
                    break
            else:
                return (x, y)

    return None


sensors = []
beacons = []
with (Path(__file__).parent / "input.txt").open() as fh:
    for line in fh:
        if match := regex_input.match(line.strip()):
            sx, sy, bx, by = map(int, match.groups())
            b = Beacon(bx, by)
            s = Sensor(sx, sy, b)
            # print(f"{sx}, {sy}, {bx}, {by}   {s.radius=}")
            sensors.append(s)
            beacons.append(b)
        else:
            print(f"parse error for line {line}")

print("\n\n")

border = 4000000

bx, by = find_missing_beacon(border, beacons, sensors)

print(f"{bx} {by}")

ans = bx * border + by

print(f"part2 = {ans}")
