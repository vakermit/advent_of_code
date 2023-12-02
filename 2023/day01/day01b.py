#!/usr/bin/env python3

import re

from pathlib import Path

# from pprint import pprint


input_file = Path(__file__).parent / "input.txt"

with input_file.open() as fh:
    data = [line.strip() for line in fh]

word_digits = "one,two,three,four,five,six,seven,eight,nine".split(",")
digits = [str(i) for i in range(1, 10)]
# rdigits = [d[::-1] for d in digits]

redigits = re.compile("(" + ("|".join(digits + word_digits)) + ")")
# rerdigits = re.compile("(" + ("|".join(rdigits)) + ")")

#  issue was that  eightwo   share the t.....   answer would be 82  not 8wo  ###

sum = 0
for item in data:
    found = []
    for i in range(len(item)):
        if m := redigits.match(item[i:]):
            term = m.group(0)
            if term in word_digits:
                term = str(word_digits.index(term) + 1)
            found.append(term)

    value = int(found[0] + found[-1])
    sum += value
    print(f" {item}, {found}, {value=}  {sum=}")


print(f"{sum=}")
