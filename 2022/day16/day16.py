#!/usr/bin/env python3

import re
import random
import networkx as nx

from pathlib import Path
from pprint import pprint
from copy import deepcopy


# pprint(room.nodes.data())
# print(room.nodes)
# for n in room.nodes():
#     for j in room.successors(n):
#         print(n, j)


def add_pressure(state, rates):
    return sum(v for k, v in rates.items() if state["valves"][k])


def add_node(G, state, time):
    name = f"{state['pos']} - {time} - {state['total']} seq:{random.randint(0,100000000000000000000)}"
    state["time"] = time
    G.add_node(name, state=state)
    return name


def game_move(G, room, rates, node=None, state=None, time=30):
    if time == 0:
        global best
        if state["total"] > best[0]:
            best = (state["total"], state, node)
        return None
    if not state:
        state = {
            "pos": "AA",
            "moves": [],
            "last_move": "",
            "valves": {v: False for v in sorted(room.nodes())},
            "total": 0,
        }
    if not node:
        node = add_node(G, state, time)

    new_pressure = add_pressure(state, rates)
    time -= 1
    pos = state["pos"]
    if not state["valves"][pos]:  # try flipping the valve
        newstate = deepcopy(state)
        newstate["last_move"] = f"Turn on Valve {pos}"
        newstate["moves"].append(newstate["last_move"])
        newstate["total"] += new_pressure
        newstate["valves"][pos] = True
        valve_change_node = add_node(G, newstate, time)
        game_move(G, room, rates, node=valve_change_node, state=newstate, time=time)

    for dest in room.successors(pos):
        newstate = deepcopy(state)
        newstate["last_move"] = f"move from {pos} to {dest}"
        newstate["moves"].append(newstate["last_move"])
        newstate["total"] += new_pressure
        newstate["pos"] = dest
        move_node = add_node(G, newstate, time)
        game_move(G, room, rates, node=move_node, state=newstate, time=time)


regex_input = re.compile("^Valve ([A-Z]+) has flow rate=(\d+); tunnels? leads? to valves? (.*)$")

rates = {}
room = nx.DiGraph()
with (Path(__file__).parent / "test_input.txt").open() as fh:
    for line in fh:
        if match := regex_input.match(line.strip()):
            valve, rate, neighbors = match.groups()
            rate = int(rate)
            neighbors = neighbors.split(", ")
            print(f"{valve}, {rate}, {neighbors} ")
            room.add_node(valve, rate=rate, neighbors=neighbors)
            room.nodes()[valve]["rate"] = rate
            rates[valve] = rate
            for n in neighbors:
                # room.add_node(n, rate=-1, neighbors=[])
                room.add_edge(valve, n)
        else:
            print(f"parse error - {line}")


gamespace = nx.DiGraph()

best = (0,)

game_move(gamespace, room, rates)

pprint(best)
