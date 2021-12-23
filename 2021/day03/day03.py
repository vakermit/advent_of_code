#!/usr/bin/env python3

from pathlib import Path
import re

with ( Path(__file__).parent / 'input.txt' ).open() as fh:
  diag = [i.strip() for i in  fh ]

gamma = ''
epsilon = ''
for col in zip(*diag):
    zeros = col.count('0')
    ones = col.count('1')
    if ones > zeros:
        gamma   += '1'
        epsilon += '0'
    elif zeros > ones:
        gamma += '0'
        epsilon += '1'
    else:
        print('******** tie *********')
    print(f'{zeros} {ones} {gamma} {epsilon}')

gnum = int(gamma,2)
enum = int(epsilon,2)
prod = gnum * enum

print(f'{gamma} = {gnum}')
print(f'{epsilon} = {enum}')
print(f'{prod=}')



