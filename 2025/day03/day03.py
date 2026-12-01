#!/usr/bin/env python3


from pathlib import Path
from pprint import pprint

input_file = Path(__file__).parent / "test_input.txt"

with input_file.open() as fh:
    data = [line.strip() for line in fh]

# print(data)

# part1 = 0
# for bank in data:
#     largest = max(bank)
#     pos = bank.index(largest)
#     number = ''
#     if pos == len(bank) - 1:
#         next = max(bank[:-1])
#         number = int(next + largest)
#     else:
#         next = max(bank[pos + 1 : ])
#         number = int(largest + next)
#     part1 += number

#     print(f"{bank}  {number}")

# print(f"part 1: {part1}")
def largest(numstr,n):
    l = len(numstr)
    sort = sorted([(c,int(c)*(l-i),i) for i,c in enumerate(numstr) ], key=lambda x: x[1], reverse=True)
    ansstr = ''.join(x[0] for x in sorted((sort[:n]), key=lambda x: x[2]) ) 
    if len(ansstr) == n:
        return int(ansstr)
    return None


part1 = 0
part2 = 0

for bank in data:
    if n1 := largest(bank, 2):
        part1 += n1

    possible=[]
    for offset in range(12):
        if ans := largest(bank[offset:],12):
            # print(f"      offset {offset} gives {ans}")
            possible.append(ans)
    n2 = max(possible)
    # n2 = largest(bank, 12)
    if n2:
        part2 += n2

    print(f"{bank}  {n1} {n2} - {possible}")

print(f"part 1: {part1}")
print(f"part 2: {part2}")