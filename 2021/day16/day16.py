#!/usr/bin/env python3

from os import path
from pathlib import Path
from pprint import pprint

from functools import reduce
import operator


def product(a):
    return reduce(operator.mul, a, 1)


class buffer:
    def __init__(self, data=""):
        self.data = data

    def getbits(self, n):
        tmp, self.data = self.data[:n], self.data[n:]
        return tmp

    def getint(self, n):
        return int(self.getbits(n), 2)

    def empty(self):
        return (len(self.data) <= 0) or (int(self.data, 2) == 0)


def h2b(hstring):
    return "".join([bin(int(c, 16))[2:].zfill(4) for c in hstring])


def decode_packets(buff, count=None):
    out = []
    pkt_count = 0
    while not buff.empty():
        pkt = decode_packet(buff)
        out.append(pkt)
        pkt_count += 1
        if count and pkt_count >= count:
            break
    return out


def decode_packet(buff):
    pkt = {}
    version = pkt["version"] = buff.getint(3)
    type_id = pkt["type_id"] = buff.getint(3)

    # print(data)
    # print(version, type_id)

    if type_id == 4:  # literal value
        pkt["type"] = "litereral"
        value = ""
        l = 0
        while True:
            frag = buff.getbits(5)
            l += 5
            # print(i, frag)
            value += frag[1:]
            if frag.startswith("0"):
                break
        pkt["value"] = int(value, 2)
        pkt["raw"] = value
        pkt["len"] = l + 6
        return pkt
    else:  # operator
        pkt["type"] = "operator"
        len_type_id = pkt["len_type_id"] = buff.getint(1)
        if len_type_id:  # sub packet count mode
            child_count = pkt["child_count"] = buff.getint(11)
            # child_raw = pkt["child_raw"] = data[7 + 11 :]
            pkt["children"] = decode_packets(buff, count=child_count)
            return pkt
        else:  # totatl length count
            child_len = pkt["child_len"] = buff.getint(15)
            child_raw = pkt["child_raw"] = buff.getbits(child_len)
            pkt["children"] = decode_packets(buffer(child_raw))
        return pkt


def vsum(x):
    if isinstance(x, list):
        return sum(vsum(i) for i in x)
    if isinstance(x, dict):
        if "children" in x:
            return x["version"] + vsum(x["children"])
        else:
            return x["version"]
    raise Exception(f"unknown type {type(x)}")


def decode(x):
    if isinstance(x, list):
        return [decode(i) for i in x]
    if isinstance(x, dict):
        if x["type_id"] == 4:
            return x["value"]
        if "children" in x:
            vals = x["children_values"] = decode(x["children"])
            match x["type_id"]:
                case 0:
                    return sum(vals)
                case 1:
                    return product(vals)
                case 2:
                    return min(vals)
                case 3:
                    return max(vals)
                case 5:
                    return int(vals[0] > vals[1])
                case 6:
                    return int(vals[0] < vals[1])
                case 7:
                    return int(vals[0] == vals[1])


with (Path(__file__).parent / "input.txt").open() as fh:
    hex_data = fh.readline().strip()

result = decode_packets(buffer(h2b(hex_data)))  #
print(result)

v = vsum(result)

print(f"part1 = {v}")

ans2 = decode(result)

print(f"part2 = {ans2}")

# result = decode_packet(h2b('D2FE28'))  # literal 2021

# data, result = decode_packet(h2b("38006F45291200"))  #
# # data, result = decode_packets("110100010100101001000100100", count=1)  #
# print(data, result)
