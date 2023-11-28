#!/usr/bin/env python3

from pathlib import Path
from pprint import pprint

points = (3,57,1197,25137)
match = '() [] {} <>'

rmatch = {i[0]:i[1] for i in match.split()}
match = {i[1]:i[0] for i in match.split()}
starts = ''.join(match.values())
ends = ''.join(match.keys())
points = {i: points[idx] for idx, i in enumerate(ends) } 

print(match)
print(starts)
print(ends)
print(points)

with ( Path(__file__).parent / 'input.txt' ).open() as fh:
    nav = [line.strip() for line in fh ]

print(nav)

error=[]
score = 0
for line,code in enumerate(nav):
    stack=[]
    for col, c in enumerate(code):
        if c in starts:
            stack.append(c)
        elif c in ends:
            retrieved = stack.pop()
            expected = match[c]
            if retrieved != expected: # corrupt
                err=(line,col,c, retrieved, expected)
                print(f'found error ', err)
                error.append(err)
                score += points[c]
                break
        else:
            print(f'unknown character {c}')
            quit()
    
    # incomplete lines
        
print(f'{score=}')
