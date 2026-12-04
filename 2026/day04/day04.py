import re
import sys
import numpy as np
import copy 
import math

ans1 = 0
ans2 = 0

if len(sys.argv) > 1:
    filename = sys.argv[1]
    f = open(sys.argv[1], "r")
else:
    f = open("04", "r")


#red (r), 
#orange (o), 
#yellow (y), 
#green (g), 
#blue (b), 
#violet (v)

def get_small_sequence(inp):
    for i in range(1,len(inp)):
        sub_seq_len = i
        sub_seq_string = inp[:i]
        # construct string 
        rest = len(inp) % sub_seq_len
        constructed_string = (sub_seq_string*(math.floor(len(inp)/sub_seq_len)))+sub_seq_string[:rest]
        if constructed_string == inp:
            return sub_seq_string

    return inp

colors = ['r','o','y','g','b','v']
lines = [l.strip() for l in f.readlines()]
for l in lines:
    if l.count('?') == len(l) or l.count('?') == len(l):
        ans1+=1
    else:
        if '?' in l:
            all_l = [l]
            complete = False
            while(not complete):
                all_l_cpy = []
                question_mark_found = False
                for ll in all_l:
                    if '?' in ll:
                        question_mark_found = True
                        for c in colors:
                            ll_cpy = copy.deepcopy(ll)
                            ll_cpy = ll_cpy.replace('?',c,1)
                            all_l_cpy.append(ll_cpy)

                if not question_mark_found:
                    complete = True
                else:
                    all_l = all_l_cpy 

            len_values = []
            for ll in all_l:
                value = get_small_sequence(ll)
                if value != None:
                    len_values.append(len(value))

            if len(len_values) != 0:
                ans1+= min(len_values)
            else:
                ans1+= len(l)
        else:
            value = get_small_sequence(l)
            ans1 += len(value)

def get_all_iterations(inp):
    result = [inp]
    complete = False
    while(not complete):
        result_cpy = []
        question_mark_found = False
        for ll in result:
            if '?' in ll:
                question_mark_found = True
                for c in colors:
                    ll_cpy = copy.deepcopy(ll)
                    ll_cpy = ll_cpy.replace('?',c,1)
                    result_cpy.append(ll_cpy)

        if not question_mark_found:
            complete = True
        else:
            result = result_cpy 
    return result

def get_small_sequence_question(inp):
    result = inp
    for i in range(1,len(inp)):
        sub_seq_len = i
        sub_seq_string = inp[:i]
        sub_seq_string_arr = []
        rest = len(inp) % sub_seq_len
        constructed_string = (sub_seq_string*(math.floor(len(inp)/sub_seq_len)))+sub_seq_string[:rest]
        match = True
        for k in range(len(constructed_string)):
            if constructed_string[k] != '?' and inp[k] != '?' and constructed_string[k] != inp[k]:
                match = False
                break
        if match: 
            return sub_seq_string

    return result

part2_input = "".join(lines)
ans2 = len(get_small_sequence_question(part2_input))

print("------")
print("ans1:", ans1) # 7973: too low
print("ans2:", ans2)


