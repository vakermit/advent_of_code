#!/usr/bin/env python3

from pathlib import Path
from pprint import pprint
from collections import Counter

rules={}
with ( Path(__file__).parent / 'input.txt' ).open() as fh:
    pattern=fh.readline().strip()
    for line in fh:
        if '->' in line:
            f,t = line.strip().split(' -> ')
            rules[f]=t

# print(pattern, rules)
for gen in range(10):
    new=pattern[0]
    for i,c in enumerate(pattern[1:]):
        lk = pattern[i] + c
        new += rules.get(lk,"") + c
    pattern = new

    # print(gen+1, new)

c = Counter(pattern).most_common()

print(c)
print(c[0][1] - c[-1][1])