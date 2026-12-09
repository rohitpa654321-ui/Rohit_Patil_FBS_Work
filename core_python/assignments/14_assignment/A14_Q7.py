### Q.  Given two sets of numbers, write a Python program 
#      to find the missing numbers in the second set as compared to the first and vice versa. 
#      Use the Python set.

set1 = {2,6,8,4,2,3,2}
set2 = {5,4,6,9,4}

set1_missing = set2 - set1
set2_missing = set1 - set2


print('Missing in set1 : ',set1_missing)
print('Missing in set2 : ',set2_missing)
