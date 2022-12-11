#!/usr/bin/env python3
from pathlib import Path
from pprint import pprint


class Item:
    def __init__(self, value, keys):
        self.modvals = {key: value % key for key in keys}

    def mult(self, other):
        for key, val in self.modvals.items():
            self.modvals[key] = (val * (other % key)) % key

    def add(self, other):
        for key, val in self.modvals.items():
            self.modvals[key] = (val + other) % key

    def square(self):
        for key, val in self.modvals.items():
            self.modvals[key] = (val * val) % key

    def mod(self, key):
        return self.modvals[key] == 0

    def __str__(self):
        return str(self.modvals)


class Monkey:
    def __init__(self, fields):
        self.fields = fields
        f = int(fields["If false"].split()[-1])
        t = int(fields["If true"].split()[-1])
        d = int(fields["Test"].split()[-1])
        o = fields["Operation"].split("=")[1].strip().split()[1:]
        if o[1].isnumeric():
            o[1] = int(o[1])
        elif o[0] == "*":
            o[0] = "SQ"
        self.throw = (f, t)
        self.divisible = d
        self.op = tuple(o)
        self.inspect_count = 0

    def rekey_items(self, keylist, monkeys):
        self.items = [Item(i, keylist) for i in self.fields["raw_items"]]
        self.monkeys = monkeys

    def inspect(self, item):
        self.inspect_count += 1
        op, arg = self.op
        if op == "+":
            item.add(arg)
        elif op == "*":
            item.mult(arg)
        elif op == "SQ":
            item.square()

        divis = item.mod(self.divisible)
        self.throw_to(self.throw[divis], item)

    def inspect_all(self):
        for item in self.items:
            self.inspect(item)
        self.items = []

    def recieve(self, item):
        self.items.append(item)

    def throw_to(self, m, item):
        self.monkeys[m].recieve(item)


data = []
with (Path(__file__).parent / "input.txt").open() as fh:
    for line in fh:
        line = line.strip()
        if ":" in line:
            key, value = line.split(":")
            if key.startswith("Monkey "):
                data.append({"name": key})
            else:
                if key.startswith("Starting items"):
                    value = [int(x) for x in value.split(", ")]
                    key = "raw_items"

                data[-1][key] = value

monkeys = [Monkey(d) for d in data]

keylist = [m.divisible for m in monkeys]

for m in monkeys:
    m.rekey_items(keylist, monkeys)


# rounds
for round in range(1, 10001):
    print(f"Round {round}")
    for monkey in monkeys:
        monkey.inspect_all()

icounts = [m.inspect_count for m in monkeys]

icounts.sort()

print("\n\n")
pprint(icounts)
ans = icounts[-2:]
ans = ans[0] * ans[1]
print(f"part2 = {ans}")
