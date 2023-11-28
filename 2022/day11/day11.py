#!/usr/bin/env python3

from pathlib import Path
from pprint import pprint


def make_op(s):
    def xyz(old):
        return eval(s)

    return xyz


monkeys = []
with (Path(__file__).parent / "input.txt").open() as fh:
    for line in fh:
        line = line.strip()
        if ":" in line:
            key, value = line.split(":")
            if key.startswith("Monkey "):
                monkeys.append({"name": key})
            else:
                if key.startswith("Starting items"):
                    value = [int(x) for x in value.split(", ")]
                    key = "items"

                monkeys[-1][key] = value

# object setup...sort of.....
for monkey in monkeys:
    f = int(monkey["If false"].split()[-1])
    t = int(monkey["If true"].split()[-1])
    d = int(monkey["Test"].split()[-1])
    o = monkey["Operation"].split("=")[1].strip()
    monkey["throw"] = (f, t)
    monkey["divisible"] = d
    monkey["op"] = make_op(o)
    monkey["inpect_count"] = 0

# rounds
for round in range(1, 21):
    print(f"Round {round}")
    for monkey in monkeys:
        print(f"\t{monkey['name']}:")
        for item in monkey["items"]:
            monkey["inpect_count"] += 1
            old = item
            new = monkey["op"](old)
            newd3 = new // 3
            print(f"\t\tMonkey inspects am item with a worry level of {old}")
            print(f'\t\t\tworry level is "{monkey["Operation"]}" changes {old} --> {new}')
            print(f"\t\t\tMonkey bored worry level divid by 3 = {newd3}")
            divis = (newd3 % monkey["divisible"]) == 0
            print(f"\t\t\tcurrent worry level {newd3} is {('not','')[divis]} divisible by {monkey['divisible']}")
            throw = monkey["throw"][divis]
            print(f"\t\t\titem with worry level {newd3} thrown to monkey {throw}")
            monkeys[throw]["items"].append(newd3)
        monkey["items"] = []

icounts = [(m["inpect_count"], m["name"]) for m in monkeys]

icounts.sort()

print("\n\n")
pprint(icounts)
ans = icounts[-2:]
ans = ans[0][0] * ans[1][0]
print(f"part1 = {ans}")
