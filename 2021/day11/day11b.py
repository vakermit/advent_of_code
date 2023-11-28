#!/usr/bin/env python3

from pathlib import Path
from pprint import pprint
from copy import deepcopy

from colorama import Fore, Back, Style

class Grid():
    def __init__(self,g,):
        self.grid = deepcopy(g)
        self.width = len(g[0])
        self.height = len(g)
        self.flash_history=[]

    def copy(self):
        return Grid(self.grid)

    def adj(self,x,y):
        for oy in (-1,0,1):
            for ox in (-1,0,1):
                if ox==0 and oy==0:
                    continue 
                cx = x + ox
                cy = y + oy
                if (0 <= cx < self.width) and (0 <= cy < self.height):
                    yield (cx,cy)

    def increment(self,x,y):
        # print(f'increment {x} {y}  {self.grid[y][x]}  {self.grid[y][x]+1}')
        self.grid[y][x]+=1
        if self.grid[y][x] > 9:
            self.flash(x,y)

    def reset(self,x,y):
        self.grid[y][x]=0

    def flash(self,x,y):
        # print('flash')
        if (x,y) not in self.flash_history[-1]:
            # print(f'new {x} {y}')
            self.flash_history[-1].add((x,y))
            for i,j in self.adj(x,y):
                self.increment(i,j)
        
    def step(self):
        self.flash_history.append(set())
        for y in range(self.height):
            for x in range(self.width):
                self.increment(x,y)

        for x,y in self.flash_history[-1]:
            self.reset(x,y)

    def display(self):
        day = len(self.flash_history)
        print(f'\n\n{day=}')
        for y in range(self.height):
            for x in range(self.width):
                if (x,y) in self.flash_history[-1]:
                    print(Style.BRIGHT,Fore.GREEN,end='')
                print('\t',self.grid[y][x],end='')
                print(Style.RESET_ALL,end='')
            print()
        print('\n')
        print('\n'.join(f'{i}' for i in self.flash_history[::-1]))

    def flash_count(self):
        return sum (len(i) for i in self.flash_history)

    def sum(self):
        return sum([sum(row) for row in self.grid])

    
raw=[]
with ( Path(__file__).parent / 'input.txt' ).open() as fh:
    for line in fh:
        raw.append([int(i) for i in line.strip()])

grid = Grid(raw)

# print((list(grid.adj(1,1))))

step = 0
while True:
    step +=1
    grid.step()
    grid.display()
    if grid.sum() == 0:
        print('found it at step', step)
        break

print("count=",grid.flash_count())