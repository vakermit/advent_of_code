#!/usr/bin/env python3

from pathlib import Path

# from pprint import pprint
from collections import Counter


with (Path(__file__).parent / "input.txt").open() as fh:
    code_string = fh.read()


###  part 1
mycount = Counter(code_string)

print(mycount)

floor = mycount["("] - mycount[")"]

print(f"part one answer {floor=}")

### part 2
floor = 0
for i, c in enumerate(code_string):
    if c == "(":
        floor += 1
    elif c == ")":
        floor -= 1
    else:
        print(f"Bad character!!!! {c} ")
    if floor == -1:
        print(f"hit the basement on character position {i+1}")
        break

print(f"{floor=}")
