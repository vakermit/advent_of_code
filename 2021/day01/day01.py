#!/usr/bin/env python3

def increase_count(arr):
  return sum([(a-b)>0  for a,b  in  zip(arr[1:], arr[:-1]) ])

# sonar = []
# with open('input_1.txt') as fh:
#     for line in fh:
#         num = int(line)
#         sonar.append(num)

with open('input_1.txt') as fh:
  sonar = [ int(line) for line in fh.readlines() ]

test = sonar[:10]

count =  increase_count(sonar)

print(f'part A - {count}')

wsonar = [ sum(sonar[i:i+3]) for i in range(0,len(sonar)-2) ]

wcount =  increase_count(wsonar)

print(f'part B - {wcount}')

#### base example
# count=0
# prev=sonar[0]
# for value in sonar[1:]:
#     dif = value - prev
#     if dif > 0:
#         count = count + 1
#     # print(f'v={value} p={prev} d={dif}')
#     prev=value

# print(count)

