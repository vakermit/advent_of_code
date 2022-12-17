#!/usr/bin/env python3


from pathlib import Path
from pprint import pprint

with (Path(__file__).parent / "input.txt").open() as fh:
    xraw, yraw = fh.readline().strip().split(":")[1].split(",")
    xrange = tuple(map(int, xraw.split("=")[1].split("..")))
    yrange = tuple(map(int, yraw.split("=")[1].split("..")))

print(f"{xrange} {yrange}")
