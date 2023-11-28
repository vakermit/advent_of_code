#!/usr/bin/env python3

from pathlib import Path
from pprint import pprint

# pip3 install z3-solver
from z3 import Int, Solver

def process(data):
    return [i for i in data.split()]

ssd=[]
with ( Path(__file__).parent / 'input.txt' ).open() as fh:
    for line in fh:
        sample, display = line.strip().split('|')
        ssd.append((process(sample),process(display)))

total = 0
for sample, display in ssd:
    total += sum([1 for i in display if len(i) in [2,3,4,7] ])

print(total)

