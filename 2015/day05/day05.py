#!/usr/bin/env python3

import re

from pathlib import Path
from pprint import pprint

input_file = Path(__file__).parent / "input.txt"

with input_file.open() as fh:
    data = [line.strip().split() for line in fh]


count = 0
for astring in data:
    l = len(c for c in astring if c in "aeiou")

print(data)
