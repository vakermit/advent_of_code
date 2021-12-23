#!/usr/bin/env python3

from pathlib import Path
from pprint import pprint

with ( Path(__file__).parent / 'input.txt' ).open() as fh:
    crabs = [int(i) for i in fh.readline().strip().split(',')]

# test data
# crabs = [16,1,2,0,4,2,7,1,2,14]

def dsum(n):
    return (n+1) * n // 2


max_x = max(crabs)
min_x = min(crabs)
middle = (max_x + min_x) // 2
mdist =  max( middle - min_x, max_x - middle)
start = middle - mdist
end =  middle + mdist 

min_fuel = None
mark=None
for center in range(start,end):
    fuel = 0
    for x in crabs:
        d = abs(center-x)
        f = dsum(d)
        fuel+=d
        # if center==2:
        #     print(f'{x=} {d} {f} {fuel}')
    if not min_fuel or fuel < min_fuel:
        min_fuel = fuel
        mark = center

print(min_fuel, mark)

