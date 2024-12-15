#!/usr/bin/env python3


from pathlib import Path
from pprint import pprint

import math
import re
from sympy import symbols, linsolve, Eq

button_pattern = re.compile(r'Button (?P<button>[AB])\: X\+(?P<x>\d+), Y\+(?P<y>\d+)')
prize_pattern = re.compile(r'Prize\: X\=(?P<x>\d+), Y\=(?P<y>\d+)')

input_file = Path(__file__).parent / "input.txt"

const = 10000000000000

with input_file.open() as fh:
    machines=[]
    tmp={}
    for line in fh:
        line = line.strip()
        if not line:
            machines.append(tmp)
            tmp = {}
        elif match := button_pattern.match(line):
            tmp[match['button'] ] = ( int(match['x']), int(match['y']))
        elif match := prize_pattern.match(line): 
            tmp['prize'] = ( int(match['x']) + const, int(match['y']) + const)

    machines.append(tmp)
        
total = 0
for m in machines:
    ax,ay = m['A']
    bx,by = m['B']
    px,py = m['prize']
    a,b = symbols("a b")
    ans = linsolve([ax*a + bx*b - px, ay*a+by*b-py],(a,b))
    print(ans)
    va, vb = (float(n) for n in list(ans)[0])
    if (va!=math.floor(va) or vb!=math.floor(vb)):
        continue
    va, vb = int(va), int(vb)
    cost = (3*va) + vb
    print(f'{va} {vb} {cost}')
    total += cost

print(f'part1 ans {total= }')





