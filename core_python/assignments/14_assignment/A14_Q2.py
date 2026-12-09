### Q. Write a Python program to remove the intersection of a second set with a first set.

set1 = {1,2,3,4,5,6}
set2 = {2,7,4,9,8}

set1.intersection_update(set2)

print(f"Intersection : {set1}")