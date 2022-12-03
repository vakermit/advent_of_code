#!/usr/bin/env python3

from pathlib import Path
from pprint import pprint


data = []
data.append([])
with (Path(__file__).parent / "input.txt").open() as fh:
    for line in fh:
        line = line.strip()
        if not line:
            data.append([])
            continue
        data[-1].append(int(line))

# part1
print(max([sum(x) for x in data]))

# part2
print(sum(sorted([sum(x) for x in data])[-3:]))
