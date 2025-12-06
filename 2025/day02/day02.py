#!/usr/bin/env python3

import re

from pathlib import Path
from pprint import pprint

pattern1 = re.compile(r"^(\d+?)\1$")
pattern2 = re.compile(r"^(\d+?)\1+$")

input_file = Path(__file__).parent / "input.txt"

data = []
with input_file.open() as fh:
    for pair in fh.readline().strip().split(","):
        data.append(tuple(map(int, pair.split("-")))) 

print(data)

part1 = 0
part2 = 0
for start, end in data:
    print(f"Start: {start}, End: {end}")    
    for i in range(start, end + 1):
        if pattern1.match(str(i)):
            print((f"{i} matches part 1"))
            part1 += i
        if pattern2.match(str(i)):
            print((f"{i} matches part 2"))
            part2 += i
    print("----\n\n")   

print(f"Part 1: {part1}")
print(f"Part 2: {part2}")
