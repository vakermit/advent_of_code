#!/usr/bin/env python3


from pathlib import Path
from pprint import pprint

input_file = Path(__file__).parent / "test_input.txt"

with input_file.open() as fh:
    data = [[c for c in line.strip()] for line in fh]

print(data)
