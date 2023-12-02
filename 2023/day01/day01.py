#!/usr/bin/env python3


from pathlib import Path
from pprint import pprint

input_file = Path(__file__).parent / "input.txt"

with input_file.open() as fh:
    data = [line.strip() for line in fh]

sum = 0
for item in data:
    arr = [c for c in item if c.isdigit()]
    value = int(arr[0] + arr[-1])
    sum += value
    print(f" {item}, {arr}, {value=}  {sum=}")


print(f"{sum=}")
