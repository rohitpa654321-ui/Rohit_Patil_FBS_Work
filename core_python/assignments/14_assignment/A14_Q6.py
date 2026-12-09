### Q. Write a Python program to find the two numbers whose product is 
#      maximum among all the pairs in a given list of numbers. Use the Python set.

num = [2,6,3,8,8,5,3,2,4,9,0,6,7]

set = set(num)
max_product = float()
pair = None

for i in set:
    for j in set:
        if i != j:
            product = i*j
            
            if product > max_product:
                max_product = product
                pair = (i,j)
                
print(f'Max product : ', max_product)
print('Pair : ', pair)