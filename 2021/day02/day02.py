#!/usr/bin/env python3

import re

with open('day02/input.txt') as fh:
  directions = fh.readlines() 


pos = (0,0)

def go(h,d,pos):
    pos[0]+=h
    pos[1]+=d


cmd={'forward':lambda n,pos: go(n,0,pos),
     'down': lambda n,pos: go(0, n ,pos),
     'up': lambda n,pos: go(0,-1*n,pos),
     }

rex = re.compile(f"({'|'.join(cmd.keys())})\s+(\d+)")

pos=[0,0]
for d in directions:
    if match:=rex.match(d):
        (dir, num) = match.groups()
        func = cmd[dir]
        func(int(num),pos)
        print(f'{dir} . {num} {pos}')

print(pos[0]*pos[1])
