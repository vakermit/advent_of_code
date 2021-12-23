#!/usr/bin/env python3

from os import path
from pathlib import Path
from pprint import pprint


def h2b(hstring):
    return ''.join([ bin(int(c,16))[2:].zfill(4) for c in hstring])

def decode_packet(data, pos=0):
    pkt = {}
    version = pkt['version'] = int(data[0:3],2)
    type_id = pkt['type_id'] = int(data[3:6],2)

    # print(data)
    # print(version, type_id)

    if type_id == 4:    # literal value
        value = ''
        for i in range(6,len(data),5):
            frag = data[i:i+5]
            print(i,frag)
            value += frag[1:]
            if frag.startswith('0'):
                break
        pkt['value'] = int(value,2)
        pkt['len'] = i + 5  # fix ?
        return pkt
    else:                # operator
        len_type_id = pkt['len_type_id'] = int(data[6:7],2)
        if len_type_id:  # sub packet count mode
            child_count = pkt['child_count'] = int(data[7:7+11],2) 
        else:            # totatl length count
            child_count = pkt['child_count'] = int(data[7:7+15],2) 



# with ( Path(__file__).parent / 'input.txt' ).open() as fh:
#     hex_data = fh.readline().strip()

# print(hex_data)

# bin_data = h2b(hex_data)

# print(bin_data)

result = decode_packet(h2b('D2FE28'))