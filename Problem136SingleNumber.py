 # Example 1:

# Input: 
#nums = [2,2,1]

# Output: 1

# Example 2:

# Input: 
#nums = [4,1,2,1,2]

# Output: 4

# Example 3:

# Input:
nums = [1]

# Output: 1

# nums.sort()
seen = set()
dup = [] 
 
for i in nums:
    if i in seen:
        dup.append(i)
    else:
        seen.add(i)    
c =list(set(nums)-set(dup))
print(c[0])