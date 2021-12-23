#!/usr/bin/env python3

from pathlib import Path
from pprint import pprint

def adj(basin, x, y):
    for ox,oy in [(-1,0),(1,0),(0,-1),(0,1)]:
        try:
            cx = x + ox
            cy = y +oy
            if (cx<0) or (cy<0):
                continue
            a = basin[cy][cx]
            yield a
        except:
            continue

basin=[]
with ( Path(__file__).parent / 'input.txt' ).open() as fh:
    for line in fh:
        basin.append([int(i) for i in line.strip()] )

# for i in basin:
    # print(i)

risk = 0
for y, row in enumerate(basin):
    for x, value in enumerate(row):
        adjlist = list(adj(basin,x,y))
        lp = min(adjlist)
        if value < lp:
            print(f'low point: {value=} {x=} {y=} {lp=} {adjlist}')
            risk += value + 1

print(f'{risk=}')

