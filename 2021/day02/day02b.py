#!/usr/bin/env python3

import re

with open('day02/input.txt') as fh:
  directions = fh.readlines() 

cmd = 'up down forward'.split()
rex = re.compile(f"({'|'.join(cmd)})\s+(\d+)")

hort=0
depth=0
aim=0
for d in directions:
    if match:=rex.match(d):
        (dir, num) = match.groups()
        num = int(num)
        if dir == 'down':
          aim += num
        elif dir == 'up':
          aim -= num
        elif dir == 'forward':
          hort += num
          depth += aim * num
        print(f'{dir} . {num} {hort=} {depth} {aim}')

print(hort * depth)
