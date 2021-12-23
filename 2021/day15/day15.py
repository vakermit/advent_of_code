#!/usr/bin/env python3

from os import path
from pathlib import Path
from pprint import pprint

import networkx as nx

from colorama import Fore, Back, Style

def adj(grid, x, y):
    for ox,oy in [(-1,0),(1,0),(0,-1),(0,1)]:
    # for ox,oy in [(1,0),(0,1)]:
        try:
            cx = x + ox
            cy = y +oy
            if (cx<0) or (cy<0):
                continue
            a = grid[cy][cx]
            yield (cx, cy), a
        except:
            continue

map=[]
with ( Path(__file__).parent / 'input.txt' ).open() as fh:
    for line in fh:
        map.append([int(i) for i in line.strip()] )

g = nx.DiGraph()
for y, row in enumerate(map):
    for x, value in enumerate(row):
        for point, w in adj(map,x,y):
            g.add_edge((x,y),point,weight=w)

maxx = len(map[0])-1
maxy = len(map)-1

spath = nx.shortest_path(g,source=(0,0), target=(maxx,maxy),weight='weight')

for y, row in enumerate(map):
    for x, value in enumerate(row):
        if (x,y) in spath:
            print(Style.BRIGHT+Fore.GREEN,end='')
        print('',map[y][x],end='')
        print(Style.RESET_ALL,end='')
    print()

print('\n\n')
path_values = [ map[y][x] for x,y in spath[1:]]

print(spath)
print(path_values)
print(sum(path_values))



