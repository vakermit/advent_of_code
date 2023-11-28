#!/usr/bin/env python3

from pathlib import Path
from pprint import pprint
import networkx as nx 

def all_paths(G, source, target, cutoff=None) :
    if cutoff < 1:
        return
    visited = [source]
    stack = [iter(G[source])]
    while stack:
        children = stack[-1]
        child = next(children, None)
        if child is None:
            stack.pop()
            visited.pop()
        elif len(visited) < cutoff:
            if child == target:
                yield visited + [target]
            elif (child not in visited) or (child == child.upper()):
                visited.append(child)
                stack.append(iter(G[child]))
        else: #len(visited) == cutoff:
            if child == target or target in children:
                yield visited + [target]
            stack.pop()
            visited.pop()


G = nx.Graph()
with ( Path(__file__).parent / 'input.txt' ).open() as fh:
    for line in fh:
        s,t = line.strip().split('-')
        G.add_edge(s,t)

count=0
for x in all_paths(G,'start','end', 3*len(G)):
    print(x)
    count += 1


print(count)

