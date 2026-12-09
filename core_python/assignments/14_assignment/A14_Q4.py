### Q.  Write a Python program that finds all pairs of elements in a list whose sum is equal to a given value.

li = [2,1,4,3,7,5,6,8]
sum = int(input('Enter sum value : '))

for i in li:
    for j in range(i+1,len(li)):
        
        if li[i] + li[j] == sum:
            print(f'{li[i]} + {li[j]} = {sum}')
            