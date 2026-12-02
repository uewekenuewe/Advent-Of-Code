import re
import sys
import numpy as np
import copy 

ans1 = 1
ans2 = 1

if len(sys.argv) > 1:
    filename = sys.argv[1]
    f = open(sys.argv[1], "r")
else:
    f = open("01", "r")

lines = [l.strip() for l in f.readlines()]
numbers = {}
for l in lines:
    l = int(l)
    if l in numbers.keys():
        numbers[l] += 1
    else:
        numbers[l] = 1

numbers = {k: v for k, v in sorted(numbers.items(), key=lambda item: item[1],reverse=True)}
i = 0
for k in numbers:
    ans1 *= k
    i += 1
    if i == 3:
        break

numbers = {k: v for k, v in sorted(numbers.items(), key=lambda item: item[1])}
i = 0
for k in numbers:
    ans2 *= k
    i += 1
    if i == 3:
        break

print("------")
print("ans1:", ans1)
print("ans2:", ans2)


