# from itertools import permutations
from collections import defaultdict
# Example 1:


# Input: 
#nums = [2,3,4,6]
# Output: 8
# Explanation: There are 8 valid tuples:
# (2,6,3,4) , (2,6,4,3) , (6,2,3,4) , (6,2,4,3)
# (3,4,2,6) , (4,3,2,6) , (3,4,6,2) , (4,3,6,2)
# Example 2:

# Input: 
nums = [1,2,4,5,10]
# Output: 16
# Explanation: There are 16 valid tuples:
# (1,10,2,5) , (1,10,5,2) , (10,1,2,5) , (10,1,5,2)
# (2,5,1,10) , (2,5,10,1) , (5,2,1,10) , (5,2,10,1)
# (2,10,4,5) , (2,10,5,4) , (10,2,4,5) , (10,2,5,4)
# (4,5,2,10) , (4,5,10,2) , (5,4,2,10) , (5,4,10,2)

# c1 = list(permutations(nums))
# print(c1)

def count_tuples(nums):
    product_count = defaultdict(int)
    n = len(nums)
    for i in range(n):
        for j in range(i+1,n):
            product = nums[i] * nums[j]
            product_count[product] += 1
    
    total_tuples = 0
    for count in product_count.values():
        total_tuples += count * (count - 1) * 4
    return total_tuples

a = count_tuples(nums)
print(a)