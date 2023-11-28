#!/usr/bin/env python3

from collections import defaultdict
from pathlib import Path
from pprint import pprint
import re

def line_points(x1,y1,x2,y2):
    
    xdelta = 1 if x1==x2 else (x1-x2) // abs(x1-x2)
    ydelta = 1 if y1==y2 else (y1-y2) // abs(y1-y2)
    slope = None 

    if x1==x2:
        ya,yb  = min(y1,y2), max(y1,y2)
        for y in range(ya,yb+1):
            yield x1,y
    else:
        xa,xb = min(x1,x2), max(x1,x2)
        slope = (y1-y2) // (x1-x2)
        intercept = y1 - slope*x1
        for x in range(xa,xb+1):
            y = int(slope*x + intercept )
            yield x,y


vents = defaultdict(lambda : defaultdict(int))
counted = set()
count = 0
rex = re.compile(r'(\d+),(\d+)\s+->\s+(\d+),(\d+)')    # 535,654 -> 37,654
with ( Path(__file__).parent / 'input.txt' ).open() as fh:
    for line in fh:
        if match := rex.match(line):
            x1,y1,x2,y2 = [int(n) for n in match.groups()]
                # print(f'{x1=},{y1=},{x2=},{y2=}')
            for x,y in line_points(x1,y1,x2,y2):
                vents[x][y] += 1
                if vents[x][y] > 1 and f'{x},{y}' not in counted:
                    counted.add(f'{x},{y}')
                    count=count+1 
        else:
            print(f'###### failed to match line {line}')

# pprint(vents)
print(count)