#!/usr/bin/env python3

import re
from pathlib import Path
from pprint import pprint

rex = re.compile('fold\s+along\s+([xy])=(\d+)')

def fold_point(point, fold):
    x,y = point
    axis, value = fold
    if axis == 'y':
        return (x, value - abs(value-y))
    elif axis=='x':
        return (value - abs(value-x),y)
    else:
        raise Exception(f'unknown fold axis {axis}')



points=[]
folds=[]
with ( Path(__file__).parent / 'input.txt' ).open() as fh:
    for line in (i.strip() for i in fh):
        print(line)
        if ',' in line:
            points.append(tuple([int(i) for i in line.split(',')]))
        elif match:=rex.match(line):
            axis, value = match.groups()
            folds.append( (axis, int(value)) )

# print(points)
# print(folds)

for count, fold in enumerate(folds):
    new = [fold_point(p,fold) for p in points]
    points = list(set(new))
    print(count+1, len(points))

print(points)

maxx = max([x for x,y in points]) + 1
maxy = max([y for x,y in points]) + 1

print('\n\n')
for y in range(maxy):
    for x in range(maxx):
        mark = '#' if (x,y) in points else ' '
        print(mark,end='')
    print()