#!/usr/bin/env python3

from pathlib import Path
from pprint import pprint
import re

def oxy(zeros, ones):
    if zeros == ones:
        return '1'
    return str(int(ones > zeros))

def co2(zeros, ones):
    if zeros == ones:
        return '0'
    return str(int(ones < zeros))



def cull(data, pos, func):
    if len(data) <= 1:
        return data[0]
    if pos >= len(data[0]):
        print("***** over flow ******")
        return None
    col = list(zip(*data))[pos]
    zeros = col.count('0')
    ones = col.count('1')
    keep = func(zeros, ones)
    new_data = [s for s in data if s[pos] == keep]
    print(pos, zeros, ones, keep, len(new_data))
    return cull(new_data,pos+1,func)

with ( Path(__file__).parent / 'input.txt' ).open() as fh:
  diag = [i.strip() for i in  fh ]

oxygen = cull(diag,0,oxy)
scrubber = cull(diag,0,co2)

print(oxygen, scrubber)

onum = int(oxygen,2)
snum = int(scrubber,2)

print(onum,snum, onum * snum)

