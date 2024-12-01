#!/usr/bin/env python3


from pathlib import Path
from pprint import pprint

from collections import Counter

input_file = Path(__file__).parent / "input.txt"

with input_file.open() as fh:
    data = [line.strip().split() for line in fh]
    l1 = [int(d[0]) for d in data] 
    l2 = [int(d[1]) for d in data] 

s1 =sorted(l1) 
s2 =sorted(l2) 

sum=0
for a,b in zip(s1,s2):
    sum += abs(a-b)

print(f'part1 {sum=}')

c2 = Counter(l2)

sum2=0
for a in l1:
    # print(f'    {a=}  {c2[a]}')
    sum2 += a * c2[a]

print(f'part2 {sum2=}')