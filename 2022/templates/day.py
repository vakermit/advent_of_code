#!/usr/bin/env python3


from pathlib import Path
from pprint import pprint

with (Path(__file__).parent / "input.txt").open() as fh:
    data = [line.strip().split() for line in fh]
