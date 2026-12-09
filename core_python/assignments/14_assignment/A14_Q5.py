### Q. Write a Python program to find the longest common prefix of all strings. Use the Python set.

str = ['name','naman','narrow']
prefix = ''

for i in range(len(str[0])):                     #  anyone element len because to find common
    s = set(st[i] for st in str)                 #  set to eliminate duplicate
    # st[0] <--- st(one by one) <--- str(all)    #  compare all string i position chr
    
    if len(s) == 1:                              # if only one chr after eliminating duplicates
        prefix += str[0][i]
    else:
        break
    
print("Longest Common Prefix : ", prefix)