#!/usr/bin/env python3

import re
import random
import networkx as nx

from pathlib import Path
from pprint import pprint
from copy import deepcopy

from mcts import MCTS, Game

OPEN = 1
MOVE = 2


class ValveMaze(Game):
    def __init__(self, room):
        # Set this to the initial state of the game
        self.room = room
        self.rates = {r: room.nodes()[r]["rate"] for r in room.nodes}
        self.initial_state = {
            "pos": "AA",
            "valves": {v: False for v in room.nodes},
            "time": 30,
            "pressure": 0,
            "total": 0,
        }
        self.best = (0,)

    def add_pressure(self, state):
        return sum(self.rates[k] for k, v in state["valves"].items() if v)

    def valid_moves(self, state):
        """Return a list of valid moves that can be made from the given state."""
        moves = []
        if state["time"] <= 0:
            return moves
        pos = state["pos"]
        if not state["valves"][pos]:
            if self.rates[pos] > 0:
                moves.append((OPEN, pos))

        for dest in room.successors(pos):
            moves.append((MOVE, dest))

        return moves

    def next_state(self, state, move):
        """Return the state that results from making the given move from the given state."""
        cmd, arg = move
        newstate = deepcopy(state)
        newstate["time"] -= 1
        newstate["pressure"] = pressure = self.add_pressure(state)
        newstate["total"] += pressure
        if cmd == OPEN:
            newstate["valves"][arg] = True
        elif cmd == MOVE:
            newstate["pos"] = arg

        return newstate

    def is_terminal(self, state):
        """Return True if the given state is a terminal state, False otherwise."""
        if state["time"] <= 0:
            if state["total"] > self.best[0]:
                self.best = (state["total"], state)
            return True
        else:
            return False

    def utility(self, state):
        """Return the utility value of the given terminal state."""
        return state["total"]


# pprint(room.nodes.data())
# print(room.nodes)
# for n in room.nodes():
#     for j in room.successors(n):
#         print(n, j)

regex_input = re.compile("^Valve ([A-Z]+) has flow rate=(\d+); tunnels? leads? to valves? (.*)$")

room = nx.DiGraph()
with (Path(__file__).parent / "test_input.txt").open() as fh:
    for line in fh:
        if match := regex_input.match(line.strip()):
            valve, rate, neighbors = match.groups()
            neighbors = neighbors.split(", ")
            print(f"{valve}, {rate}, {neighbors} ")
            room.add_node(valve, rate=rate, neighbors=neighbors)
            room.nodes()[valve]["rate"] = int(rate)
            for n in neighbors:
                # room.add_node(n, rate=-1, neighbors=[])
                room.add_edge(valve, n)
        else:
            print(f"parse error - {line}")

vm = ValveMaze(room)

mcts = MCTS(vm, iteration_limit=1000)

state = vm.initial_state
for i in range(40):
    pprint(state)
    if vm.is_terminal(state):
        break
    next_move = mcts.search(state)
    pprint(next_move)
    state = vm.next_state(state, next_move)

print("\n\nbest")
pprint(vm.best)
