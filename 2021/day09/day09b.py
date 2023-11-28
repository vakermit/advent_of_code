#!/usr/bin/env python3

#!/usr/bin/env python3

import math

from pathlib import Path
from pprint import pprint

def chart_basin(basin_map,values, seen=None):
    if not seen:
        seen = set()

    for value in values:
        v,x,y = value
        if v==9 or value in seen:
            continue

        seen.add(value)
        chart_basin(basin_map, list(adj(basin_map,x,y)), seen)
    return seen 

    

def adj(basin_map, x, y):
    for ox,oy in [(-1,0),(1,0),(0,-1),(0,1)]:
        try:
            cx = x + ox
            cy = y +oy
            if (cx<0) or (cy<0):
                continue
            a = basin_map[cy][cx]
            yield a,cx,cy
        except:
            continue

basin_map=[]
with ( Path(__file__).parent / 'input.txt' ).open() as fh:
    for line in fh:
        basin_map.append([int(i) for i in line.strip()] )

# for i in basin:
    # print(i)

basins=[]
for y, row in enumerate(basin_map):
    for x, value in enumerate(row):
        adjlist = list(adj(basin_map,x,y))
        lp = min([i[0] for i in adjlist])
        if value < lp:
            print(f'low point: {value=} {x=} {y=} {lp=} {adjlist}')
            basin =  chart_basin(basin_map,adjlist)
            basins.append( (len(basin),x,y, value, basin ) )
            
result = math.prod([i[0] for i in sorted(basins,reverse=True)[0:3] ])

print(result)



