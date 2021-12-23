#!/usr/bin/env python3

from pathlib import Path
from pprint import pprint
from collections import Counter

def freqsum(term, freq):
    return sum([freq[i] for i in term])

def process(data):
    return [''.join(sorted(i)) for i in data.split()]

default = 'abcefg cf acdeg acdfg bcdf abdfg abdefg acf abcdefg abcdfg'
dcount = Counter(default)
# test = [ (freqsum(i,dcount),len(i)) for i in default.split()]

mapping = { freqsum(i,dcount):str(num) for num,i in enumerate(default.split())}

# print(test)
# print(mapping)

ssd=[]
with ( Path(__file__).parent / 'input.txt' ).open() as fh:
    for line in fh:
        sample, display = line.strip().split('|')
        ssd.append((sorted(process(sample),key=len),process(display)))

total = 0 
for sample, display in ssd:
    freq = Counter(''.join(sample))
    # for digit in display:
    #     print(digit, freqsum(digit, freq))
    result = int(''.join([ mapping[ freqsum(digit,freq)] for digit in display ]))
    print(sample)
    pprint(display)
    pprint(result)
    total += result

print(f'{total=}')
