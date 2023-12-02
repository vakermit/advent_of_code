#!/usr/bin/env python3

import hashlib

from pathlib import Path

# from pprint import pprint

input_file = Path(__file__).parent / "input.txt"

with input_file.open() as fh:
    data = fh.read().strip()

# test data
# data = "abcdef"
# num = 609043

num = 0
while True:
    num += 1
    result = hashlib.md5(f"{data}{num}".encode()).hexdigest()

    if num % 500000 == 0:
        print(f"{data} {num} {result}")

    if result.startswith("000000"):
        ans2 = num
        break

    if result.startswith("00000"):
        ans1 = num

print(f"part 1 found = {ans1}")
print(f"part 2 found = {ans2}")
