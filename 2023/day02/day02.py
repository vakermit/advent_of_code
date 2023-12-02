#!/usr/bin/env python3

from pathlib import Path
from pprint import pprint

import numpy

input_file = Path(__file__).parent / "input.txt"

max_cubes = {"red": 12, "green": 13, "blue": 14}

data = []
with input_file.open() as fh:
    for line in fh:
        valid = True
        game, roll_list = line.strip().split(": ")
        game = int(game.split()[1])
        rolls = []
        mcolor = {}
        for roll in roll_list.split("; "):
            aroll = {}
            for item in roll.split(", "):
                num, color = item.split()
                num = int(num)
                aroll[color] = num
                if num > max_cubes[color]:
                    valid = False
                if color not in mcolor or num > mcolor[color]:
                    mcolor[color] = num

            rolls.append(aroll)

        power = numpy.prod(list(mcolor.values()))
        data.append(
            {
                "game": game,
                "valid": valid,
                "rolls": rolls,
                "max": mcolor,
                "power": power,
            }
        )

pprint(data)

ans1 = sum(g["game"] for g in data if g["valid"])

print(f"part 1 {ans1=}")

ans2 = sum(g["power"] for g in data)

print(f"part 1 {ans2=}")
