#!/usr/bin/env python3

from pathlib import Path
from pprint import pprint

import re

input_file = Path(__file__).parent / "input.txt"

with input_file.open() as fh:
    data = fh.read()

match = re.findall(r"mul\((\d+)\,(\d+)\)", data)
sum=0
for a,b in match:
    sum += int(a) * int(b)

print(f'part 1 {sum=}')

match = re.findall(r"((mul)\((\d+)\,(\d+)\)|(do)\(\)|(don\'t)\(\))", data)
sum=0
enable=True
for m,mult,a,b,do,dont in match:
    if do:
        enable=True
        continue
    if dont:
        enable=False
        continue
    if mult and enable:
        sum += int(a) * int(b)

print(f'part 2 {sum=}')