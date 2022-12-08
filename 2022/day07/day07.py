#!/usr/bin/env python3


from pathlib import Path
from pprint import pprint

with (Path(__file__).parent / "input.txt").open() as fh:
    data = "".join(line for line in fh)

pwd = Path("/")
for command_line in data.split("$"):
    cmdarr = command_line.strip().split("\n")
    cmd = cmdarr[0].strip()
    results = cmdarr[1:]
    print(cmd)
