#!/usr/bin/env python3

from pathlib import Path
from pprint import pprint

class Board:
    def __init__(self,b):
        self.board = b
        self.map = [ [False]*5 for i in range(5)]
        self.lk = {} 
        for j,row in enumerate(b):
            for i,num in enumerate(row):
              self.lk[num] = (i,j)

    def mark_board(self, num):
        if num not in self.lk:
            return False
        i,j = self.lk[num]
        self.map[i][j]=True
        print('\t\tmarking',i,j,num)

        return self.iswin()

    def sum(self):
        total = 0
        for j,row in enumerate(self.board):
            for i,num in enumerate(row):
                if not self.map[i][j]:
                    total += num
        return total

    def iswin(self):
        for j,row in enumerate(self.map):
            if sum(row)==5:
                pprint(f'winner in row {j}')
                return True

        for i, col in enumerate(zip(*self.map)):
            if sum(col)==5:
                pprint(f'winner in col {i}')
                return True

        return False
    


with ( Path(__file__).parent / 'input.txt' ).open() as fh:
  raw = [i.strip() for i in  fh ]

numbers = [int(i) for i in raw[0].split(',')]
boards = []

for i in range(0,len(raw)-6,6):
    # print(i+2)
    boards.append(Board( [[int(j) for j in i.split()] for i in  raw[i+2:i+7] ] ))

winning_boards={}
for num in numbers:
    print(f'calling {num}')
    for z,b in enumerate(boards):
        if z in winning_boards:
            continue
        if b.mark_board(num):
            pprint(b.board)
            pprint(b.map)
            print(num, s:= b.sum(), s*num)
            winning_boards[z] = (b,num, s*num)

print(list(winning_boards.values())[-1])