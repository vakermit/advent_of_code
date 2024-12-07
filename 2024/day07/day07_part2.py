#!/usr/bin/env python3


from pathlib import Path
from pprint import pprint
from  itertools import product

input_file = Path(__file__).parent / "input.txt"

def add(a,b):
    return a+b

def mult(a,b):
    return a*b

def concat(a,b):
    return int(str(a)+str(b))

operators = {'+':add,
             '*':mult,
             '||':concat }


def calc(values, ops):
    sum = values[0]
    for i,v in enumerate(values[1:]):
        sum = operators[ops[i]](sum,v)
    return sum

def find_ops(test,values):
    for op in product(operators.keys(),repeat=(len(values)-1)):
        if test == calc(values,op):
            return op
    return None

data = []
with input_file.open() as fh:
    for line in fh:
        test, values = line.strip().split(": ")
        data.append( [ int(test), [int(i) for i in values.split()] ] )

sum = 0
for test, values in data:
    found = find_ops(test, values)
    print(f'{test} {values} {found}')
    if found:
      sum += test

print(f'part 1 {sum= }')


print(concat(7,8))