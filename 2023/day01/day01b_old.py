#!/usr/bin/env python3

import re

from pathlib import Path
from pprint import pprint


input_file = Path(__file__).parent / "input.txt"

with input_file.open() as fh:
    data = [line.strip() for line in fh]

digits = "one,two,three,four,five,six,seven,eight,nine".split(",")
rdigits = [d[::-1] for d in digits]

redigits = re.compile("(" + ("|".join(digits)) + ")")
rerdigits = re.compile("(" + ("|".join(rdigits)) + ")")

sum = 0
for item in data:
    temp = item[::]

    for d in redigits.findall(item):
        n = digits.index(d) + 1
        temp = temp.replace(d, str(n), 1)
        break

    temp = temp[::-1]

    for d in rerdigits.findall(temp):
        n = rdigits.index(d) + 1
        temp = temp.replace(d, str(n), 1)
        break

    temp = temp[::-1]

    arr = [c for c in temp if c.isdigit()]
    value = int(arr[0] + arr[-1])
    sum += value
    print(f" {item}, {temp}, {arr}, {value=}  {sum=}")


print(f"{sum=}")
