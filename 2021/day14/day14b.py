#!/usr/bin/env python3

from pathlib import Path
from pprint import pprint
from collections import Counter

rules={}
with ( Path(__file__).parent / 'input.txt' ).open() as fh:
    raw_pattern=fh.readline().strip()
    for line in fh:
        if '->' in line:
            f,t = line.strip().split(' -> ')
            rules[f]=t

pattern = Counter([ ''.join(i) for i in zip(raw_pattern[:-1], raw_pattern[1:]) ])


for gen in range(40):
    new=Counter()
    for pair,count in pattern.items():
        for rule, new_letter in rules.items():
            if pair == rule:
                new[ pair[0] + new_letter ] += count
                new[ new_letter + pair[1] ] += count
    pattern = new


# print(gen+1, c)

elements=Counter()
for pair, count in pattern.items():
    elements[pair[0]] += count

elements[ raw_pattern[-1]] += 1
c = elements.most_common()
print(c)

print(c[0][1] - c[-1][1])



# # print(pattern, rules)
# for gen in range(10):
#     new=pattern[0]
#     for i,c in enumerate(pattern[1:]):
#         lk = pattern[i] + c
#         new += rules.get(lk,"") + c
#     pattern = new

#     # print(gen+1, new)

# c = Counter(pattern).most_common()

# print(c)
# print(c[0][1] - c[-1][1])