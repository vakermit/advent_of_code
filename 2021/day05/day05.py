#!/usr/bin/env python3

from collections import defaultdict
from pathlib import Path
from pprint import pprint
import re

vents = defaultdict(lambda : defaultdict(int))
counted = set()
count = 0
rex = re.compile(r'(\d+),(\d+)\s+->\s+(\d+),(\d+)')    # 535,654 -> 37,654
with ( Path(__file__).parent / 'input.txt' ).open() as fh:
    for line in fh:
        if match := rex.match(line):
            x1,y1,x2,y2 = [int(n) for n in match.groups()]
            if x1==x2 or y1==y2:
                print(f'{x1=},{y1=},{x2=},{y2=}')
                xa = min(x1,x2)
                xb = max(x1,x2)
                ya = min(y1,y2)
                yb = max(y1,y2)
                for x in range(xa,xb+1):
                    for y in range(ya,yb+1):
                        vents[x][y] += 1
                        if vents[x][y] > 1 and f'{x},{y}' not in counted:
                            counted.add(f'{x},{y}')
                            count=count+1 
        else:
            print(f'###### failed to match line {line}')

pprint(vents)
print(count)