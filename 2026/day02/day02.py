import re
import sys
import numpy as np
import copy 

ans1 = 0
ans2 = 0

waypoints = 1000*'roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv'

if len(sys.argv) > 1:
    filename = sys.argv[1]
    f = open(sys.argv[1], "r")
else:
    f = open("02", "r")

def process_line1(program):
    result = 0
    for x in program:
        for k in range(len(waypoints[result:])):
            y = waypoints[result+k]
            if y == x:
                result += k+1
                break
    return result - 1

def find_next_waypoint(color,offset):
    for i in range(len(waypoints[offset:])):
        if waypoints[offset+i] == color:
            return i+1

    print("tooo long")
    return -1

def process_line2(program):
    result = 1
    program = [x for x in program]
    while(len(program) > 0):
        program_dict = set(program)
        max_dist = {}
        for color in program_dict:
            max_dist[color] = find_next_waypoint(color,result)
        max_dist = {k: v for k, v in sorted(max_dist.items(), key=lambda item: item[1],reverse=True)}
        max_dist_key   = list(max_dist)[0]
        max_dist_value = max_dist[max_dist_key]
        print(max_dist, max_dist_key, max_dist_value)
        result += max_dist_value
        program.remove(max_dist_key)

    return result - 1 



lines = [l.strip() for l in f.readlines()]
for l in lines:
    ans1 = process_line1(l)
    ans2 = process_line2(l)



print("------")
print("ans1:", ans1)
print("ans2:", ans2)


