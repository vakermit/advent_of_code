#!/usr/bin/env python3

from os import path
from pathlib import Path
from pprint import pprint


class buffer:
    def __init__(self, data=""):
        self.data = data

    def getbits(self, n):
        tmp, self.data = self.data[:n], self.data[n:]
        return tmp

    def empty(self):
        return len(self.data) <= 0


def h2b(hstring):
    return "".join([bin(int(c, 16))[2:].zfill(4) for c in hstring])


def nextbits(i, n):
    return "".join(next(i) for _ in range(n))


def decode_packets(data, count=None):
    out = []
    pkt_count = 0
    while data and int(data, 2) != 0:
        data, pkt = decode_packet(data)
        out.append(pkt)
        pkt_count += 1
        if count and pkt_count >= count:
            break
    return data, out


def decode_packet(data):
    pkt = {}
    version = pkt["version"] = int(data[0:3], 2)
    type_id = pkt["type_id"] = int(data[3:6], 2)

    # print(data)
    # print(version, type_id)

    if type_id == 4:  # literal value
        pkt["type"] = "litereral"
        value = ""
        for i in range(6, len(data), 5):
            frag = data[i : i + 5]
            # print(i, frag)
            value += frag[1:]
            if frag.startswith("0"):
                break
        pkt["value"] = int(value, 2)
        length = pkt["len"] = i + 5  # fix ?
        return data[length:], pkt
    else:  # operator
        pkt["type"] = "operator"
        len_type_id = pkt["len_type_id"] = int(data[6:7], 2)
        if len_type_id:  # sub packet count mode
            child_count = pkt["child_count"] = int(data[7 : 7 + 11], 2)
            child_raw = pkt["child_raw"] = data[7 + 11 :]
            rest, results = decode_packets(child_raw, count=child_count)
            pkt["children"] = results
            return rest, pkt
        else:  # totatl length count
            child_len = pkt["child_len"] = int(data[7 : 7 + 15], 2)
            child_raw = pkt["child_raw"] = data[7 + 15 : 7 + 15 + child_len]
            rest, results = decode_packets(child_raw)
            pkt["children"] = results
        return rest, pkt


# def vsum(x):
#     if 'children' in x:
#     return


with (Path(__file__).parent / "input.txt").open() as fh:
    hex_data = fh.readline().strip()

data, result = decode_packet(h2b(hex_data))  #
print(data, result)

# print(f"part1 {version_count=}")

# result = decode_packet(h2b('D2FE28'))  # literal 2021

# data, result = decode_packet(h2b("38006F45291200"))  #
# # data, result = decode_packets("110100010100101001000100100", count=1)  #
# print(data, result)
