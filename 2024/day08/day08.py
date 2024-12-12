#!/usr/bin/env python3

from pathlib import Path
from pprint import pprint
from collections import defaultdict
from itertools import combinations
import numpy as np

def add(a,b):
    ax,ay = a
    bx,by = b
    return (ax+bx,ay+by)

def mult(a,b):
    ax,ay = a
    bx,by = b
    return (ax*bx,ay*by)

input_file = Path(__file__).parent / "test_input.txt"

with input_file.open() as fh:
    data = np.array( [[ c for c in line.strip() ]  for line in fh] )

def out_of_bounds(x,y):
    height, width = data.shape
    return x < 0 or x >= width or y < 0 or y >= height

dishlist = defaultdict(list)
rdishlist = {} 
for coord in zip(*np.where(data != '.' )): 
    y,x = (a.item() for a in  coord )
    freq = data[y][x]
    coord = (x,y)
    # print(f'{freq} {coord} {x},{y}')
    dishlist[freq].append(coord)
    rdishlist[coord] = freq

print(data)

antinode = defaultdict(lambda: defaultdict(int))
for freq, dishes in dishlist.items():
    print(f'{freq} {dishes}')
    for a,b in combinations(dishes,2):
        ax,ay = a
        bx,by = b

        ax,bx = min(ax,bx), max(ax,bx)
        ay,by = min(ay,by), max(ay,by)

        ex = ( 2 * ax ) - bx
        ey = ( 2 * ay ) - by

        fx = (2 * bx) - ax
        fy = (2 * by) - ay

        e = ()
        f = ()
        if not out_of_bounds(ex,ey):
            e = (ex,ey)
            antinode[e][freq] += 1

        if not out_of_bounds(fx,fy):
            f = (fx,fy)
            antinode[f][freq] += 1

        print(f'        {a} {b} -> {e} {f}')

# pprint(antinode)
ans = len(antinode)

print(f'part 1 {ans= }')
