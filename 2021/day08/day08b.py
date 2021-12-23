#!/usr/bin/env python3

from pathlib import Path
from pprint import pprint

# pip3 install z3-solver
from z3 import Int, Solver, And, Or

def process(data):
    return [''.join(sorted(i)) for i in data.split()]

def create_set(solver, var , a, b):
    for i in a:
        solver.add(Or([var[i]==j for j in b])) 

ssd=[]
with ( Path(__file__).parent / 'input.txt' ).open() as fh:
    for line in fh:
        sample, display = line.strip().split('|')
        ssd.append((sorted(process(sample),key=len),process(display)))

for sample, display in ssd:
    pprint(sample)
    pprint(display)
    var = {}
    s = Solver()

    ### build varabiles
    for v in 'abcdefg':
        var[v] = Int(v)
        s.add(var[v] >=0, var[v] <=6)

    # they all need to be unique
    s.add(sum(var.values())==21)  # sum of 0+1+....+5+6)
    for i,v1 in var.items():
        for j,v2 in var.items():
            if i!=j:
                s.add(v1 != v2)

    one_digit = [i for i in sample if len(i)==2][0]
    # print(one_digit) 
    create_set(s,var, one_digit, [2,5])

    seven_digit = [i for i in sample if len(i)==3][0]
    # print(seven_digit)
    create_set(s,var, seven_digit, [0,2,5])

    four_digit = [i for i in sample if len(i)==4][0]
    # print(four_digit)
    create_set(s,var, four_digit, [1,2,3,5])

    for i in sample:
        if len(i)==5: 
            print(i)
            # create_set(s,var,i,[0,2,3,4,6])  # two 
            # create_set(s,var,i,[0,2,3,5,6])  # three
            # create_set(s,var,i,[0,1,3,5,6])  # five 




    

    if s.check() == 'sat':
        result = s.model()
        print(result)
    
    break

# # 2       C or F
# # 7 - 6    

# digits = {
#     0: 'acefg',
#     1: 'cf',
#     2: 'acdeg',
#     3: 'acdfg',
#     4: 'bcdf',
#     5: 'abdfg',
#     6: 'abdefg',
#     7: 'acf',
#     8: 'abcdefg',
#     9: 'abcdfg'
# }



