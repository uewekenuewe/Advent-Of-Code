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
    f = open("03", "r")

lines = [l.strip() for l in f.readlines()]
points = []
M = []
for l in lines:
    print(l)
    M.append([x for x in l])

for i in range(len(M)):
    for k in range(len(M)):
        if M[i][k] == '#':
            points.append((i,k))
M = np.array(M)
print(M)
print(points)

def construct_square(M,point):
    x,y = point
    result = []
    for i in range(y+1,len(M)):
        dist = -1
        if M[x][i] == '#':
            dist = abs(y-i)
        if dist != -1:
            # check all corners
            if (x+dist) < len(M) and (y+dist) <= len(M):
                if M[x+dist][y] == '#' and M[x+dist][y+dist] == '#':
                    result.append((point,(x+dist,y),(x,y+dist),(x+dist,y+dist)))

    if len(result) == 0:
        return -1
    else:
        return result



for p1 in points:
    result = construct_square(M,p1)
    if result != -1:
        ans1 += len(result)
        #print(len(result))
        mcpy = copy.deepcopy(M)
        for r in result:
            for dx,dy in r:
                mcpy[dx][dy] = 'g'
        #print(mcpy)
    
def in_matrix(M,point):
    x,y = point
    return 0 <= x < len(M) and 0 <= y < len(M)

def is_tree(M,point):
    if in_matrix(M,point):
        x,y = point
        return M[x][y] == '#'
    return False

# part 2
ans2 = ans1 
for p1x,p1y in points: 
    p1 = (p1x,p1y)
    for p2x,p2y in points:
        p2 = (p2x,p2y)
        # we have differen points on the right side of current point
        if (p1x,p1y) != (p2x,p2y) and p2x > p1x and p2y > p1y:
            absx,absy = abs(p1x-p2x), abs(p1y-p2y)
            p3 = (p1x+absy,p1y-absx)
            p4 = (p2x+absy,p2y-absx)
            if in_matrix(M,p3) and in_matrix(M,p4) and is_tree(M,p3) and is_tree(M,p4):
                ans2+=1

print("------")
print("ans1:", ans1)
print("ans2:", ans2)


