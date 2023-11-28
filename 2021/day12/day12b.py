#!/usr/bin/env python3

from pathlib import Path
from pprint import pprint
from collections import Counter
import networkx as nx 

def all_paths(G, source, target) :
    visited = [source]
    stack = [iter(G[source])]
    while stack:
        children = stack[-1]
        child = next(children, None)
        if child is None:
            stack.pop()
            visited.pop()
        else:
            if child == target:
                yield visited + [target]
            elif ( (child not in visited) 
                 or (child == child.upper()) 
                 or ( (child == child.lower()) and (child not in ['start','end']) and (visited.count(child) < 2 )
                      and (Counter([i for i in visited if i == i.lower()]).most_common()[0][1] <=1 )) ):
                visited.append(child)
                stack.append(iter(G[child]))

G = nx.Graph()
with ( Path(__file__).parent / 'input.txt' ).open() as fh:
    for line in fh:
        s,t = line.strip().split('-')
        G.add_edge(s,t)

count=0
for x in all_paths(G,'start','end'):
    print(x)
    count += 1


print(count)

