#!/usr/bin/env python3

# import sys
import re


from pathlib import Path
from pprint import pprint
from collections import defaultdict


# sys.path.insert(0, Path(__file__).parent.parent.parent / "lib")
from ranges import Range, RangeSet

from tqdm import tqdm


regex_input = re.compile(r"Sensor at x=([-\d]+), y=([-\d]+): closest beacon is at x=([-\d]+), y=([-\d]+)")


empty_range = RangeSet("(0,0)")

# r = RangeSet(Range(1, 8), Range(11, 13), Range(20, 33))
# print(len(r))

# r.discard(Range(3, 23))

# print(r)
# print(len(r))


class Beacon:
    def __init__(self, x, y, map=None):
        self.x = x
        self.y = y
        self.map = map

    def coords(self):
        return (self.x, self.y)


class Sensor:
    def __init__(self, x, y, beacon, map=None):
        self.x = x
        self.y = y
        self.beacon = beacon
        self.map = None
        self.radius = self.distance(*beacon.coords())

    def coords(self):
        return (self.x, self.y)

    def distance(self, x, y):  # manhattan style
        return abs(y - self.y) + abs(x - self.x)

    def covered(self, x, y):
        return self.distance(x, y) <= self.radius

    def r_at_y(self, y):
        return max(0, self.radius - abs(y - self.y))

    def bounds_at_y(self, y):
        r = self.r_at_y(y)
        if r > 0:
            return Range(self.x - r, self.x + r)
        return empty_range.copy()


class Map:
    def __init__(self):
        self.beacons = {}
        self.sensors = {}
        self.lookup_beacons = defaultdict(dict)
        self.lookup_sensors = defaultdict(dict)

    def add_sensor(self, sensor):
        sensor.map = self
        x = sensor.x
        y = sensor.y
        self.sensors[(x, y)] = sensor
        self.lookup_sensors[y][x] = sensor
        self.add_beacon(sensor.beacon)

    def add_beacon(self, beacon):
        beacon.map = self
        x = beacon.x
        y = beacon.y
        self.beacons[(x, y)] = beacon
        self.lookup_beacons[y][x] = beacon

    def has_beacon(self, x, y):
        return x in self.lookup_beacons[y]

    def line(self, y):
        r = empty_range.copy()
        for s in self.sensors.values():
            r.add(s.bounds_at_y(y))
        return r

    def beacons_at_y(self, y):
        r = empty_range.copy()
        for x, b in self.lookup_beacons[y].items():
            print(f"{x=}")
            r.add(Range(f"[{x},{x}]"))
        return r


m = Map()
with (Path(__file__).parent / "input.txt").open() as fh:
    for line in fh:
        if match := regex_input.match(line.strip()):
            sx, sy, bx, by = map(int, match.groups())
            b = Beacon(bx, by)
            s = Sensor(sx, sy, b)
            # print(f"{sx}, {sy}, {bx}, {by}   {s.radius=}")
            m.add_sensor(s)
        else:
            print(f"parse error for line {line}")

print("\n\n")

# bounds = 20
bounds = 4000000

for y in tqdm(range(bounds + 1)):
    scan = RangeSet(Range(0, bounds))
    ly = m.line(y)

    found = scan.discard(ly)
    if len(scan) > 0:
        break
else:
    print("Failed to find!")
    exit()

print(f"{scan=}")
print(f"{y=}")

result = scan.as_list()
print(f"{result=}")
# ans = sum(x > 0 for x in output if x != "B")
x = result[0]

print(f"{x=} {y=}")

ans = 4000000 * x + y

print(f"part2 = {ans}")  # 13784551204480
