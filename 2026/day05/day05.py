import re
import math
import sys
import numpy as np
import copy 
from itertools import permutations
from itertools import product

ans1 = 0
ans2 = 0

if len(sys.argv) > 1:
    filename = sys.argv[1]
    f = open(sys.argv[1], "r")
else:
    f = open("05", "r")

lines = [l.strip() for l in f.readlines()]
instructions = None

for l in lines:
    instructions = l.split()

def compute_instruction_set(inp):
    result = '0'
    for ins in inp:
        if 'bksp' in ins or 'oct' in ins:
            if   'oct' in ins:
                result = str(oct(int(result))[2:])
            elif 'bksp' in ins:
                if len(result) == 1:
                    result = '0'
                else:
                    result = result[:-1]
        else:
            value = re.findall(r'\d+',ins)[0]
            if '*' in ins:
                result = str(int(result)*int(value))
            elif '/' in ins:
                result = str(math.floor(int(result)/int(value)))
            elif '->' in ins:
                value_from = str(re.findall(r'\d+',ins)[0])
                value_to   = str(re.findall(r'\d+',ins)[1])
                result = [x for x in result]
                for i in range(len(result)):
                    if result[i] == value_from:
                        result[i] = value_to
                result = "".join(result)
            else:
                if result == '0':
                    result = str(value)
                else:
                    result += str(value)


    return int(result)



values = {}
for i in product(instructions,repeat=3):
    value = compute_instruction_set(i)
    values[value] = 1
for k in values:
    ans1+=k

print("------")
print("ans1:", ans1)
print("ans2:", ans2)


