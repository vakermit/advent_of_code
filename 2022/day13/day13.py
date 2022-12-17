#!/usr/bin/env python3


from pathlib import Path
from pprint import pprint
import json


def chunker(seq, size):
    return (seq[pos : pos + size] for pos in range(0, len(seq), size))


def partition(array, low, high):

    # choose the rightmost element as pivot
    pivot = array[high]

    # pointer for greater element
    i = low - 1

    # traverse through all elements
    # compare each element with pivot
    for j in range(low, high):
        # if array[j] <= pivot:
        if compare(array[j], pivot):

            # If element smaller than pivot is found
            # swap it with the greater element pointed by i
            i = i + 1

            # Swapping element at i with element at j
            (array[i], array[j]) = (array[j], array[i])

    # Swap the pivot element with the greater element specified by i
    (array[i + 1], array[high]) = (array[high], array[i + 1])

    # Return the position from where partition is done
    return i + 1


def quickSort(array, low, high):
    if low < high:

        # Find pivot element such that
        # element smaller than pivot are on the left
        # element greater than pivot are on the right
        pi = partition(array, low, high)

        # Recursive call on the left of pivot
        quickSort(array, low, pi - 1)

        # Recursive call on the right of pivot
        quickSort(array, pi + 1, high)


def cmp(left, right):
    result = compare(left, right)
    if result == True:
        return -1
    elif result == False:
        return 1
    else:
        return 0


def compare(left, right, indent=""):
    indent = " " * (len(indent) + 2)
    # If both values are integers, compare them and return the result
    if isinstance(left, int) and isinstance(right, int):
        # print(f"{indent} comparing ints: {left=} vs {right=}")
        if left == right:
            return None
        return left < right

    # If both values are lists, compare them element by element
    elif isinstance(left, list) and isinstance(right, list):
        # print(f"{indent} comparing lists: {left=} vs {right=}")
        for l, r in zip(left, right):
            # If an element comparison returns a result, return it
            result = compare(l, r, indent)
            if result is not None:
                return result
        # If the lists are the same length and no element comparison returned a result, compare the lengths
        if len(left) > len(right):
            return False
        elif len(left) < len(right):
            return True
        else:
            return None

    # If exactly one value is an integer, convert it to a list and retry the comparison
    elif isinstance(left, int) or isinstance(right, int):
        # print(f"{indent} comparing mixed: {left=} vs {right=}")
        if isinstance(left, int):
            left = [left]
        else:
            right = [right]
        # print(f"{indent}      changed to: {left=} vs {right=}")
        return compare(left, right, indent)


with (Path(__file__).parent / "input.txt").open() as fh:
    data = [line.strip() for line in fh]

data = [d for d in data if d]

idx = 0
match = []
packets = []
for a, b in chunker(data, 2):
    idx += 1
    a = json.loads(a)
    b = json.loads(b)
    packets.append(a)
    packets.append(b)
    # print(f"\n\npair {idx} {a=} {b=}")
    if result := compare(a, b):
        match.append(idx)
    # print(f"    {result=}")
    # print(f"{a=}   {b=}")
    # pprint(a)
    # pprint(b)
    # print("=" * 20)

print(match)

ans = sum(match)
print(f"part1 = {ans}")

d1, d2 = ([[2]], [[6]])
packets.append(d1)
packets.append(d2)

quickSort(packets, 0, len(packets) - 1)

pprint(packets)

d1 = packets.index(d1) + 1
d2 = packets.index(d2) + 1

print(d1, d2)

ans2 = d1 * d2

print(f"part2 = {ans2}")
