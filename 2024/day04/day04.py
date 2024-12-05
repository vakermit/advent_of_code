#!/usr/bin/env python3

from pathlib import Path
from pprint import pprint

import numpy as np
import re

xmas=re.compile("XMAS")
samx=re.compile("SAMX")

def count_match(arr):
    text=''.join(arr)
    if len(text)<3:
        return 0
    match  = xmas.findall(text)
    rmatch = samx.findall(text)
    # print(text, match, len(match), rmatch, len(rmatch))
    return len(match) + len(rmatch)


input_file = Path(__file__).parent / "input.txt"

with input_file.open() as fh:
    data = np.array( [[c for c in line.strip()] for line in fh] )

# pprint(data)
mx = len(data[0,:] )
print(f'{mx=}')

count = 0

print('row')
for row in data:   # rows
    count += count_match(row)

print('column')
for column in data.T:   # columns
    count += count_match(column)

print('diagnal')
for i in range(-2*mx, 2*mx):  # diagnal
    count += count_match(data.diagonal(i))
    count += count_match(np.fliplr(data).diagonal(i))
    # count += count_match(data.T.diagonal(i))   # bad flip

print(f'part 1 - {count=}')

height, width = data.shape

def get_(data,x,y):
    if x<0 or x>=width:
        return ''
    if y<0 or y>=height:
        return ''
    return data[x,y]

def get_diag(data,x,y):
    return [''.join([get_(data,x-1,y-1), get_(data,x,y), get_(data,x+1,y+1)]), ''.join([get_(data,x-1,y+1), get_(data,x,y), get_(data,x+1,y-1)]) ]


count=0


for coord in zip(*np.where(data=="A")):
    x,y = coord
    diags = get_diag(data,x,y)
    if len(diags[0]) + len(diags[1]) < 6:
        continue
    if diags[0] in 'SAM MAS' and diags[1] in 'SAM MAS':
        count += 1
        print(f'{coord}  ({x},{y}) {data[x,y]} {diags}')

print(f'part 2 {count=} ')