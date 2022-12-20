#!/usr/bin/env python3

# import sys
import re


from pathlib import Path
from pprint import pprint
from collections import defaultdict

import z3
### install by
#  brew install z3 
#  pip install z3-solver

print(f"z3 version {z3.get_version_string()}")

regex_input = re.compile(r"Sensor at x=([-\d]+), y=([-\d]+): closest beacon is at x=([-\d]+), y=([-\d]+)")


def z3_abs(val):
    return z3.If(val >= 0, val, -1 * val)


def z3_distance(x1, y1, x2, y2):
    return z3_abs(x1 - x2) + z3_abs(y1 - y2)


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

    def constraint(self, x, y):
        cx = self.x
        cy = self.y
        r = self.radius

        print(f"\t\t constraint {r}  {cx}, {cy}")
        return r < z3_distance(x, y, cx, cy)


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

    def add_constraints(self, solver, x, y):
        for count, sensor in enumerate(self.sensors.values()):
            solver.add(sensor.constraint(x, y))
            # if count == 1:
            #     break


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


# ans = 4000000 * x + y

# print(f"part2 = {ans}")  # 13784551204480

x = z3.Int("x")
y = z3.Int("y")

# x = z3_abs(2 - y)
s = z3.Solver()
s.add(x > 0)
s.add(y > 0)
s.add(x <= bounds)
s.add(y <= bounds)
m.add_constraints(s, x, y)
print("Check: ", s.check())
m = s.model()
print(m)
