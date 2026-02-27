from collections import defaultdict
import re
import sys
from typing import DefaultDict, reveal_type
import numpy as np
import math
import copy 

ans1 = 1
ans2 = 0

if len(sys.argv) > 1:
    filename = sys.argv[1]
    f = open(sys.argv[1], "r")
else:
    f = open("08", "r")

lines = [l.strip() for l in f.readlines()]

points = []
for l in lines:
    x,y,z = [int(x) for x in re.findall(r"\d+",l)]
    points.append((x,y,z))

dist = []

def getDistance(p1,p2):
    x1,y1,z1 = p1 
    x2,y2,z2 = p2 
    return math.pow(x1-x2,2)+math.pow(y1-y2,2)+math.pow(z1-z2,2)

for i,p1 in enumerate(points):
    for k,p2 in enumerate(points):
        d = getDistance(p1,p2)
        if i > k:
            dist.append((d,p1,p2))

dist = sorted(dist)

parent = {}
for p in points:
    parent[p] = p 

def find(x):
    if x==parent[x]:
        return x
    parent[x] = find(parent[x])
    return parent[x]

def mix(x,y):
    parent[find(x)] = find(y)

connections = 0
for t,(d, p1, p2) in enumerate(dist):
    if t==1000:
        SZ = defaultdict(int)
        for x in points:
            SZ[find(x)] += 1
        S = sorted(SZ.values())
        ans1 = S[-1]*S[-2]*S[-3]
    if find(p1) != find(p2):
        connections += 1
        mix(p1,p2)
        if connections == len(points)-1:
            ans2 = p1[0]*p2[0]

print("ans1:", ans1, ans1 == 103488) # wrong: 19030000 // 1503370
print("ans2:", ans2, ans2 == 8759985540)
