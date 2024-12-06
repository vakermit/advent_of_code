#!/usr/bin/env python3


from pathlib import Path
from pprint import pprint
from itertools import permutations
from functools import cmp_to_key

input_file = Path(__file__).parent / "input.txt"

def is_valid(lst, rules):
    for i,x in enumerate(lst):
        if x in rules:
            for v in rules[x]:
                if v in lst[:i]:
                    return False
    return True

def find_valid(lst,rules):
    valid = []
    for perm in permutations(lst):
        if is_valid(perm,rules):
            valid.append(perm)

    if len(valid) > 1:
        print(f"warn found more than one perm {lst} {valid}   *******")
    if valid:
        return(valid[0])


page_order_rules = {}
updates = []
with input_file.open() as fh:
    for line in fh:
        line=line.strip()
        if not line:
            break
        a,b = (int(x) for x in line.split('|') )
        if a not in page_order_rules:
            page_order_rules[a] = []
        page_order_rules[a].append(b)

    for line in fh:
        line=line.strip()
        updates.append( [int(x) for x in line.split(',') ] )

def cmp_pages(a,b):
    if a in page_order_rules:
        if b in page_order_rules[a]:
            return -1
    return 0

page_key = cmp_to_key(cmp_pages)

# print(page_order_rules)
# print(updates)

sum = 0
sum2 = 0
for update in updates:
    valid = is_valid(update,page_order_rules)
    if valid:
        middle = update[ len(update) // 2 ]
        print(f' {update} {valid} {middle}')
        sum += middle
    else: 
        # new = find_valid(update, page_order_rules)
        new = update.copy()
        new.sort(key=page_key)
        valid2 = is_valid(new,page_order_rules)
        middle = new[ len(new) // 2 ]
        print(f' {update} {valid} {new} {valid2} {middle}')
        sum2 += middle


print(f'part 1 ans = {sum}')
print(f'part 2 ans = {sum2}')