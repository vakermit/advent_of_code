#!/usr/bin/env python3

from pathlib import Path
from pprint import pprint


def packet_start(buf, seq=4):
    for i in range(len(buf) - seq):
        s = buf[i : i + seq]
        if len(set(s)) == seq:
            return i + seq
    return None


with (Path(__file__).parent / "input.txt").open() as fh:
    data = "".join(line.strip() for line in fh)

print("part1 =", packet_start(data))

print("part2 =", packet_start(data, 14))
