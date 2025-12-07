import re
import sys
import numpy as np
import copy 

ans1 = 0
ans2 = 0

if len(sys.argv) > 1:
    filename = sys.argv[1]
    f = open(sys.argv[1], "r")
else:
    f = open("07", "r")

lines = [l.strip() for l in f.readlines()]
m = []
ind = lines[0].find("S")
start = (0,ind)
for l in lines:
    print(l)
    m.append([x for x in l])

beams = [(start)]

p = []

for i in range(len(m)-1):
    beams2 = []
    for b in beams:
        x,y = b
        dx = x +1
        if m[dx][y] == '.':
            m[dx][y] = "|"
            beams2.append((dx,y))
        elif m[dx][y] == '^':
            ans1+=1
            m[dx][y-1] = "|"
            m[dx][y+1] = "|"
            beams2.append((dx,y-1))
            beams2.append((dx,y+1))
    beams = copy.deepcopy(beams2)

m = np.array(m)


ends = []
for i in range(len(m[-1])):
    if m[-1][i] == "|":
        ends.append((len(m[-1]),i))
        m[-1][i] = "^"

def check_bounds(x,y,m):
    return 0<=x<len(m) and 0<=y<len(m[0])


print(m)


e = {}
for i in range(len(m)-1):
    for k in range(len(m[i])):
        if m[i][k] == "^":
            if not (i,k) in e.keys():
                e[(i,k)] = []
            dx,dy = i,k
            while(m[dx][dy-1] != "^"):
                dx += 1
            e[(i,k)].append((dx,dy-1))
            dx,dy = i,k
            while(m[dx][dy+1] != "^"):
                dx += 1
            e[(i,k)].append((dx,dy+1))


values = {}
for x,y in ends:
    values[(x,y)] = 1

for x in range(len(m)-2,-1,-1):
    for y in range(len(m[-1])):
        if m[x][y] == "^":
            vv = 0
            for ee in e[(x,y)]:
                vv += values[ee]
            values[(x,y)] = vv


target = start
x,y = target
while(m[x][y] != "^"):
    x+=1
target = (x,y)
ans2 = values[target]
print("------")
print("ans1:", ans1)
print("ans2:", ans2) # wrong : 274684
