import math
from collections import Counter
# Example 1:

# Input: 
nums = [3,2,3]
# Output: 3
# Example 2:

# Input: 
#nums = [2,2,1,1,1,2,2]
# Output: 2


n=math.ceil(len(nums)/2) 
b= dict(Counter(nums))
for key in b:
     
    if b[key ] >= n:
        print(key)
     

#print(b)