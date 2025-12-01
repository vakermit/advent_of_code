#!/usr/bin/env python3


from pathlib import Path
from pprint import pprint

def calc_checksum(memory):
    checksum=0
    for i,v in enumerate(memory):
        if v!=-1:
            checksum += i*v
    return checksum

input_file = Path(__file__).parent / "test_input.txt"

with input_file.open() as fh:
    data = fh.read().strip()

print(data) 

id=0
memory=[]
free=[]
freeloc=[]
files={}
for i,c in enumerate(data):
    count = int(c)
    mark = id
    start = len(memory)
    if (i % 2) != 0: # clear
        mark = -1
        free.append(count)
        freeloc.append(start)
    else:
        files[id]=(start,count)
        id += 1
    memory += [mark]*count

print(memory)
memory2 = memory.copy()

if False:
    # part 1
    try:
        while (loc := memory.index(-1)):
            memory[loc] = memory.pop()

            while memory[-1] == -1:
                memory.pop()
    except:
        pass

    # print(memory)

    checksum=calc_checksum(memory)
    for i,v in enumerate(memory):
        if v!=-1:
            checksum += i*v

    print(f'part 1 {checksum}')

if True:
   # part 2
   free_marker = -1
   for id in range(max(files.keys()),-1,-1):
       start,count = files[id]
       if free_marker > start:
           break
       print(f'file {id} start {start} count {count} =  {memory[start:start+count]}')
       if count in free:
            idx = free.index(count)
            loc = freeloc[idx]

            free_marker = loc

            print(f'moving file {id} from {start} to {loc}')
            files[id] = (loc,count)
            free.pop(idx)
            freeloc.pop(idx)
            memory2[loc:loc+count] = memory2[start:start+count]
            memory2[start:start+count] = [-1]*count

   print(memory2)
   checksum2 = calc_checksum(memory2)
   print(f'part 2 {checksum2}')