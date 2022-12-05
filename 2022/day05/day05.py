#!/usr/bin/env python3

import re

from pathlib import Path
from pprint import pprint

regex_cmd = re.compile(r"move\s+(\d+)\s+from\s+(\d+)\s+to\s+(\d+)\s*")


def move(stack, f, t, count=1):
    if count > 0 and len(stack[f]) >= count:
        stack[t] += stack[f][-count:][::-1]
        stack[f][-count:] = []
    else:
        print(f"error in move {f} {t} {count}")
        pprint(stack)
        exit()


with (Path(__file__).parent / "input.txt").open() as fh:
    lines = []
    for line in fh:
        line = line.rstrip()
        if not line:
            break
        lines.append(f"{line:70}")

    stack = {int(j[0]): list(j.strip()[1:]) for j in ["".join(s)[::-1] for s in zip(*lines)] if j[0].isdigit()}

    for line in fh:
        if match := regex_cmd.match(line):
            count, f, t = map(int, match.groups())
            print(f"{line} {count}, {f}, {t}")
            move(stack, f, t, count)
        else:
            print(f"failed to match line {line}")

    ans1 = "".join(x[-1] for x in stack.values())

    pprint(stack)

    print(f"{ans1=}")  # LJSVLTWQM
