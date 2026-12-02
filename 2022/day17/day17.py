import re
import sys
import numpy as np
import copy 

ans1 = 0
ans2 = 0

f = open('17','r')
JET_STREAM = f.read()
f.close()
#JET_STREAM = '>>><<><>><<<>><>>><<<>>><<<><<<>><>><<>>'
print(JET_STREAM)
CURRENT_JET_POS = 0
M = np.array([['|', '.','.','.','.','.','.','.','|'] ,
              ['|', '.','.','.','.','.','.','.','|'] ,
              ['|', '.','.','.','.','.','.','.','|'] ,
              ['|', '.','.','.','.','.','.','.','|'] ,
              ['+', '-','-','-','-','-','-','-','+']
              ])


#ROCKS = [[['#','#','#','#']], 
#         [
#             ['.','#','.'],
#             ['#','#','#'],
#             ['.','#','.'],
#          ],
#         [
#             ['.','.','#'],
#             ['.','.','#'],
#             ['#','#','#'],
#          ],
#         [
#             ['#'],
#             ['#'],
#             ['#'],
#             ['#'],
#          ],
#         [
#             ['#','#'],
#             ['#','#'],
#          ],
#         ]

ROCKS = [[(3,0),(4,0),(5,0),(6,0)], 
         [
             (4,0),
             (3,1),(4,1),(5,1),
             (4,2),
          ],
         [
             (5,0),
             (5,1),
             (3,2),(4,2),(5,2),
          ],
         [
             (3,0),
             (3,1),
             (3,2),
             (3,3),
          ],
         [
             (3,0),(3,1),
             (4,0),(4,1),
          ],
         ]

if len(sys.argv) > 1:
    filename = sys.argv[1]
    f = open(sys.argv[1], "r")
else:
    f = open("17", "r")

#lines = [l.strip() for l in f.readlines()]
#for l in lines:
#    print(l)

def print_matrix(m):
    for x in m:
        print(x)

def insert_rock(rock,matrix):
    m = copy.deepcopy(matrix)
    for x,y in rock:
        m[y][x] = '@'
    return m

def move_rock_down(rock,m):
    matrix = copy.deepcopy(m)
    rock_org = copy.deepcopy(rock)

    # remove rock from matrix
    for x,y in rock:
        matrix[y][x] = '.'

    rock = [(x,y+1) for x,y in rock]
    for x,y in rock:
        if matrix[y][x] != '.':
            for x,y in rock_org:
                matrix[y][x] = '#'
            return matrix , -1

    for x,y in rock:
        matrix[y][x] = '@'

    return matrix, rock

def move_rock_direction(rock,direction,m):
    matrix = copy.deepcopy(m)
    rock_org = copy.deepcopy(rock)

    # remove rock from matrix
    for x,y in rock:
        matrix[y][x] = '.'
        
    # move rock right // left 
    if direction == '>':
        rock = [(x+1,y) for x,y in rock]
    if direction == '<':
        rock = [(x-1,y) for x,y in rock]

    ok = True
    for x,y in rock:
        if matrix[y][x] != '.':
            ok = False
            break

    if ok:
        for x,y in rock:
            matrix[y][x] = '@'
        return matrix, rock
    else:
        for x,y in rock_org:
            matrix[y][x] = '@'
        return matrix, rock_org




# setup
JET_POSITION = 0
print_matrix(M)
print("---")

ROCK_HEIGHTS = [1,3,3,4,2]
HIGH_BLOCK = 0
NEW_ROW = copy.deepcopy(M[0])

for i in range(2022):
    ind = i % len(ROCKS)
    current_rock = ROCKS[ind]

    # find out if we have to insert some more block
    if i != 0:
        for k in range(len(M)):
            if '#' in ''.join(M[k]):
                HIGH_BLOCK = k
                break
        if abs(HIGH_BLOCK - ROCK_HEIGHTS[ind]) > 3:
            while(abs(HIGH_BLOCK - ROCK_HEIGHTS[ind]) > 3):
                M = M[1:]
                HIGH_BLOCK -=1

        while(abs(HIGH_BLOCK - ROCK_HEIGHTS[ind]) < 3):
            M = copy.deepcopy(np.vstack((NEW_ROW,M)))
            HIGH_BLOCK += 1


    M = insert_rock(current_rock,M)
#    print("after insert:")
#    print_matrix(M)
    while(current_rock != -1):
        direction = JET_STREAM[JET_POSITION]
        #print(direction , JET_POSITION,len(JET_STREAM))
        JET_POSITION = (JET_POSITION+1) % len(JET_STREAM)
        M, current_rock = move_rock_direction(current_rock,direction,M)
        M, current_rock = move_rock_down(current_rock,M)
#        if ind == 2:
#            print_matrix(M)

    #print_matrix(M)
    #print("---")
ind = 0
for i in range(len(M)):
    if '#' in "".join(M[i]):
        ind = i
        break
ans1 = abs(len(M)-ind) - 1
print_matrix(M)

print("------")
print("ans1:", ans1)
print("ans2:", ans2)
