#!/usr/bin/env python3

import networkx as nx

from pathlib import Path
from pprint import pprint


def ord2(c):
    if c == "S":
        c = "a"
    if c == "E":
        c = "z"
    return 1 + ord(c) - ord("a")


def genname(cx, cy, data):
    return (cx, cy, data[cy][cx], ord2(data[cy][cx]))


def neighbors(x, y, data):
    for j in (-1, 0, 1):
        for i in (-1, 0, 1):
            if abs(i) == abs(j):  # remove diagnals
                continue
            cx = x - i
            cy = y - j
            if 0 <= cy < len(data):
                if 0 <= cx < len(data[cy]):
                    yield genname(cx, cy, data)


data = []
with (Path(__file__).parent / "input.txt").open() as fh:
    for line in fh:
        data.append([i for i in line.strip()])

# pprint(data)

slist = []
start = ""
end = ""
G = nx.DiGraph()
for y, row in enumerate(data):
    for x, val in enumerate(row):
        name = genname(x, y, data)
        if val == "S":
            start = name
        if val == "E":
            end = name
        if val == "S" or val == "a":
            slist.append(name)
        height = ord2(val)
        G.add_node(name)
        for neighbor in neighbors(x, y, data):
            x2, y2, v2, h2 = neighbor
            diff = h2 - height
            if 0 <= diff <= 1:
                G.add_edge(name, neighbor, weight=1)
            elif diff < 0:
                G.add_edge(name, neighbor, weight=5)

spath = nx.dijkstra_path(G, start, end, weight="weight")

# pprint(spath)

ans = len(spath[1:])

print(f"part1 = {ans}")

spaths = {}
for astart in slist:
    try:
        spaths[astart] = nx.dijkstra_path(G, astart, end, weight="weight")
    except nx.exception.NetworkXNoPath:
        print(f"no path found for {astart}")

ans2 = [len(v[1:]) for v in spaths.values()]
ans2.sort()

print(f"part2 = {ans2[0]}")
