# 9. Write a Python program to find all the unique combinations of 3 
#    numbers from a given list of numbers, adding up to a target number.

def three_sum(nums, target):
    result = set()
    n = len(nums)
    
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                if nums[i] + nums[j] + nums[k] == target:
                    result.add(tuple(sorted([nums[i], nums[j], nums[k]])))
    
    return [list(t) for t in result]


# Example
nums = [-1, 0, 1, 2, -1, -4]
print(three_sum(nums, 0))