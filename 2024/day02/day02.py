#!/usr/bin/env python3


from pathlib import Path
from pprint import pprint

def is_safe(l):
    direction = None
    failures = []
    for i in range(1,len(l)):
        diff = l[i] - l[i-1] 
        if diff == 0:
            failures.append("no diff")
            continue
        change = diff // abs(diff)
        mag = abs(diff) 
        # print(f'{i} {l[i]} {l[i-1]}  {diff} {mag} {change}')
        if mag < 1 or mag > 3:
            failures.append("out of bounds")

        if not direction:
            direction = change
        else:
            if direction != change:
                failures.append('change of direction')

    return (not bool(failures) ), failures


input_file = Path(__file__).parent / "input.txt"

with input_file.open() as fh:
    data = [ [ int(i) for i in line.strip().split() ] for line in fh]

sum = 0
for levels in data:
    safe, reasons= is_safe(levels)
    print(f'{levels} {safe} {reasons}')
    if safe:
        sum += 1
    else:
        for i in range(len(levels)):
            cpy = levels.copy()
            del cpy[i]
            safe2, reasons2 = is_safe(cpy)
            if safe2:
                sum += 1
                break

print(f'part 1  {sum=}')