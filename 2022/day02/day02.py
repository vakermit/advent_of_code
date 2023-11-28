#!/usr/bin/env python3


from pathlib import Path
from pprint import pprint

scores = [  # Rock,   Paper    Scissors
    ("rock", [3, 0, 6]),
    ("paper", [6, 3, 0]),
    ("scissors", [0, 6, 3]),
]


with (Path(__file__).parent / "input.txt").open() as fh:
    data = [line.strip().split() for line in fh]

# part 1
s = 0
for p1, p2 in data:
    n1 = "ABC".index(p1)
    n2 = "XYZ".index(p2)
    # print(f"{p1} {p2}  {n1}-{scores[n1][0]} {n2}-{scores[n2][0]} {s} = {n1+1} {scores[n1][1][n2]}")
    s += (n2 + 1) + scores[n2][1][n1]

print("part1 = ", s)

# part2
s = 0
for p1, p2 in data:
    n1 = "ABC".index(p1)
    r = "XYZ".index(p2)
    rv = r * 3
    n2 = scores[n1][1].index(rv)
    n2 = [i[1][n1] for i in scores].index(rv)
    # print(f"{p1} {p2} {n1}-{scores[n1][0]} {r} {rv} {n2}-{scores[n2][0]} {s} = {n2+1} {scores[n2][1][n1]}")
    s += (n2 + 1) + scores[n2][1][n1]

print("part2 = ", s)
