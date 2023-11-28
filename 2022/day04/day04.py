#!/usr/bin/env python3


from pathlib import Path
from pprint import pprint

count = 0
part2_count = 0
data = []
with (Path(__file__).parent / "input.txt").open() as fh:
    for line in fh:
        elves = line.strip().split(",")
        tmp = []
        for e in elves:
            start, end = e.split("-")
            tmp.append(set(range(int(start), int(end) + 1)))
        data.append(tmp)
        if tmp[0].issubset(tmp[1]) or tmp[1].issubset(tmp[0]):
            count += 1
        if tmp[0].intersection(tmp[1]):
            part2_count += 1

print(f"part 1 {count=}")
print(f"part 2 {part2_count=}")
