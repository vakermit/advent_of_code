#!/usr/bin/env python3

import numpy as np

from pathlib import Path
from pprint import pprint
from collections import defaultdict
from math import sin, cos, radians

class Map():
    def __init__(self,data): 
        self.height, self.width = data.shape
        self.directions = ['>','V','<','^']

        self.obstacle = {}
        self.obstacle['xy'] = defaultdict(dict)
        self.obstacle['yx'] = defaultdict(dict)

        for coord in zip(*np.where(data=="#")):
            y,x = (a.item() for a in  coord )
            self.obstacle['xy'][x][y] = True
            self.obstacle['yx'][y][x] = True
        # pprint(self.obstacle)

        for coord in zip(*np.where(np.isin(data, self.directions ))): 
            y,x = (a.item() for a in  coord )
            marker = data[y][x]
            direction = 90 * self.directions.index(marker)
            # print(x,y,marker,direction)

        self.playerx = x 
        self.playery = y
        self.playerh = direction   # North = 270, East=0 
        self.visited = {} 
        self.visited[(x,y)] = True
        self.paths = []
        self.path = {
                      "from" :(self.playerx,self.playery),
                      "to" : (self.playerx,self.playery),
                      "heading" :  self.playerh 
                    }

    def update_path(self):
                self.path["to"] = (self.playerx,self.playery)

    def save_path(self):
        self.paths.append(self.path)
        self.path = {
                      "from" :(self.playerx,self.playery),
                      "to" : (self.playerx,self.playery),
                      "heading" :  self.playerh 
                    }

    @staticmethod
    def polar(x,y,heading,distance):
        nx = x + int(distance * cos(radians(heading)))
        ny = y + int(distance * sin(radians(heading)))
        return nx, ny

    def right(self):
        return  (self.playerh + 90) % 360 

    def move(self):
        x = self.playerx
        y = self.playery
        h = self.playerh
        nx,ny = self.polar(x,y,h,1)
        if nx < 0 or nx >= self.width or ny < 0 or ny >= self.height:
            print("out of bounds")
            self.save_path()
            return False
        if ny in self.obstacle['yx']:
            if nx in self.obstacle['yx'][ny]:  # colision
                self.playerh = self.right()
                self.save_path()
                return True
        self.playerx = nx
        self.playery = ny
        self.visited[(nx,ny)] = True
        self.update_path()
        return True

    def mapslice(self,x=None,y=None,heading=None):
        if not x:
            x = self.playerx
        if not y:
            y = self.playery
        if not heading:
            heading = self.playerh

        match heading:
           case 0:
              obs =  sorted([ o for o in self.obstacle['yx'][y].keys() if o > x ])
              return ( obs, x, self.width  )
           case 90:
              obs = sorted([ o for o in self.obstacle['xy'][x].keys() if o > y ])
              return obs, y, self.height
           case 180:
              obs = sorted([ o for o in self.obstacle['yx'][y].keys() if o < x ],reverse=True)
              return obs, x, self.width
           case 270:
              obs = sorted([ o for o in self.obstacle['xy'][x].keys() if o < y ],reverse=True)
              return obs, y, self.height
           case _:
              print("Unknown heading {heading}")
              exit()

    def phantom_obstacle(self):
        x = self.playerx
        y = self.playery
        h = self.playerh
        r = self.right()
        for path in self.paths:
            f, t, pd  = ( path[z] for z in ("from","to","heading") )
            if pd != r:
                continue
            match r:
                case 0:
                    if x<t
                case 90:

                case 180:
            
                case 270:
             
    def next_move(self):
        obs, coord, edge = self.mapslice()

        dist = abs ( edge - coord )
        if obs:
            dist = abs ( obs[0] - coord )

        print(obs, coord, edge, dist)
        for _ in range(dist):
            if not self.move():
                return False
        return True

    def run(self):
        while self.next_move():
            x = self.playerx
            y = self.playery
            h = self.playerh
            print(f'moved to {x} {y} {h}')


input_file = Path(__file__).parent / "test_input.txt"

with input_file.open() as fh:
    data = np.array( [[ c for c in line.strip() ]  for line in fh] )

print(data)

m = Map(data)

m.run()
ans = len(m.visited.keys())

print(f'part 1 {ans= }')
# print(f'{m.visited}')

pprint(m.paths)
