#!/usr/bin/env python3


from pathlib import Path
from pprint import pprint

with (Path(__file__).parent / "input.txt").open() as fh:
    data = [line.strip().split() for line in fh]

# pprint(data)

r = 1
reg_hist = [(1,)]


def cycle(r, inst):
    reg_hist.append((r, inst))


for inst in data:
    if inst[0] == "addx":
        cycle(r, inst)
        cycle(r, inst)
        r += int(inst[1])
    elif inst[0] == "noop":
        cycle(r, inst)
    else:
        raise Exception(f"unknown instruction {inst}")

# pprint(reg_hist)
# print(r)

ans = sum(i * reg_hist[i][0] for i in range(20, 230, 40))
print(f"part1 = {ans}\n\n")

crt = []

for cycle in range(1, 241):
    pos = (cycle % 40) - 1
    if abs(pos - reg_hist[cycle][0]) <= 1:
        print("#", end="")
    else:
        print(".", end="")

    if cycle % 40 == 0:
        print()

print("\n\npart2 = ZKJFBJFZ")
