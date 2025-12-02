#!/usr/bin/env python3


from pathlib import Path
from pprint import pprint

input_file = Path(__file__).parent / "input.txt"

with input_file.open() as fh:
    data = [int(line.strip().replace("L","-").replace("R","")) for line in fh]

# print(data)

dial_size = 100 # 0-99 on the dial  
current=50

part1 = 0
part2 = 0
for val in data:
    sign, val = val // abs(val), abs(val)
    old = current

    # flip 
    current = (current * sign) % dial_size

    div, new = divmod(current + val, dial_size)
    part2 += div

    # unflip 
    current = (new * sign) % dial_size

    print(f'{val:>10}  {current:>5} --> {new:>5}   {div:>5}  {part1:>10}  {part2}')
    if new == 0:
        part1 += 1


print(f"count of times dial hits 0: {part1}")
print(f"count of times dial passes 0: {part2}")